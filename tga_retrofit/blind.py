"""Blind legibility test: canonical TGA vs. unretrofitted Stage 1 ICA vs. random rotation.

Mirrors ``neuron-lens/scripts/checks/query_blind.py`` (findings §34) for softmax attention layers:
draws ``--per`` units uniformly over ``(kv_head, channel)`` per attention layer for each of three
conditions:

- ``tga``: frozen canonical TGA (NoPE + pre-norm Q/K SiLU, distilled checkpoint), in the retrofitted
  model's own forward pass;
- ``ica``: unretrofitted Stage 1 FastICA basis on the unmodified pretrained teacher model's exact
  forward pass (original RoPE/NoPE and original teacher attention ``A_T``);
- ``rotated``: unretrofitted Haar-random orthogonal basis in post-norm key space (skew-oriented on
  the same calibration fit docs as ICA) on the unmodified pretrained teacher model's exact forward pass.

All three conditions produce identical card layouts on 192 held-out 512-token DCLM documents (drawn
from ``act-dclm.jsonl`` well past every cache/training slice):
- **Keys:** tuning curve (top 10 kept tokens by mean key activation on even docs), S / S_z / R lens
  reads of the unit's key row, and top 6 key firings (at most 1 per doc, relative to peak).
- **Queries & attention:** tuning curve (top 10 kept tokens by mean query activation on the unit's
  primary query head), S / S_z / R lens reads of that query row, and top 6 positive-query attention
  events (logit work ``w = scale * q * (E_A[k] - mean_{s<=t} k)``), each with the exact attended key
  carrying the largest share of ``w``.

Usage::

    python -m tga_retrofit.blind cards \\
        --model allenai/olmicro-810m-base \\
        --ckpt runs/olmicro-810m-base/tga_unpinq_posqg_s4000_ref2k/checkpoint.pt \\
        --per 10

    python -m tga_retrofit.blind cards \\
        --model Qwen/Qwen3.5-2B \\
        --ckpt runs/qwen3.5-2b/tga_canon_ica_s2k/checkpoint.pt \\
        --per 5

    python -m tga_retrofit.blind score
"""

from __future__ import annotations

import argparse
import json
import random
import time
from collections import defaultdict
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F
from neuron_lens import anatomy, arch, catalog, metric, mlp_neurons
from neuron_lens.corpus import DOC_CHARS
from neuron_lens.paths import CORPUS_DIR
from neuron_lens.readout import layer_reads, s_tops
from neuron_lens.weights import tensors as load_named_tensors
from torch import Tensor

from .adapter import (
    AttnSpec,
    ModelAdapter,
    TeacherAttention,
    apply_rope,
    causal_mask,
    configure_cuda,
    default_device,
    default_dtype,
)
from .cache import DEFAULT_SEQ_LEN, DEFAULT_SKIP, TeacherCache
from .distill import pr_abs, pr_rows
from .ica import moments, random_orthogonal
from .paths import DATA, SUMMARY, cache_dir, ica_path, model_stem
from .tga import TGALayer

BLIND_DIR = DATA / "blind"
SEQ = DEFAULT_SEQ_LEN
SKIP = DEFAULT_SKIP
MINC = 8
NCTX = 6
NTOK = 10
PER_BATCH = 15
DOC_START_LINE = 15000  # well past any 128 + 8192 doc cache/training slice in act-dclm.jsonl
ALPHABET = "abcdefghjkmnpqrstuvwxyz23456789"
CONDITIONS = ("tga", "ica", "rotated")

RATER_PROMPT = """You are rating units from a language model's softmax attention layers for how interpretable they are. This is a research repo's blind rating: read the cards, judge each unit on its evidence, and reply with the JSON the schema asks for. You need no tools or files.

**The units.** Each unit is one channel in an attention head's key-query dot product (`q_t · k_s = Σ_c q_{t,c} k_{s,c}`). The unit has two sides:
- **Keys**: where the channel activates on a key token `⟪ ⟫` so later queries can attend to it.
- **Queries & attention**: where a query token `⟦ ⟧` activates the channel to pull attention toward earlier keys. Each top event shows the query context and, after `←`, the single attended key carrying the largest exact share of this channel's attention-logit contribution (how far back, and that share).

For each side the card gives a **tuning curve** (the tokens with the highest mean activation of that side on held-out text), an **S read** and layer-contrastive **S_z read** (input tokens that drive the side's weight row; often noisy past early layers, with S_z removing hub tokens), an **R read** (tokens the side's weight row points the model toward next; often noisy), and the **top firings / events** across a corpus, with strengths relative to the top one. Contexts end two tokens after the marked token.

**Rate each unit on three 1-5 scales:**
- `keys`: how consistent and specific the key side is (what kind of token/context gets keyed?).
- `queries`: how consistent and specific the query & attention side is (when does it fire and what does it attend to?).
- `overall`: how well the unit could be described as one coherent thing across its key and query/attention evidence.

Scale: 5 = crisp, one specific class across nearly all the evidence; 4 = a clear class with a few exceptions; 3 = a recognizable but loose or mixed theme; 2 = faint hints, mostly heterogeneous; 1 = no discernible pattern. Weigh the firings, attention events, and tuning curves most; a noisy S or R read doesn't sink a unit whose firings and events are crisp, though reads that agree add confidence. Use the full scale: many units may deserve 1 or 2, and some 5.

Also give a `label` of at most 20 words saying what the unit does (or "no clear pattern").

Rate every card below, in any order, by its id.
"""

SCHEMA = {
    "type": "object",
    "properties": {
        "ratings": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "keys": {"type": "integer", "minimum": 1, "maximum": 5},
                    "queries": {"type": "integer", "minimum": 1, "maximum": 5},
                    "overall": {"type": "integer", "minimum": 1, "maximum": 5},
                    "label": {"type": "string"},
                },
                "required": ["id", "keys", "queries", "overall", "label"],
            },
        }
    },
    "required": ["ratings"],
}


def load_heldout_docs(tok, n_docs: int, seq_len: int = SEQ, start_line: int = DOC_START_LINE) -> list[list[int]]:
    """Load ``n_docs`` full-length documents from ``act-dclm.jsonl`` starting at ``start_line``."""
    path = CORPUS_DIR / "act-dclm.jsonl"
    chars = max(DOC_CHARS, 8 * seq_len)
    rows: list[list[int]] = []
    with open(path, encoding="utf-8") as f:
        for idx, line in enumerate(f):
            if idx < start_line:
                continue
            line = line.strip()
            if not line:
                continue
            text = json.loads(line)["text"] if line.startswith("{") else line
            ids = tok(text[:chars])["input_ids"][:seq_len]
            if len(ids) < seq_len:
                continue
            rows.append(ids)
            if len(rows) == n_docs:
                break
    if len(rows) < n_docs:
        raise RuntimeError(f"Only found {len(rows)} docs of length {seq_len} from line {start_line}")
    return rows


def _readout_tables(model_id: str, dev: torch.device) -> tuple[Tensor, Tensor, Tensor, Tensor]:
    keep = catalog.kept(model_id)
    nm = arch.names(model_id)
    head = load_named_tensors(model_id, sorted(set(nm.values())))
    unembed = head[nm["unembed"]][keep].to(dev, torch.float16)
    gamma = arch.final_scale(model_id, dev)
    emb = arch.embed_rows(model_id, head[nm["embed"]][keep])
    emb = (emb - emb.mean(dim=0)).to(dev, torch.float16)
    return keep, unembed, gamma, emb


def _scale_input_rows(W: Tensor, g1: Tensor | None, model_id: str) -> Tensor:
    out = W.float() if g1 is None else (W.float() * g1[None, :])
    return arch.centre(out, model_id)


def _fit_rotated_bases(
    cache: TeacherCache,
    ica_data: dict,
    att_layers: list[int],
    device: torch.device,
) -> dict[tuple[int, int], dict[str, Tensor]]:
    """Build Haar-random orthogonal bases in post-norm key space, skew-oriented on calibration fit docs."""
    fit_idx = cache.calib_fit_indices
    skip = cache.skip
    out: dict[tuple[int, int], dict[str, Tensor]] = {}
    for l in att_layers:
        sp = cache.specs[l]
        teacher = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=default_dtype(device)).to(device).eval()
        x = cache.load_x(l, fit_idx, device=device)
        with torch.inference_mode():
            _, kh = teacher.qk(x)  # [B, T, KV, HD]
        kh_valid = kh[:, skip:].reshape(-1, sp.kv_heads, sp.head_dim).cpu().double()
        for kv in range(sp.kv_heads):
            mu = ica_data["bases"][(l, kv)]["mu"].double().cpu()
            R = random_orthogonal(sp.head_dim, seed=10000 + l * 100 + kv, dtype=torch.float64)
            y = (kh_valid[:, kv, :] - mu) @ R.T
            _, skew = moments(y)
            s = torch.where(skew >= 0, torch.ones_like(skew), -torch.ones_like(skew))
            tau = y.std(dim=0, unbiased=False).clamp_min(1e-6)
            out[(l, kv)] = {"R": R.float(), "mu": mu.float(), "s": s.float(), "tau": tau.float()}
    return out


def _rotated_weight_rows(
    sp: AttnSpec,
    teacher_w: dict[str, Tensor | None],
    rot_per_kv: list[dict[str, Tensor]],
) -> tuple[Tensor, Tensor]:
    """Build ``(Wq_rot, Wk_rot)`` matching ``absorb_ica_weights`` for the random orthogonal null."""
    hq, hkv, hd, d = sp.q_heads, sp.kv_heads, sp.head_dim, sp.d_model
    G = sp.gqa_groups
    Wq0 = teacher_w["Wq"].double().view(hq, hd, d)
    Wk0 = teacher_w["Wk"].double().view(hkv, hd, d)
    q_gain = teacher_w["q_gain"]
    k_gain = teacher_w["k_gain"]
    Wk_list, Wq_list = [], [None] * hq
    for g in range(hkv):
        p = rot_per_kv[g]
        R, tau, s = p["R"].double(), p["tau"].double(), p["s"].double()
        gk = torch.ones(hd, dtype=torch.float64) if k_gain is None else k_gain[g].double()
        Wk_list.append(((s / tau)[:, None] * R) @ (gk[:, None] * Wk0[g]))
        M_q = (s * tau)[:, None] * R
        for h in range(g * G, (g + 1) * G):
            gq = torch.ones(hd, dtype=torch.float64) if q_gain is None else q_gain[h].double()
            Wq_list[h] = M_q @ (gq[:, None] * Wq0[h])
    return torch.stack(Wq_list, dim=0).reshape(hq * hd, d).float(), torch.stack(Wk_list, dim=0).reshape(hkv * hd, d).float()


class CondAccum:
    """Accumulates tuning curves, top key firings, top positive-query attention events, and PR stats."""

    def __init__(self, sampled: list[tuple[int, int]], sp: AttnSpec, P: int, device: torch.device):
        self.sampled = sampled  # list of (kv, c)
        self.sp = sp
        self.NU = len(sampled)
        self.G = sp.gqa_groups
        self.kv_idx = torch.tensor([kv for kv, _ in sampled], device=device, dtype=torch.long)
        self.c_idx = torch.tensor([c for _, c in sampled], device=device, dtype=torch.long)
        # [NU, G]: absolute query head indices for each sampled unit
        self.h_idx = self.kv_idx[:, None] * self.G + torch.arange(self.G, device=device)[None, :]

        # Tuning curve sums on even docs: keys [P+1, NU], queries [P+1, NU, G]
        self.k_sum = torch.zeros(P + 1, self.NU, device=device)
        self.k_sq = torch.zeros(P + 1, self.NU, device=device)
        self.q_sum = torch.zeros(P + 1, self.NU, self.G, device=device)
        self.q_sq = torch.zeros(P + 1, self.NU, self.G, device=device)
        self.tok_n = torch.zeros(P + 1, device=device)

        # Total |work| per (unit, head_local) across all docs, for best_h selection
        self.work_abs = torch.zeros(self.NU, self.G, device=device)
        self.all_work_abs = torch.zeros(sp.kv_heads, sp.head_dim, device=device)
        self.k_pos_count = torch.zeros(self.NU, device=device)
        self.q_pos_count = torch.zeros(self.NU, self.G, device=device)
        self.n_tok_total = 0

        # Per-doc top-1 records (lists of tensors per doc)
        self.k_top_val: list[Tensor] = []  # each [NU]
        self.k_top_pos: list[Tensor] = []  # each [NU]
        self.e_top_val: list[Tensor] = []  # each [NU, G]
        self.e_top_qpos: list[Tensor] = []  # each [NU, G]
        self.e_top_kpos: list[Tensor] = []  # each [NU, G]
        self.e_top_share: list[Tensor] = []  # each [NU, G]
        self.e_top_amass: list[Tensor] = []  # each [NU, G]
        self.doc_ids: list[int] = []

        # Population PR & kurtosis diagnostics
        self.key_pr_sum = 0.0
        self.q_pr_sum = 0.0
        self.work_pr_sum = 0.0
        self.n_docs = 0

    @torch.no_grad()
    def update(
        self,
        k: Tensor,  # [B, KV, T, HD] fp32
        q: Tensor,  # [B, H, T, HD] fp32
        A: Tensor,  # [B, H, T, T] fp32
        doc_batch: list[int],
        ids_batch: Tensor,  # [B, T] long on device
        pidx_d: Tensor,  # [V] long on device
    ) -> None:
        sp = self.sp
        B, KV, T, HD = k.shape
        G, H = sp.gqa_groups, sp.q_heads
        dev = k.device

        # Exact cumulative causal key mean and per-head logit work
        n_pos = torch.arange(1, T + 1, device=dev, dtype=torch.float32)[None, None, :, None]
        cm = k.cumsum(dim=2) / n_pos  # [B, KV, T, HD]
        qg = q.view(B, KV, G, T, HD)
        kg = k.unsqueeze(2)
        E_A_k = torch.matmul(A.view(B, KV, G, T, T), kg)  # [B, KV, G, T, HD]
        w = (qg * (E_A_k - cm.unsqueeze(2))).reshape(B, H, T, HD) * sp.scaling  # [B, H, T, HD]

        # Population PR stats (t >= SKIP)
        self.key_pr_sum += pr_rows(k[:, :, SKIP:]).mean().item() * B
        self.q_pr_sum += pr_rows(q[:, :, SKIP:]).mean().item() * B
        self.work_pr_sum += pr_abs(w[:, :, SKIP:]).mean().item() * B
        self.n_docs += B
        self.all_work_abs += w[:, :, SKIP:].abs().view(B, KV, G, T - SKIP, HD).sum(dim=(0, 2, 3))

        # Gather sampled units: ks [B, T, NU], qs [B, T, NU, G], ws [B, T, NU, G]
        ks = k.permute(0, 2, 1, 3)[:, :, self.kv_idx, self.c_idx]
        cms = cm.permute(0, 2, 1, 3)[:, :, self.kv_idx, self.c_idx]
        qs = q.permute(0, 2, 1, 3)[:, :, self.h_idx, self.c_idx[:, None]]
        ws = w.permute(0, 2, 1, 3)[:, :, self.h_idx, self.c_idx[:, None]]

        # Positive-query event work (keeps positive-pole query matching positive-pole key)
        ws_pos = torch.where(qs > 0.0, ws, torch.zeros_like(ws))

        self.work_abs += ws[:, SKIP:].abs().sum(dim=(0, 1))
        self.k_pos_count += (ks[:, SKIP:] > 0.0).float().sum(dim=(0, 1))
        self.q_pos_count += (qs[:, SKIP:] > 0.0).float().sum(dim=(0, 1))
        self.n_tok_total += B * (T - SKIP)

        ar_nu = torch.arange(self.NU, device=dev)
        ar_g = torch.arange(G, device=dev)

        for bi, d in enumerate(doc_batch):
            self.doc_ids.append(d)
            if d % 2 == 0:
                idx = pidx_d[ids_batch[bi, SKIP:]]  # [T - SKIP]
                kv_d = ks[bi, SKIP:]  # [T', NU]
                qv_d = qs[bi, SKIP:]  # [T', NU, G]
                self.k_sum.index_add_(0, idx, kv_d)
                self.k_sq.index_add_(0, idx, kv_d * kv_d)
                self.q_sum.index_add_(0, idx, qv_d)
                self.q_sq.index_add_(0, idx, qv_d * qv_d)
                self.tok_n.index_add_(0, idx, torch.ones(len(idx), device=dev))

            # Top-1 key firing in this doc
            k_val, k_pos = ks[bi, SKIP:].max(dim=0)  # [NU]
            self.k_top_val.append(k_val.cpu())
            self.k_top_pos.append((k_pos + SKIP).cpu())

            # Top-1 positive-query attention event in this doc, per (unit, g)
            e_val, e_pos = ws_pos[bi, SKIP:].max(dim=0)  # [NU, G]
            q_pos = e_pos + SKIP  # [NU, G]

            # Exact per-key decomposition of w[bi, h, q_pos, c]:
            # term(s) = A[bi, h, q_pos, s] * scale * q[bi, h, q_pos, c] * (k[bi, kv, s, c] - cm[bi, kv, q_pos, c])
            # Vectorized over [NU, G, T]:
            A_sel = A[bi, self.h_idx, q_pos]  # [NU, G, T]
            q_sel = qs[bi, q_pos, ar_nu[:, None], ar_g[None, :]]  # [NU, G]
            cm_sel = cms[bi, q_pos, ar_nu[:, None]]  # [NU, G]
            k_all_t = ks[bi].T[:, None, :]  # [NU, 1, T]
            terms = A_sel * (sp.scaling * q_sel[:, :, None]) * (k_all_t - cm_sel[:, :, None])  # [NU, G, T]
            # Mask future positions strictly > q_pos
            t_grid = torch.arange(T, device=dev)[None, None, :]
            terms = terms.masked_fill(t_grid > q_pos[:, :, None], -1e30)
            best_term, best_kpos = terms.max(dim=-1)  # [NU, G]
            denom = e_val.clamp_min(1e-12)
            share = torch.where(e_val > 1e-12, best_term / denom, torch.zeros_like(e_val))
            amass = A_sel.gather(-1, best_kpos.unsqueeze(-1)).squeeze(-1)

            self.e_top_val.append(e_val.cpu())
            self.e_top_qpos.append(q_pos.cpu())
            self.e_top_kpos.append(best_kpos.cpu())
            self.e_top_share.append(share.cpu())
            self.e_top_amass.append(amass.cpu())


@torch.inference_mode()
def generate_cards(args) -> None:
    from transformers import AutoModelForCausalLM, AutoTokenizer

    model_id = args.model
    stem = model_stem(model_id)
    ckpt_path = Path(args.ckpt)
    ckpt = torch.load(ckpt_path, weights_only=False)
    att_layers = list(ckpt["config"]["att_layers"])

    cdir = cache_dir(model_id, SEQ)
    cache = TeacherCache(cdir)
    ica_file = ica_path(model_id, SEQ)
    ica_data = torch.load(ica_file, weights_only=False)

    device = torch.device(args.device) if args.device else default_device()
    configure_cuda(device)
    compute_dtype = default_dtype(device)

    print(f"[{stem}] loading tokenizer and {args.docs} held-out docs from act-dclm.jsonl (line >= {DOC_START_LINE}) ...", flush=True)
    tok = AutoTokenizer.from_pretrained(model_id)
    docs_list = load_heldout_docs(tok, args.docs, SEQ, DOC_START_LINE)
    ids_cpu = torch.tensor(docs_list, dtype=torch.long)
    N, T = ids_cpu.shape

    keep, unembed, gamma, emb = _readout_tables(model_id, device)
    V = max(len(tok), int(keep.max()) + 1, arch.text_config(model_id).vocab_size)
    kidx = torch.full((V,), -1, dtype=torch.long)
    kidx[keep] = torch.arange(len(keep))
    even_ids = ids_cpu[torch.arange(N) % 2 == 0, SKIP:].flatten()
    cnt = torch.bincount(even_ids, minlength=V)
    pool = ((cnt >= MINC) & (kidx >= 0)).nonzero().squeeze(1)
    P = len(pool)
    pidx = torch.full((V,), P, dtype=torch.long)
    pidx[pool] = torch.arange(P)
    pidx_d = pidx.to(device)

    print(f"[{stem}] fitting seeded random-orthogonal null bases on calibration fit docs ...", flush=True)
    rot_bases = _fit_rotated_bases(cache, ica_data, att_layers, device)

    # Sample `per` (kv, c) uniformly per layer and condition
    rng = random.Random(args.seed)
    sampled: dict[tuple[int, str], list[tuple[int, int]]] = {}
    acc: dict[tuple[int, str], CondAccum] = {}
    for l in att_layers:
        sp = AttnSpec(**ckpt["specs"][l])
        all_units = [(kv, c) for kv in range(sp.kv_heads) for c in range(sp.head_dim)]
        live_units = [
            (kv, c)
            for kv in range(sp.kv_heads)
            for c in range(int(ica_data["bases"][(l, kv)]["rank"]))
        ]
        for cond in CONDITIONS:
            pool_u = live_units if (args.live_only and cond != "rotated") else all_units
            units = rng.sample(pool_u, args.per)
            sampled[(l, cond)] = units
            acc[(l, cond)] = CondAccum(units, sp, P, device)

    # Build teachers, ICA transforms, Rotated transforms, and frozen TGA students
    teachers: dict[int, TeacherAttention] = {}
    ica_tf: dict[int, dict[str, Tensor]] = {}
    rot_tf: dict[int, dict[str, Tensor]] = {}
    students: dict[int, TGALayer] = {}
    masks: dict[int, Tensor] = {}

    for l in att_layers:
        sp = AttnSpec(**ckpt["specs"][l])
        teachers[l] = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=compute_dtype).to(device).eval()
        masks[l] = causal_mask(T, device, sliding_window=sp.sliding_window)

        # Stack per-kv ICA matrices [KV, HD, HD] and vectors [KV, HD]
        bases_l = [ica_data["bases"][(l, kv)] for kv in range(sp.kv_heads)]
        ica_tf[l] = {
            "W": torch.stack([b["W"].float() for b in bases_l], dim=0).to(device),
            "Winv": torch.stack([b["Winv"].float() for b in bases_l], dim=0).to(device),
            "mu": torch.stack([b["mu"].float() for b in bases_l], dim=0).to(device),
            "tau": torch.stack([b["tau"].float() for b in bases_l], dim=0).to(device),
            "s": torch.stack([b["s"].float() for b in bases_l], dim=0).to(device),
        }
        rb_l = [rot_bases[(l, kv)] for kv in range(sp.kv_heads)]
        rot_tf[l] = {
            "R": torch.stack([b["R"].float() for b in rb_l], dim=0).to(device),
            "mu": torch.stack([b["mu"].float() for b in rb_l], dim=0).to(device),
            "tau": torch.stack([b["tau"].float() for b in rb_l], dim=0).to(device),
            "s": torch.stack([b["s"].float() for b in rb_l], dim=0).to(device),
        }

        st = TGALayer.from_checkpoint_state(sp, ckpt["layers"][l], frozen=True).to(device)
        st.cast_working_weights(compute_dtype)
        st.eval()
        students[l] = st

    print(f"[{stem}] loading {model_id} in {compute_dtype} on {device} ...", flush=True)
    lm = AutoModelForCausalLM.from_pretrained(model_id, dtype=compute_dtype).to(device).eval().requires_grad_(False)
    adapter = ModelAdapter(model_id, lm, layers=att_layers)
    n_layers = len(adapter.stack.layers)

    # --- Pass 1: unmodified teacher forward pass -> `ica` and `rotated`
    t0 = time.time()
    cur_docs: list[int] = []
    cur_ids_d: Tensor | None = None

    def _on_teacher_input(l: int, x: Tensor, pe) -> None:
        sp = teachers[l].spec
        B = x.shape[0]
        KV, G, H, HD = sp.kv_heads, sp.gqa_groups, sp.q_heads, sp.head_dim
        cos, sin = (None, None)
        if pe is not None and sp.rotary_dim > 0:
            cos, sin = pe[0][:, :, : sp.rotary_dim].float(), pe[1][:, :, : sp.rotary_dim].float()
        qh_t, kh_t = teachers[l].qk(x)  # [B, T, H/KV, HD] fp32
        qt_r = apply_rope(qh_t.transpose(1, 2), cos, sin)
        kt_r = apply_rope(kh_t.transpose(1, 2), cos, sin)
        logits = torch.matmul(qt_r.view(B, KV, G, T, HD), kt_r.unsqueeze(2).transpose(-1, -2)).reshape(B, H, T, T) * sp.scaling
        A_T = logits.masked_fill(~masks[l], -1e9).softmax(dim=-1)

        # ICA coordinates
        itf = ica_tf[l]
        kh_c = kh_t - itf["mu"][None, None, :, :]  # [B, T, KV, HD]
        k_ica = torch.einsum("btkd,kcd->bktc", kh_c, itf["W"]) * (itf["s"] / itf["tau"])[None, :, None, :]
        qh_g = qh_t.view(B, T, KV, G, HD)
        q_ica = torch.einsum("btkgd,kdc->bkgtc", qh_g, itf["Winv"])
        q_ica = (q_ica * (itf["s"] * itf["tau"])[None, :, None, None, :]).reshape(B, H, T, HD)
        acc[(l, "ica")].update(k_ica, q_ica, A_T, cur_docs, cur_ids_d, pidx_d)

        # Rotated null coordinates
        rtf = rot_tf[l]
        k_rot = torch.einsum("btkd,kcd->bktc", kh_c, rtf["R"]) * (rtf["s"] / rtf["tau"])[None, :, None, :]
        q_rot = torch.einsum("btkgd,kcd->bkgtc", qh_g, rtf["R"])
        q_rot = (q_rot * (rtf["s"] * rtf["tau"])[None, :, None, None, :]).reshape(B, H, T, HD)
        acc[(l, "rotated")].update(k_rot, q_rot, A_T, cur_docs, cur_ids_d, pidx_d)

    print(f"[{stem}] Pass 1/2: unmodified teacher forward pass ({N} docs) for ica & rotated ...", flush=True)
    with adapter.capture_inputs(_on_teacher_input):
        for start in range(0, N, args.batch_size):
            end = min(N, start + args.batch_size)
            cur_docs = list(range(start, end))
            cur_ids_d = ids_cpu[start:end].to(device)
            adapter.stack(input_ids=cur_ids_d, use_cache=False)
    print(f"[{stem}] Pass 1 done in {time.time() - t0:.1f}s", flush=True)

    # --- Pass 2: frozen TGA retrofitted forward pass -> `tga`
    t1 = time.time()

    def _on_tga_observe(l: int, x: Tensor, q: Tensor, k: Tensor, z: Tensor) -> None:
        sp = students[l].spec
        B = q.shape[0]
        KV, G, H, HD = sp.kv_heads, sp.gqa_groups, sp.q_heads, sp.head_dim
        logits = torch.matmul(q.view(B, KV, G, T, HD), k.unsqueeze(2).transpose(-1, -2)).reshape(B, H, T, T) * sp.scaling
        A_S = logits.masked_fill(~masks[l], -1e9).softmax(dim=-1)
        acc[(l, "tga")].update(k, q, A_S, cur_docs, cur_ids_d, pidx_d)

    print(f"[{stem}] Pass 2/2: frozen TGA retrofitted forward pass ({N} docs) for tga ...", flush=True)
    with adapter.patch_students(students, observer=_on_tga_observe):
        for start in range(0, N, args.batch_size):
            end = min(N, start + args.batch_size)
            cur_docs = list(range(start, end))
            cur_ids_d = ids_cpu[start:end].to(device)
            adapter.stack(input_ids=cur_ids_d, use_cache=False)
    print(f"[{stem}] Pass 2 done in {time.time() - t1:.1f}s", flush=True)

    del lm, adapter
    if device.type == "mps":
        torch.mps.empty_cache()
    elif device.type == "cuda":
        torch.cuda.empty_cache()

    # --- Lens reads (S, S_z, R) computed identically per layer & condition
    print(f"[{stem}] computing S / S_z / R lens reads across all 3 conditions ...", flush=True)
    r_fit, s_fit = arch.fits(model_id)
    J_out = arch.lens(model_id, "R_out", r_fit)
    K_out = arch.lens(model_id, "S_out", s_fit)
    cap = mlp_neurons.softcap(model_id)
    centre = arch.centred(model_id)
    layout = arch.layout(model_id)

    dec = lambda i: repr(tok.decode([int(i)])) if i >= 0 else "∅"
    tlist = lambda xs: "[" + ", ".join(dec(i) for i in xs) + "]"

    def ctx(d: int, pos: int, mark: tuple[str, str] = ("⟪", "⟫"), before: int = 10, after: int = 2) -> str:
        x = docs_list[d]
        s = tok.decode(x[max(0, pos - before) : pos]) + mark[0] + tok.decode([x[pos]]) + mark[1] + tok.decode(x[pos + 1 : pos + 1 + after])
        return s.replace("\n", "⏎").replace("\r", "␍")

    cards_out: list[tuple[str, str]] = []
    key_out: dict[str, dict] = {}
    pop_summary: dict[str, dict] = {}
    idr = random.Random(f"tga-blind-ids-{stem}")

    for l in att_layers:
        sp = AttnSpec(**ckpt["specs"][l])
        lay = layout[l]
        parts = anatomy.layer_parts(model_id, l)
        g1 = None if parts.n1 is None else arch.norm_scale(model_id, lay, parts.n1, device)
        has_prev = l > 0
        s2 = metric.s2(model_id, "in", l, device) if has_prev else None
        J_in = J_out[l - 1].to(device) if has_prev else None
        K_in = K_out[l - 1].to(device) if has_prev else None
        G_mat = metric.read_metric(model_id, J_in, s2) if has_prev else None

        Wq_rot, Wk_rot = _rotated_weight_rows(sp, cache.teacher_weights[l], [rot_bases[(l, kv)] for kv in range(sp.kv_heads)])
        weights_by_cond = {
            "tga": (ckpt["layers"][l]["q_proj"], ckpt["layers"][l]["k_proj_frozen"]),
            "ica": (ckpt["init_q_proj"][l], ckpt["init_k_proj"][l]),
            "rotated": (Wq_rot, Wk_rot),
        }

        for cond in CONDITIONS:
            a = acc[(l, cond)]
            pop_summary[f"L{l}_{cond}"] = {
                "key_pr": a.key_pr_sum / max(1, a.n_docs),
                "q_pr": a.q_pr_sum / max(1, a.n_docs),
                "work_pr": a.work_pr_sum / max(1, a.n_docs),
            }

            Wq_raw, Wk_raw = weights_by_cond[cond]
            Wq_cov = _scale_input_rows(Wq_raw.to(device), g1, model_id)
            Wk_cov = _scale_input_rows(Wk_raw.to(device), g1, model_id)

            # Layer-wide S, S_z, R reads (identically computed for all 3 conditions)
            reads_cond = {}
            for side, cov in (("k", Wk_cov), ("q", Wq_cov)):
                cs = cov @ K_in if K_in is not None else cov
                cs_u = cs / cs.norm(dim=1, keepdim=True).clamp_min(1e-30)
                st = s_tops(cs_u, emb, (1,), NTOK)
                if has_prev:
                    rr = layer_reads(
                        metric.to_vector(cov, G_mat).T,
                        unembed,
                        gamma,
                        J_in,
                        signs=(1,),
                        k=NTOK,
                        kz=NTOK,
                        softcap=cap,
                        centre=centre,
                    )
                    r_ids = rr["ids"][1].cpu()
                else:
                    r_ids = torch.full((cov.shape[0], NTOK), -1, dtype=torch.long)
                reads_cond[side] = {
                    "S": st["raw", 1][0].cpu(),
                    "S_z": st["z", 1][0].cpu(),
                    "R": r_ids,
                }

            # Assemble per-doc tensors
            k_vals = torch.stack(a.k_top_val, dim=0)  # [N, NU]
            k_poss = torch.stack(a.k_top_pos, dim=0)  # [N, NU]
            e_vals = torch.stack(a.e_top_val, dim=0)  # [N, NU, G]
            e_qpos = torch.stack(a.e_top_qpos, dim=0)  # [N, NU, G]
            e_kpos = torch.stack(a.e_top_kpos, dim=0)  # [N, NU, G]
            e_sh = torch.stack(a.e_top_share, dim=0)  # [N, NU, G]
            e_am = torch.stack(a.e_top_amass, dim=0)  # [N, NU, G]

            work_tot_layer = a.all_work_abs.sum(dim=1).clamp_min(1e-12)  # [KV]
            n_t = a.tok_n[:P]
            tot_even = n_t.sum().clamp_min(1)

            for j, (kv, c) in enumerate(a.sampled):
                best_g = int(a.work_abs[j].argmax().item())
                best_h = kv * sp.gqa_groups + best_g
                best_h_share = float((a.work_abs[j, best_g] / a.work_abs[j].sum().clamp_min(1e-12)).item())
                work_share = float((a.all_work_abs[kv, c] / work_tot_layer[kv]).item())

                # Key tuning curve + R^2
                mk = a.k_sum[:P, j] / n_t.clamp_min(1)
                muk = (mk * n_t).sum() / tot_even
                vk = (a.k_sq[:P, j].sum() / tot_even - muk * muk).clamp_min(1e-30)
                r2_k = float(((n_t * (mk - muk).pow(2)).sum() / tot_even / vk).item())
                tune_k = pool[torch.where(n_t > 0, mk - muk, torch.full_like(mk, -1e9)).topk(NTOK).indices.cpu()].tolist()

                # Query tuning curve (on best_h) + R^2
                mq = a.q_sum[:P, j, best_g] / n_t.clamp_min(1)
                muq = (mq * n_t).sum() / tot_even
                vq = (a.q_sq[:P, j, best_g].sum() / tot_even - muq * muq).clamp_min(1e-30)
                r2_q = float(((n_t * (mq - muq).pow(2)).sum() / tot_even / vq).item())
                tune_q = pool[torch.where(n_t > 0, mq - muq, torch.full_like(mq, -1e9)).topk(NTOK).indices.cpu()].tolist()

                ik = kv * sp.head_dim + c
                iq = best_h * sp.head_dim + c

                def _read_str(side: str, idx: int) -> str:
                    rd = reads_cond[side]
                    s_toks = keep[rd["S"][idx]].tolist()
                    sz_toks = keep[rd["S_z"][idx]].tolist()
                    out_s = f"S read {tlist(s_toks)} · S_z read {tlist(sz_toks)}"
                    if has_prev:
                        r_toks = keep[rd["R"][idx]].tolist()
                        out_s += f" · R read {tlist(r_toks)}"
                    return out_s

                # Top 6 key firings (1 per doc)
                kv_j = k_vals[:, j]
                kp_j = k_poss[:, j]
                k_ord = kv_j.argsort(descending=True).tolist()
                k_peak = max(float(kv_j[k_ord[0]].item()), 1e-12)
                k_lines = []
                k_ratios = []
                for o in k_ord[:NCTX]:
                    rat = float(kv_j[o].item()) / k_peak
                    k_ratios.append(rat)
                    k_lines.append(f"  - {rat:.2f} {ctx(a.doc_ids[o], int(kp_j[o].item()), ('⟪', '⟫'))}")

                # Top 6 attention events on best_h (1 per doc)
                ev_j = e_vals[:, j, best_g]
                eq_j = e_qpos[:, j, best_g]
                ek_j = e_kpos[:, j, best_g]
                es_j = e_sh[:, j, best_g]
                ea_j = e_am[:, j, best_g]
                e_ord = ev_j.argsort(descending=True).tolist()
                e_peak = max(float(ev_j[e_ord[0]].item()), 1e-12)
                e_lines = []
                e_ratios = []
                for o in e_ord[:NCTX]:
                    rat = float(ev_j[o].item()) / e_peak
                    e_ratios.append(rat)
                    d_id = a.doc_ids[o]
                    qp = int(eq_j[o].item())
                    kp = int(ek_j[o].item())
                    sh = float(es_j[o].item())
                    am = float(ea_j[o].item())
                    e_lines.append(
                        f"  - {rat:.2f} {ctx(d_id, qp, ('⟦', '⟧'))}"
                        f" ← key {qp - kp} back ({sh:.2f} of logit work, attn {am:.2f}):"
                        f" {ctx(d_id, kp, ('⟪', '⟫'), before=8, after=0)}"
                    )

                cid = "".join(idr.choice(ALPHABET) for _ in range(5))
                while cid in key_out:
                    cid = "".join(idr.choice(ALPHABET) for _ in range(5))

                card = "\n".join([
                    f"### Unit {cid} (layer {l} of {n_layers})",
                    "",
                    "**Keys** (where the unit activates on a key token `⟪ ⟫`)",
                    f"- tuning curve: {tlist(tune_k)}",
                    f"- {_read_str('k', ik)}",
                    "- top firings (strength relative to the top one):",
                    *k_lines,
                    "",
                    "**Queries & attention** (where a query `⟦ ⟧` pulls attention via this channel, with the top key)",
                    f"- tuning curve: {tlist(tune_q)}",
                    f"- {_read_str('q', iq)}",
                    "- top attention events (strength relative to the top one):",
                    *e_lines,
                    "",
                ])
                cards_out.append((cid, card))
                key_out[cid] = {
                    "model": stem,
                    "layer": l,
                    "kind": cond,
                    "kv": kv,
                    "channel": c,
                    "best_head": best_h,
                    "best_head_share": best_h_share,
                    "work_share": work_share,
                    "r2_k": r2_k,
                    "r2_q": r2_q,
                    "k_pos_rate": float(a.k_pos_count[j].item() / max(1, a.n_tok_total)),
                    "q_pos_rate": float(a.q_pos_count[j, best_g].item() / max(1, a.n_tok_total)),
                    "k_ratio_mean": float(np.mean(k_ratios[1:])),
                    "e_ratio_mean": float(np.mean(e_ratios[1:])),
                    "is_nullspace": bool(c >= ica_data["bases"][(l, kv)]["rank"]),
                }

    random.Random(f"tga-blind-order-{stem}").shuffle(cards_out)
    out_dir = Path(args.dir)
    (out_dir / "batches").mkdir(parents=True, exist_ok=True)
    (out_dir / "ratings").mkdir(parents=True, exist_ok=True)
    (out_dir / f"cards_{stem}.md").write_text("\n".join(c for _, c in cards_out))
    (out_dir / f"key_{stem}.json").write_text(
        json.dumps({"model_id": model_id, "ckpt": str(ckpt_path), "pop": pop_summary, "order": [c for c, _ in cards_out], "units": key_out}, indent=1)
    )
    (out_dir / "rater_prompt.md").write_text(RATER_PROMPT)
    (out_dir / "schema.json").write_text(json.dumps(SCHEMA, indent=1))

    n_batches = 0
    for i in range(0, len(cards_out), PER_BATCH):
        batch_text = RATER_PROMPT + "\n" + "\n\n".join(c.strip() for _, c in cards_out[i : i + PER_BATCH]) + "\n"
        (out_dir / "batches" / f"{stem}_{i // PER_BATCH}.md").write_text(batch_text)
        n_batches += 1

    # Print diagnostic summary (never shown to raters)
    print(f"\n[{stem}] wrote {len(cards_out)} cards across {n_batches} batches in {out_dir}")
    for cond in CONDITIONS:
        us = [u for u in key_out.values() if u["kind"] == cond]
        print(
            f"  {cond:8s}: n={len(us):2d} | R²_k={np.mean([u['r2_k'] for u in us]):.3f}, R²_q={np.mean([u['r2_q'] for u in us]):.3f} "
            f"| best_h_share={np.mean([u['best_head_share'] for u in us]):.2f} "
            f"| k_rel={np.mean([u['k_ratio_mean'] for u in us]):.2f}, e_rel={np.mean([u['e_ratio_mean'] for u in us]):.2f} "
            f"| nullspace={sum(u['is_nullspace'] for u in us)}"
        )


# ---------------------------------------------------------------- scoring


def auc(a, b) -> float:
    a, b = np.asarray(a, float), np.asarray(b, float)
    return float((a[:, None] > b[None]).mean() + 0.5 * (a[:, None] == b[None]).mean())


def rank(x) -> np.ndarray:
    x = np.asarray(x, float)
    r = np.empty(len(x))
    r[x.argsort(kind="stable")] = np.arange(len(x))
    for v in np.unique(x):
        r[x == v] = r[x == v].mean()
    return r


def spearman(a, b) -> float:
    a, b = np.asarray(a, float), np.asarray(b, float)
    if np.std(a) == 0 or np.std(b) == 0:
        return float("nan")
    return float(np.corrcoef(rank(a), rank(b))[0, 1])


def score_ratings(args) -> None:
    d = Path(args.dir)
    key: dict[str, dict] = {}
    pops: dict[str, dict] = {}
    for p in sorted(d.glob("key_*.json")):
        blob = json.loads(p.read_text())
        key |= blob["units"]
        pops[p.stem.removeprefix("key_")] = blob.get("pop", {})

    R: dict[str, dict[str, dict]] = defaultdict(dict)
    for p in sorted((d / "ratings").glob("*.json")):
        # filename convention: <rater>__<model>_<batch>.json
        rater = p.stem.split("__", 1)[0]
        x = json.loads(p.read_text())
        payload = x.get("data") if isinstance(x, dict) and x.get("data") else x
        for r in payload["ratings"]:
            if r["id"] in key:
                R[rater][r["id"]] = r

    raters = sorted(R)
    if not raters:
        raise SystemExit(f"No ratings found in {d / 'ratings'}")
    models = sorted({u["model"] for u in key.values()})
    rng = np.random.default_rng(0)

    def boot(a, b, n: int = 4000) -> list[float]:
        a, b = np.asarray(a, float), np.asarray(b, float)
        vals = [auc(rng.choice(a, len(a)), rng.choice(b, len(b))) for _ in range(n)]
        return np.percentile(vals, [2.5, 97.5]).tolist()

    rated = [i for i in key if any(i in R[r] for r in raters)]
    pooled = {i: float(np.mean([R[r][i]["overall"] for r in raters if i in R[r]])) for i in rated}
    pooled_k = {i: float(np.mean([R[r][i]["keys"] for r in raters if i in R[r]])) for i in rated}
    pooled_q = {i: float(np.mean([R[r][i]["queries"] for r in raters if i in R[r]])) for i in rated}

    res: dict = {"raters": raters, "models": {}, "agreement": {}, "layers": {}}
    lines = [
        "# Blind legibility check: Canonical TGA vs. Unretrofitted ICA vs. Random Rotation",
        "",
        (
            f"`tga_retrofit/blind.py`: {len(rated)} cards ({', '.join(models)}), raters "
            f"{', '.join(raters)}. AUC is the chance a random unit of condition A outrates condition B "
            "(ties half), with 95% bootstrap CI over cards; `pooled` averages each card across raters."
        ),
    ]

    scopes = [*models, "pooled"] if len(models) > 1 else models
    for scope in scopes:
        ids = [i for i in rated if scope in ("pooled", key[i]["model"])]
        counts = {c: sum(key[i]["kind"] == c for i in ids) for c in CONDITIONS}
        lines += [
            "",
            f"## {scope}: {counts['tga']} TGA, {counts['ica']} ICA, {counts['rotated']} rotated",
            "",
            "| rater | TGA k / q / ov | ICA k / q / ov | Rot k / q / ov | ≥4 ov (TGA / ICA / Rot) | AUC TGA>Rot | AUC ICA>Rot | AUC TGA>ICA |",
            "|---|---|---|---|---|---|---|---|",
        ]
        res["models"][scope] = {}
        for r in [*raters, "pooled"]:
            row = {}
            for cond in CONDITIONS:
                ks = [i for i in ids if key[i]["kind"] == cond and (r == "pooled" or i in R[r])]
                if r == "pooled":
                    get = lambda i, f: float(np.mean([R[x][i][f] for x in raters if i in R[x]]))
                else:
                    get = lambda i, f, r=r: float(R[r][i][f])
                row[cond] = {f: [get(i, f) for i in ks] for f in ("keys", "queries", "overall")}

            auc_tr, ci_tr = auc(row["tga"]["overall"], row["rotated"]["overall"]), boot(row["tga"]["overall"], row["rotated"]["overall"])
            auc_ir, ci_ir = auc(row["ica"]["overall"], row["rotated"]["overall"]), boot(row["ica"]["overall"], row["rotated"]["overall"])
            auc_ti, ci_ti = auc(row["tga"]["overall"], row["ica"]["overall"]), boot(row["tga"]["overall"], row["ica"]["overall"])

            # Also keys-only and queries-only TGA vs ICA AUCs
            auc_ti_k = auc(row["tga"]["keys"], row["ica"]["keys"])
            auc_ti_q = auc(row["tga"]["queries"], row["ica"]["queries"])

            stat = {
                c: {f: float(np.mean(row[c][f])) for f in ("keys", "queries", "overall")}
                for c in CONDITIONS
            } | {
                "ge4": {c: float(np.mean(np.array(row[c]["overall"]) >= 4)) for c in CONDITIONS},
                "ge35": {c: float(np.mean(np.array(row[c]["overall"]) >= 3.5)) for c in CONDITIONS},
                "auc_tga_rot": [auc_tr, *ci_tr],
                "auc_ica_rot": [auc_ir, *ci_ir],
                "auc_tga_ica": [auc_ti, *ci_ti],
                "auc_tga_ica_keys": auc_ti_k,
                "auc_tga_ica_queries": auc_ti_q,
            }
            res["models"][scope][r] = stat

            f3 = lambda s: " / ".join(f"{s[f]:.2f}" for f in ("keys", "queries", "overall"))
            ge4 = " / ".join(f"{stat['ge4'][c]:.0%}" for c in CONDITIONS)
            lines.append(
                f"| {r} | {f3(stat['tga'])} | {f3(stat['ica'])} | {f3(stat['rotated'])} | {ge4} "
                f"| {auc_tr:.2f} [{ci_tr[0]:.2f},{ci_tr[1]:.2f}] "
                f"| {auc_ir:.2f} [{ci_ir[0]:.2f},{ci_ir[1]:.2f}] "
                f"| {auc_ti:.2f} [{ci_ti[0]:.2f},{ci_ti[1]:.2f}] |"
            )

        # Report share rated >=4 by >=3 raters (matching §34's "clean units" definition!)
        clean3 = {}
        clean2 = {}
        for cond in CONDITIONS:
            ks = [i for i in ids if key[i]["kind"] == cond]
            c3 = [sum(R[r][i]["overall"] >= 4 for r in raters if i in R[r]) >= 3 for i in ks]
            c2 = [sum(R[r][i]["overall"] >= 4 for r in raters if i in R[r]) >= 2 for i in ks]
            clean3[cond] = float(np.mean(c3))
            clean2[cond] = float(np.mean(c2))
        p_stat = res["models"][scope]["pooled"]
        lines += [
            "",
            f"- **Clean units (≥3 of {len(raters)} raters ≥4):** TGA `{clean3['tga']:.0%}`, ICA `{clean3['ica']:.0%}`, rotated `{clean3['rotated']:.0%}`"
            f" (≥2 raters ≥4: TGA `{clean2['tga']:.0%}`, ICA `{clean2['ica']:.0%}`, rotated `{clean2['rotated']:.0%}`).",
            f"- **Pooled TGA vs. ICA by side:** keys AUC `{p_stat['auc_tga_ica_keys']:.2f}`, queries AUC `{p_stat['auc_tga_ica_queries']:.2f}`.",
        ]

    lines += ["", "## Rater agreement (Spearman on overall)", ""]
    for i, a_r in enumerate(raters):
        for b_r in raters[i + 1 :]:
            common = sorted(set(R[a_r]) & set(R[b_r]))
            rho = spearman([R[a_r][x]["overall"] for x in common], [R[b_r][x]["overall"] for x in common])
            res["agreement"][f"{a_r} ~ {b_r}"] = rho
            lines.append(f"- `{a_r}` ~ `{b_r}`: {rho:.2f} (n={len(common)})")

    lines += ["", "## Pooled overall by layer (TGA / ICA / rotated)", ""]
    for model in models:
        for l in sorted({key[i]["layer"] for i in rated if key[i]["model"] == model}):
            vals = {}
            for cond in CONDITIONS:
                vs = [pooled[i] for i in rated if key[i]["model"] == model and key[i]["layer"] == l and key[i]["kind"] == cond]
                vals[cond] = float(np.mean(vs)) if vs else float("nan")
            res["layers"][f"{model} L{l}"] = vals
            lines.append(f"- `{model}` L{l}: {vals['tga']:.2f} / {vals['ica']:.2f} / {vals['rotated']:.2f}")

    lines += ["", "## Correlation of pooled overall with unit properties (Spearman)", ""]
    for cond in CONDITIONS:
        cs = [i for i in rated if key[i]["kind"] == cond]
        parts = []
        for f in ("work_share", "best_head_share", "r2_k", "r2_q"):
            rho = spearman([pooled[i] for i in cs], [key[i][f] for i in cs])
            parts.append(f"{f} {rho:+.2f}")
        lines.append(f"- `{cond}` (n={len(cs)}): " + ", ".join(parts))

    def show(i: str) -> str:
        u = key[i]
        labs = " | ".join(f"{r} {R[r][i]['overall']}: {R[r][i]['label']}" for r in raters if i in R[r])
        return f"- `{i}` {u['model']} L{u['layer']} kv{u['kv']} c{u['channel']} ({u['kind']}, work {u['work_share']:.3f}), pooled {pooled[i]:.2f} (k {pooled_k[i]:.2f} / q {pooled_q[i]:.2f}): {labs}"

    for cond in CONDITIONS:
        lines += ["", f"## Top-rated `{cond}` units", ""]
        top_c = sorted((i for i in rated if key[i]["kind"] == cond), key=pooled.get, reverse=True)[:6]
        lines += [show(i) for i in top_c]

    text = "\n".join(lines) + "\n"
    print(text)
    SUMMARY.mkdir(parents=True, exist_ok=True)
    (SUMMARY / "blind_legibility.json").write_text(json.dumps(res, indent=1))
    (SUMMARY / "blind_legibility.md").write_text(text)


def main() -> None:
    ap = argparse.ArgumentParser(prog="python -m tga_retrofit.blind")
    sub = ap.add_subparsers(dest="cmd", required=True)

    pc = sub.add_parser("cards", help="Generate shuffled blind cards for TGA vs ICA vs rotated.")
    pc.add_argument("--model", required=True)
    pc.add_argument("--ckpt", required=True)
    pc.add_argument("--docs", type=int, default=192)
    pc.add_argument("--per", type=int, default=10, help="Units per condition per attention layer")
    pc.add_argument("--batch-size", type=int, default=8)
    pc.add_argument("--seed", type=int, default=0)
    pc.add_argument("--live-only", action="store_true", help="Sample tga and ica only from live-subspace channels (c < rank)")
    pc.add_argument("--device", default=None)
    pc.add_argument("--dir", default=str(BLIND_DIR))

    ps = sub.add_parser("score", help="Score completed ratings in data/blind/ratings/.")
    ps.add_argument("--dir", default=str(BLIND_DIR))

    args = ap.parse_args()
    if args.cmd == "cards":
        generate_cards(args)
    else:
        score_ratings(args)


if __name__ == "__main__":
    main()
