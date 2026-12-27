"""Train, audit, and end-to-end evaluate RoPE bTGA Design 1 (full) and Design 2 (split) on Qwen3.5-2B."""

from __future__ import annotations

import argparse
import gc
import json
import time
from pathlib import Path

import torch
import torch.nn.functional as F
from rslens.ica import moments
from sprout.diagnostics import participation_ratio
from sprout.optim import WSDSchedule, apply_schedule
from torch import Tensor

from analysis.btga_rope.rope_btga import (
    RoPEFullBTGALayer,
    RoPESplitBTGALayer,
    patch_rope_students,
)
from tga_retrofit.adapter import (
    ModelAdapter,
    TeacherAttention,
    apply_rope,
    causal_mask,
    default_device,
    default_dtype,
)
from tga_retrofit.cache import TeacherCache
from tga_retrofit.distill import (
    DEFAULT_BATCH_SIZE,
    DEFAULT_LR,
    _build_batch_schedule,
    _chunked_vocab_kl_dloss,
    build_optimizers,
    kl_rows,
)
from tga_retrofit.paths import (
    SUMMARY,
    cache_dir,
    ica_path,
    model_stem,
    q_ica_path,
    run_dir,
)
from tga_retrofit.tga import rms_normalize


def _layer_step_gated_mse_rope(
    teacher: TeacherAttention,
    student,
    x: Tensor,
    cos: Tensor | None,
    sin: Tensor | None,
    mask: Tensor,
    skip: int,
) -> Tensor:
    sp = student.spec
    B, T, _ = x.shape
    use_mask = sp.sliding_window is not None and T > sp.sliding_window
    with torch.no_grad():
        qt, kt = teacher.qk_rope(x, cos, sin)
        v, gate = teacher.v_and_gate(x)
        if use_mask:
            av_t = F.scaled_dot_product_attention(
                qt.to(v.dtype), kt.to(v.dtype), v, attn_mask=mask, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
            )
        else:
            av_t = F.scaled_dot_product_attention(
                qt.to(v.dtype), kt.to(v.dtype), v, is_causal=True, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
            )
        y_t = teacher.project_out(av_t.transpose(1, 2).reshape(B, T, sp.q_heads * sp.head_dim), gate)[:, skip:]
        y_t_sq = y_t.pow(2).mean().clamp_min(1e-6)

    qs, ks = student.qk(x, cos, sin)
    if use_mask:
        av_s = F.scaled_dot_product_attention(
            qs.to(v.dtype), ks.to(v.dtype), v, attn_mask=mask, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
        )
    else:
        av_s = F.scaled_dot_product_attention(
            qs.to(v.dtype), ks.to(v.dtype), v, is_causal=True, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
        )
    y_s = teacher.project_out(av_s.transpose(1, 2).reshape(B, T, sp.q_heads * sp.head_dim), gate)[:, skip:]
    return (y_s - y_t).pow(2).mean() / y_t_sq


@torch.no_grad()
def evaluate_local_and_audit(
    cache: TeacherCache,
    teachers: dict[int, TeacherAttention],
    students: dict[int, RoPEFullBTGALayer | RoPESplitBTGALayer],
    masks: dict[int, Tensor],
    ropes: dict[int, tuple[Tensor | None, Tensor | None]],
    init_weights: dict[int, tuple[Tensor, Tensor]],
    *,
    n_eval: int = 32,
    batch_size: int = 8,
    device: torch.device,
) -> dict:
    eval_idx = cache.eval_indices[:n_eval]
    skip = cache.skip
    per_layer = {}

    for l, st in students.items():
        st.eval()
        ta = teachers[l]
        sp = st.spec
        cos, sin = ropes[l]
        mask = masks[l]
        use_mask = sp.sliding_window is not None and cache.seq_len > sp.sliding_window

        rel_mse_sum = 0.0
        kl_sum = 0.0
        q_cut_kl_sum = 0.0
        k_cut_kl_sum = 0.0
        both_cut_kl_sum = 0.0
        n_tok = 0

        u_all, v_all, zq_all, zk_all = [], [], [], []

        for start in range(0, len(eval_idx), batch_size):
            x = cache.load_x(l, eval_idx[start : start + batch_size], device=device)
            B, T, _ = x.shape
            lp_t, _, _ = ta.attn_logp(x, cos, sin, mask)
            v, gate = ta.v_and_gate(x)
            qt, kt = ta.qk_rope(x, cos, sin)
            av_t = F.scaled_dot_product_attention(
                qt.to(v.dtype), kt.to(v.dtype), v, is_causal=not use_mask,
                attn_mask=mask if use_mask else None, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
            )
            y_t = ta.project_out(av_t.transpose(1, 2).reshape(B, T, sp.q_heads * sp.head_dim), gate)[:, skip:]
            y_t_sq = y_t.pow(2).mean().clamp_min(1e-6)

            u, k_neur, qs, ks, z_q, z_k = st.qk_parts(x, cos, sin)
            av_s = F.scaled_dot_product_attention(
                qs.to(v.dtype), ks.to(v.dtype), v, is_causal=not use_mask,
                attn_mask=mask if use_mask else None, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
            )
            y_s = ta.project_out(av_s.transpose(1, 2).reshape(B, T, sp.q_heads * sp.head_dim), gate)[:, skip:]
            rel_mse_sum += ((y_s - y_t).pow(2).mean() / y_t_sq).item() * B

            # Attention KL + SiLU lobe-cut checks (ReLU in place of SiLU without retraining)
            def _attn_kl(q_t: Tensor, k_t: Tensor, *, sp=sp, mask=mask, lp_t=lp_t) -> float:
                k_r = k_t.repeat_interleave(sp.gqa_groups, dim=1) if sp.gqa_groups > 1 else k_t
                lg = torch.matmul(q_t.float(), k_r.float().transpose(-1, -2)) * sp.scaling
                lp_s = lg.masked_fill(~mask, -1e9).log_softmax(dim=-1)
                return kl_rows(lp_t[:, :, skip:], lp_s[:, :, skip:]).mean().item()

            kl_sum += _attn_kl(qs, ks) * B

            # Lobe cuts (replace silu with relu on Q, K, or both)
            u_relu = rms_normalize(F.relu(z_q), st.norm_eps) * st.q_gain.clamp_min(1e-4)
            v_relu = rms_normalize(F.relu(z_k), st.norm_eps)
            u_silu = u.transpose(1, 2)
            v_silu = k_neur.transpose(1, 2)

            def _route(uu: Tensor, vv: Tensor, *, st=st, cos=cos, sin=sin) -> tuple[Tensor, Tensor]:
                if isinstance(st, RoPEFullBTGALayer):
                    Bm = torch.stack([b.float() for b in st.q_bilinear], 0)
                    Cm = torch.stack([c.float() for c in st.k_bilinear], 0)
                    qp = (torch.einsum("bthd,hde->bthe", uu, Bm) + st.q_sink).transpose(1, 2)
                    kp = (torch.einsum("btgd,gde->btge", vv, Cm) + st.k_sink).transpose(1, 2)
                else:
                    rot = st.rot
                    Br = torch.stack([b.float() for b in st.q_bilinear_rot], 0)
                    Cr = torch.stack([c.float() for c in st.k_bilinear_rot], 0)
                    Bf = torch.stack([b.float() for b in st.q_bilinear_free], 0)
                    qr = torch.einsum("bthd,hde->bthe", uu[..., :rot], Br) + st.q_sink[:, :rot]
                    qf = torch.einsum("bthd,hde->bthe", uu[..., rot:], Bf) + st.q_sink[:, rot:]
                    kr = torch.einsum("btgd,gde->btge", vv[..., :rot], Cr) + st.k_sink_rot
                    kf = vv[..., rot:]
                    qp = torch.cat([qr, qf], -1).transpose(1, 2)
                    kp = torch.cat([kr, kf], -1).transpose(1, 2)
                return apply_rope(qp, cos, sin), apply_rope(kp, cos, sin)

            q_rc, k_sc = _route(u_relu, v_silu)
            q_sc, k_rc = _route(u_silu, v_relu)
            q_bc, k_bc = _route(u_relu, v_relu)
            q_cut_kl_sum += _attn_kl(q_rc, k_sc) * B
            k_cut_kl_sum += _attn_kl(q_sc, k_rc) * B
            both_cut_kl_sum += _attn_kl(q_bc, k_bc) * B

            u_all.append(u[:, :, skip:].float().cpu())
            v_all.append(k_neur[:, :, skip:].float().cpu())
            zq_all.append(z_q[:, skip:].float().cpu())
            zk_all.append(z_k[:, skip:].float().cpu())
            n_tok += B

        U = torch.cat(u_all, 0)    # [N, H, T', HD]
        V = torch.cat(v_all, 0)    # [N, KV, T', HD]
        ZQ = torch.cat(zq_all, 0)  # [N, T', H, HD]
        ZK = torch.cat(zk_all, 0)  # [N, T', KV, HD]

        q_rate = float((ZQ > 0).float().mean().item())
        k_rate = float((ZK > 0).float().mean().item())
        q_posE = float((U.clamp_min(0).pow(2).sum() / U.pow(2).sum().clamp_min(1e-12)).item())
        k_posE = float((V.clamp_min(0).pow(2).sum() / V.pow(2).sum().clamp_min(1e-12)).item())
        q_pr = float(participation_ratio(U, dim=-1, order="l2").mean().item())
        k_pr = float(participation_ratio(V, dim=-1, order="l2").mean().item())
        qk_list = [moments(U[:, h].reshape(-1, sp.head_dim))[0].median().item() for h in range(sp.q_heads)]
        kk_list = [moments(V[:, g].reshape(-1, sp.head_dim))[0].median().item() for g in range(sp.kv_heads)]

        # Weight drift (cos to Stage 1 ICA init) — overall and rotary vs free!
        wq0, wk0 = init_weights[l]
        wq1 = st.q_proj.detach().float().cpu().view(sp.q_heads, sp.head_dim, sp.d_model)
        wk1 = st.k_proj.detach().float().cpu().view(sp.kv_heads, sp.head_dim, sp.d_model)
        wq0v = wq0.cpu().view(sp.q_heads, sp.head_dim, sp.d_model)
        wk0v = wk0.cpu().view(sp.kv_heads, sp.head_dim, sp.d_model)
        cos_q = F.cosine_similarity(wq0v, wq1, dim=-1)  # [H, HD]
        cos_k = F.cosine_similarity(wk0v, wk1, dim=-1)  # [KV, HD]
        rot = sp.rotary_dim

        # Twin check on key neurons (max off-diag cos of W_k rows within each KV head)
        twins = 0
        for g in range(sp.kv_heads):
            wn = F.normalize(wk1[g], dim=-1)
            gram = (wn @ wn.T).abs()
            gram.fill_diagonal_(0.0)
            if gram.max().item() > 0.90:
                twins += 1

        per_layer[l] = {
            "rel_mse": rel_mse_sum / n_tok,
            "kl": kl_sum / n_tok,
            "cut_q": q_cut_kl_sum / n_tok,
            "cut_k": k_cut_kl_sum / n_tok,
            "cut_both": both_cut_kl_sum / n_tok,
            "q_rate": q_rate,
            "k_rate": k_rate,
            "q_posE": q_posE,
            "k_posE": k_posE,
            "q_kurt": sum(qk_list) / len(qk_list),
            "k_kurt": sum(kk_list) / len(kk_list),
            "q_pr": q_pr,
            "k_pr": k_pr,
            "q_gain_max": float(st.q_gain.detach().max().item()),
            "twins": twins,
            "cos_q_med": float(cos_q.median().item()),
            "cos_k_med": float(cos_k.median().item()),
            "cos_q_rot": float(cos_q[:, :rot].median().item()),
            "cos_q_free": float(cos_q[:, rot:].median().item()),
            "cos_k_rot": float(cos_k[:, :rot].median().item()),
            "cos_k_free": float(cos_k[:, rot:].median().item()),
            "dWq": float((wq1 - wq0v).norm().item() / wq0v.norm().clamp_min(1e-12).item()),
            "dWk": float((wk1 - wk0v).norm().item() / wk0v.norm().clamp_min(1e-12).item()),
        }

    def _avg(k: str) -> float:
        return sum(m[k] for m in per_layer.values()) / len(per_layer)

    return {
        "mean_rel_mse": _avg("rel_mse"),
        "mean_layer_kl": _avg("kl"),
        "cut_q": _avg("cut_q"),
        "cut_k": _avg("cut_k"),
        "cut_both": _avg("cut_both"),
        "q_rate": _avg("q_rate"),
        "k_rate": _avg("k_rate"),
        "q_posE": _avg("q_posE"),
        "k_posE": _avg("k_posE"),
        "q_kurt": _avg("q_kurt"),
        "k_kurt": _avg("k_kurt"),
        "q_pr": _avg("q_pr"),
        "k_pr": _avg("k_pr"),
        "q_gain_max": max(m["q_gain_max"] for m in per_layer.values()),
        "twins": sum(m["twins"] for m in per_layer.values()),
        "cos_q_med": _avg("cos_q_med"),
        "cos_k_med": _avg("cos_k_med"),
        "cos_q_rot": _avg("cos_q_rot"),
        "cos_q_free": _avg("cos_q_free"),
        "cos_k_rot": _avg("cos_k_rot"),
        "cos_k_free": _avg("cos_k_free"),
        "dWq": _avg("dWq"),
        "dWk": _avg("dWk"),
        "layers": per_layer,
    }


@torch.inference_mode()
def evaluate_e2e_rope(
    adapter: ModelAdapter,
    cache: TeacherCache,
    students: dict[int, RoPEFullBTGALayer | RoPESplitBTGALayer],
    ropes: dict[int, tuple[Tensor | None, Tensor | None]],
    teacher_logits: list[Tensor] | None,
    *,
    n_eval: int = 64,
    batch_size: int = 8,
    device: torch.device,
) -> tuple[dict[str, float], list[Tensor]]:
    eval_idx = cache.eval_indices[:n_eval]
    skip = cache.skip
    t0 = time.time()

    if teacher_logits is None:
        teacher_logits = []
        for start in range(0, len(eval_idx), batch_size):
            ids = cache.docs[eval_idx[start : start + batch_size]].to(device=device, dtype=torch.long)
            teacher_logits.append(adapter.lm(input_ids=ids, use_cache=False).logits[:, skip:-1].cpu())

    for s in students.values():
        s.eval()

    kl_sum, dl_sum, count = 0.0, 0.0, 0
    with patch_rope_students(adapter, students, ropes):
        for bi, start in enumerate(range(0, len(eval_idx), batch_size)):
            ids = cache.docs[eval_idx[start : start + batch_size]].to(device=device, dtype=torch.long)
            bs = ids.shape[0]
            lt = teacher_logits[bi].to(device)
            ls = adapter.lm(input_ids=ids, use_cache=False).logits[:, skip:-1]
            tgt = ids[:, skip + 1 :, None]
            kl_b, dl_b = _chunked_vocab_kl_dloss(lt, ls, tgt)
            kl_sum += kl_b * bs
            dl_sum += dl_b * bs
            count += bs
    return {"kl": kl_sum / max(1, count), "dloss": dl_sum / max(1, count), "secs": time.time() - t0}, teacher_logits


def run_selftest() -> None:
    """Verify exact linear init, freeze equivalence, and NorMuonH+NAdam Hyperball contracts on MPS/CPU."""
    device = default_device()
    cdir = cache_dir("Qwen/Qwen3.5-2B", 512)
    cache = TeacherCache(cdir)
    tvo = cache.ensure_teacher_vo()
    l = cache.att_layers[0]
    sp = cache.specs[l]
    ta = TeacherAttention(sp, cache.teacher_weights[l], vo_weights=tvo[l], compute_dtype=torch.bfloat16).to(device)
    cos, sin = cache.rope_on(l, device)
    mask = causal_mask(cache.seq_len, device, sliding_window=sp.sliding_window)
    x_cal = cache.load_x(l, cache.calib_fit_indices[:4], device=device)

    ica_k = torch.load(ica_path("Qwen/Qwen3.5-2B", 512), map_location="cpu", weights_only=False)["bases"]
    ica_q = torch.load(q_ica_path("Qwen/Qwen3.5-2B", 512), map_location="cpu", weights_only=False)["bases"]
    split_ica = torch.load("data/ica/qwen3.5-2b_T512_split.pt", map_location="cpu", weights_only=False)["bases"]

    st_full = RoPEFullBTGALayer.from_teacher_and_basis(
        sp, cache.teacher_weights[l], [ica_q[(l, h)] for h in range(sp.q_heads)], [ica_k[(l, g)] for g in range(sp.kv_heads)]
    ).to(device)
    st_split = RoPESplitBTGALayer.from_teacher_and_split_basis(
        sp,
        cache.teacher_weights[l],
        [split_ica["q"]["rot"][(l, h)] for h in range(sp.q_heads)],
        [split_ica["q"]["free"][(l, h)] for h in range(sp.q_heads)],
        [split_ica["k"]["rot"][(l, g)] for g in range(sp.kv_heads)],
        [split_ica["k"]["free"][(l, g)] for g in range(sp.kv_heads)],
    ).to(device)

    for name, st in (("Design 1 (full)", st_full), ("Design 2 (split)", st_split)):
        cal = st.calibrate_init(ta, x_cal, cos, sin, mask, cache.skip)
        st.eval()
        q1, k1 = st.qk(x_cal, cos, sin)
        st_frz = st.freeze()
        st_frz.eval()
        q2, k2 = st_frz.qk(x_cal, cos, sin)
        err = max((q1 - q2).abs().max().item(), (k1 - k2).abs().max().item())
        assert err < 2e-4, f"{name} freeze mismatch: {err}"

        # 2-step optimizer smoke test + Hyperball radius check
        init_radii = [m.detach().float().norm().item() for m in st.matrices()]
        opts = build_optimizers({l: st}, lr=DEFAULT_LR)
        st.cast_working_weights(default_dtype(device))
        st.train()
        losses = []
        for _ in range(3):
            for opt in opts:
                opt.zero_grad(set_to_none=True)
            loss = _layer_step_gated_mse_rope(ta, st, x_cal, cos, sin, mask, cache.skip)
            loss.backward()
            for opt in opts:
                opt.step()
            losses.append(loss.item())
        final_radii = [m.detach().float().norm().item() for m in st.matrices()]
        max_rad_err = max(abs(a - b) / max(a, 1e-6) for a, b in zip(init_radii, final_radii))
        assert max_rad_err < 1e-2, f"{name} Hyperball radius drift: {max_rad_err}"
        print(f"  [PASS] {name}: cal={cal} | freeze_err={err:.2e} | rad_err={max_rad_err:.2e} | losses={[round(v,4) for v in losses]}")


def train_variant(
    variant: str,
    *,
    model_id: str = "Qwen/Qwen3.5-2B",
    seq_len: int = 512,
    steps: int = 2000,
    ref_steps: int = 2000,
    batch_size: int = DEFAULT_BATCH_SIZE,
    lr: float = DEFAULT_LR,
    seed: int = 0,
    teacher_logits: list[Tensor] | None = None,
) -> tuple[dict, list[Tensor]]:
    device = default_device()
    compute_dtype = default_dtype(device)
    cdir = cache_dir(model_id, seq_len)
    cache = TeacherCache(cdir)
    teacher_vo = cache.ensure_teacher_vo()

    run_name = f"btga_{variant}_s{steps}"
    out_dir = run_dir(model_id, run_name)
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"\n=== Training {run_name} on {model_id} (dev={device}, dtype={compute_dtype}, steps={steps}, B={batch_size}, lr={lr}) ===", flush=True)

    teachers: dict[int, TeacherAttention] = {}
    students: dict[int, RoPEFullBTGALayer | RoPESplitBTGALayer] = {}
    masks: dict[int, Tensor] = {}
    ropes: dict[int, tuple[Tensor | None, Tensor | None]] = {}
    init_weights: dict[int, tuple[Tensor, Tensor]] = {}

    if variant == "rope_full":
        ica_k = torch.load(ica_path(model_id, seq_len), map_location="cpu", weights_only=False)["bases"]
        ica_q = torch.load(q_ica_path(model_id, seq_len), map_location="cpu", weights_only=False)["bases"]
    elif variant == "rope_split":
        split_ica = torch.load(Path("data/ica") / f"{model_stem(model_id)}_T{seq_len}_split.pt", map_location="cpu", weights_only=False)["bases"]
    else:
        raise ValueError(f"Unknown variant: {variant}")

    calib_batch = cache.calib_fit_indices[:16]
    for l in cache.att_layers:
        sp = cache.specs[l]
        masks[l] = causal_mask(seq_len, device, sliding_window=sp.sliding_window)
        ropes[l] = cache.rope_on(l, device)
        ta = TeacherAttention(sp, cache.teacher_weights[l], vo_weights=teacher_vo[l], compute_dtype=compute_dtype).to(device)
        if variant == "rope_full":
            st = RoPEFullBTGALayer.from_teacher_and_basis(
                sp, cache.teacher_weights[l], [ica_q[(l, h)] for h in range(sp.q_heads)], [ica_k[(l, g)] for g in range(sp.kv_heads)]
            ).to(device)
        else:
            st = RoPESplitBTGALayer.from_teacher_and_split_basis(
                sp,
                cache.teacher_weights[l],
                [split_ica["q"]["rot"][(l, h)] for h in range(sp.q_heads)],
                [split_ica["q"]["free"][(l, h)] for h in range(sp.q_heads)],
                [split_ica["k"]["rot"][(l, g)] for g in range(sp.kv_heads)],
                [split_ica["k"]["free"][(l, g)] for g in range(sp.kv_heads)],
            ).to(device)
        x_cal = cache.load_x(l, calib_batch, device=device)
        cal = st.calibrate_init(ta, x_cal, ropes[l][0], ropes[l][1], masks[l], cache.skip)
        teachers[l] = ta
        students[l] = st
        init_weights[l] = (st.q_proj.detach().float().cpu().clone(), st.k_proj.detach().float().cpu().clone())
        print(f"  init L{l}: {cal}", flush=True)

    init_audit = evaluate_local_and_audit(cache, teachers, students, masks, ropes, init_weights, n_eval=16, device=device)
    print(f"  init local: rel_mse={init_audit['mean_rel_mse']:.5f} layer_kl={init_audit['mean_layer_kl']:.4f}", flush=True)

    # Stream training batches from memmap (OS page cache keeps hot slices in unified RAM without bloating MPS pool)
    from concurrent.futures import ThreadPoolExecutor

    local_schedule = _build_batch_schedule(cache.n_train, steps, batch_size, seed)
    print(f"  training on n_train={cache.n_train} docs ({cache.train_layer_bytes / 1024**3:.2f} GB/layer, page-cached streaming)", flush=True)

    optimizers = build_optimizers(students, lr=lr)
    for st in students.values():
        st.cast_working_weights(compute_dtype)
        st.train()

    def _fetch_cpu(step_idx: int) -> dict[int, Tensor]:
        gidx = [cache.n_calib + i for i in local_schedule[step_idx]]
        return {l: cache.load_x(l, gidx, device=torch.device("cpu")) for l in cache.att_layers}

    skip = cache.skip
    t_train = time.perf_counter()
    running = 0.0
    log_every = 200
    schedule = WSDSchedule(total_steps=steps, ref_steps=ref_steps)
    with ThreadPoolExecutor(max_workers=1) as pool:
        fut = pool.submit(_fetch_cpu, 0)
        for step in range(steps):
            x_cpu = fut.result()
            if step + 1 < steps:
                fut = pool.submit(_fetch_cpu, step + 1)

            mult = schedule.multiplier(step + 1)
            apply_schedule(optimizers, schedule, step + 1)
            for opt in optimizers:
                opt.zero_grad(set_to_none=True)

            step_loss = 0.0
            for l in cache.att_layers:
                x = x_cpu[l].to(device)
                cos, sin = ropes[l]
                loss_l = _layer_step_gated_mse_rope(teachers[l], students[l], x, cos, sin, masks[l], skip)
                loss_l.backward()
                step_loss += loss_l.detach().item()
            for opt in optimizers:
                opt.step()
            running += step_loss / len(cache.att_layers)

            if (step + 1) % log_every == 0 or step == steps - 1:
                cnt = log_every if (step + 1) % log_every == 0 else (step + 1) % log_every
                dt = time.perf_counter() - t_train
                print(
                    f"  step {step+1:4d}/{steps} | rel_mse={running/cnt:.5f} | lr_mult={mult:.3f} | "
                    f"{1000*dt/(step+1):.1f} ms/step ({dt:.1f}s)",
                    flush=True,
                )
                running = 0.0

    train_secs = time.perf_counter() - t_train
    del optimizers
    gc.collect()
    if device.type == "mps":
        torch.mps.empty_cache()

    frozen_students = {l: st.freeze() for l, st in students.items()}
    for st in frozen_students.values():
        st.cast_working_weights(compute_dtype)

    final_audit = evaluate_local_and_audit(cache, teachers, frozen_students, masks, ropes, init_weights, n_eval=32, device=device)
    print(
        f"  frozen audit: rel_mse={final_audit['mean_rel_mse']:.5f} layer_kl={final_audit['mean_layer_kl']:.4f} "
        f"q/k_kurt={final_audit['q_kurt']:.2f}/{final_audit['k_kurt']:.2f} "
        f"cut(Q/K/both)={final_audit['cut_q']:.3f}/{final_audit['cut_k']:.3f}/{final_audit['cut_both']:.3f} "
        f"cos_init(Q/K)={final_audit['cos_q_med']:.3f}/{final_audit['cos_k_med']:.3f} "
        f"(rot={final_audit['cos_q_rot']:.3f}/{final_audit['cos_k_rot']:.3f} "
        f"free={final_audit['cos_q_free']:.3f}/{final_audit['cos_k_free']:.3f}) "
        f"twins={final_audit['twins']}/12 qg_max={final_audit['q_gain_max']:.1f}",
        flush=True,
    )

    # Full 64-doc e2e eval (pinned & frozen)
    from transformers import AutoModelForCausalLM

    lm = AutoModelForCausalLM.from_pretrained(model_id, dtype=compute_dtype).to(device).eval().requires_grad_(False)
    adapter = ModelAdapter(model_id, lm, layers=cache.att_layers)
    pinned_e2e, teacher_logits = evaluate_e2e_rope(adapter, cache, students, ropes, teacher_logits, n_eval=64, batch_size=8, device=device)
    frozen_e2e, _ = evaluate_e2e_rope(adapter, cache, frozen_students, ropes, teacher_logits, n_eval=64, batch_size=8, device=device)
    print(f"  e2e pinned: KL={pinned_e2e['kl']:.4f} Δloss={pinned_e2e['dloss']:+.4f}", flush=True)
    print(f"  e2e frozen: KL={frozen_e2e['kl']:.4f} Δloss={frozen_e2e['dloss']:+.4f}", flush=True)
    del adapter, lm
    gc.collect()
    if device.type == "mps":
        torch.mps.empty_cache()

    ckpt = {
        "variant": variant,
        "model_id": model_id,
        "run_name": run_name,
        "steps": steps,
        "train_secs": train_secs,
        "specs": {l: cache.specs[l].__dict__ for l in cache.att_layers},
        "layers": {l: {k: v.detach().cpu() for k, v in st.state_dict().items()} for l, st in frozen_students.items()},
        "init_q_proj": {l: init_weights[l][0] for l in cache.att_layers},
        "init_k_proj": {l: init_weights[l][1] for l in cache.att_layers},
        "metrics": {
            "init_local": {"mean_rel_mse": init_audit["mean_rel_mse"], "mean_layer_kl": init_audit["mean_layer_kl"]},
            "frozen_audit": final_audit,
            "pinned_e2e": pinned_e2e,
            "frozen_e2e": frozen_e2e,
        },
    }
    torch.save(ckpt, out_dir / "checkpoint.pt")
    print(f"  saved checkpoint to {out_dir / 'checkpoint.pt'}", flush=True)
    return ckpt["metrics"], teacher_logits


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--variants", nargs="+", default=["rope_full", "rope_split"])
    ap.add_argument("--steps", type=int, default=2000)
    args = ap.parse_args()

    if args.selftest:
        run_selftest()
        return

    all_metrics = {}
    teacher_logits = None
    for v in args.variants:
        m, teacher_logits = train_variant(v, steps=args.steps, ref_steps=args.steps, teacher_logits=teacher_logits)
        all_metrics[v] = m

    out_json = SUMMARY / "btga_rope_qwen3.5-2b.json"
    out_json.write_text(json.dumps(all_metrics, indent=2) + "\n")
    print(f"\nWrote summary metrics to {out_json}", flush=True)


if __name__ == "__main__":
    main()
