"""Stage 3 — Fast cached local distillation and evaluation for pre-norm SiLU TGA/DGA (NoPE).

Trains every target attention layer locally against the frozen teacher's attention probabilities
``KL(A_T || A_S)`` directly from ``TeacherCache`` using packed-bucket ``NorMuonH`` (Hyperball on
``q_proj``/``k_proj``) + ``NAdam`` (on ``q_gain``) under the ``pretrain-experiment`` WSD+rsqrt
schedule (2% warmup and ``1/sqrt(t)`` decay past 75% of ``ref_steps``, plus 25% ``1 - sqrt(u)``
cooldown to 0). Defaults to canonical TGA (condition ``S``: unpinned Q SiLU with ``q_gain > 0`` +
pinned K SiLU at ``b = 0.0``). After distillation, ``freeze()`` folds key pinning stats and ``b``
into ``(k_proj_frozen, k_bias_frozen)``.
"""

from __future__ import annotations

import json
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import torch
import torch.nn.functional as F
from torch import Tensor

from .adapter import (
    ModelAdapter,
    TeacherAttention,
    causal_mask,
    default_device,
    parse_dtype,
)
from .cache import DEFAULT_N_EVAL_E2E, DEFAULT_N_EVAL_LAYER, TeacherCache
from .ica import fit_joint_ica_subspace, fit_skew_ica_subspace, make_control_basis
from .optim import build_optimizers, lr_multiplier, resolve_schedule, set_lr_multiplier
from .paths import SUMMARY, ica_path, model_stem, run_dir
from .tga import DEFAULT_THRESHOLD, TGALayer

DEFAULT_LR = 3e-2
DEFAULT_BATCH_SIZE = 16
DEFAULT_STEPS = 4000


def kl_rows(lp_t: Tensor, lp_s: Tensor) -> Tensor:
    """Row-wise ``KL(p_T || p_S)`` from log-probabilities (last dim)."""
    return (lp_t.exp() * (lp_t - lp_s)).sum(dim=-1)


def pr_rows(y: Tensor) -> Tensor:
    """Participation ratio ``1 / sum(u^4)`` of each unit-normalized row."""
    u = F.normalize(y.float(), dim=-1)
    return 1.0 / u.pow(4).sum(dim=-1).clamp_min(1e-30)


def pr_abs(w: Tensor) -> Tensor:
    """L1/L2 participation ratio ``(sum |w|)^2 / sum w^2`` along the last dim."""
    a = w.float().abs()
    return a.sum(dim=-1).square() / a.square().sum(dim=-1).clamp_min(1e-30)


def tga_work_pr(lp: Tensor, q: Tensor, k: Tensor, scaling: float, skip: int) -> float:
    """Mean query work participation ratio over channels in a TGA/DGA layer."""
    A = lp.exp()
    B, H, T, HD = q.shape
    KV = k.shape[1]
    G = H // KV
    n = torch.arange(1, T + 1, device=k.device, dtype=k.dtype)[None, None, :, None]
    cm = k.cumsum(dim=2) / n
    dk = torch.matmul(A.view(B, KV, G, T, T), k.unsqueeze(2)) - cm.unsqueeze(2)
    w = (q.view(B, KV, G, T, HD) * dk) * scaling
    return pr_abs(w[:, :, :, skip:]).mean().item()


def _load_bases_for_init(
    cache: TeacherCache,
    basis_kind: str,
    device: torch.device,
) -> dict[int, list[dict[str, Tensor | int]]]:
    """Load or build per-layer, per-KV-head basis dicts for ``basis_kind``."""
    kind = basis_kind.lower()
    ica_data = None
    if kind in ("ica", "ica-neg"):
        p = ica_path(cache.model_id, cache.seq_len)
        if not p.exists():
            raise FileNotFoundError(f"ICA basis not found at {p}; run `tga-retrofit ica` first")
        ica_data = torch.load(p, weights_only=False)["bases"]

    out: dict[int, list[dict[str, Tensor | int]]] = {}
    even_idx = cache.calib_fit_indices
    for l in cache.att_layers:
        sp = cache.specs[l]
        if ica_data is not None:
            out[l] = [
                make_control_basis(torch.empty(1, sp.head_dim), kind, ica_entry=ica_data[(l, g)])
                for g in range(sp.kv_heads)
            ]
        else:
            ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=cache.dtype).to(device)
            xe = cache.load_x(l, even_idx, device=device)
            qe, ke = ta.qk(xe, apply_norms=True)
            ke = ke[:, cache.skip:].reshape(-1, sp.kv_heads, sp.head_dim).cpu()
            if kind == "skew-ica":
                out[l] = [
                    fit_skew_ica_subspace(ke[:, g], seed=100 * l + g, ica_device=device)
                    for g in range(sp.kv_heads)
                ]
            elif kind in ("joint-ica", "skew-joint-ica"):
                G = sp.gqa_groups
                qe_cpu = qe[:, cache.skip:].cpu()
                jmode = "skew-joint" if kind == "skew-joint-ica" else "joint"
                out[l] = [
                    fit_joint_ica_subspace(
                        qe_cpu[:, :, g * G : (g + 1) * G].reshape(-1, sp.head_dim),
                        ke[:, g],
                        mode=jmode,
                        seed=100 * l + g,
                        ica_device=device,
                    )
                    for g in range(sp.kv_heads)
                ]
            else:
                out[l] = [
                    make_control_basis(ke[:, g], kind, seed=100 * l + g)
                    for g in range(sp.kv_heads)
                ]
    return out


@torch.no_grad()
def evaluate_local(
    cache: TeacherCache,
    teachers: dict[int, TeacherAttention],
    students: dict[int, TGALayer],
    masks: dict[int, Tensor],
    ropes: dict[int, tuple[Tensor | None, Tensor | None]],
    init_weights: dict[int, tuple[Tensor, Tensor]],
    *,
    n_eval: int = DEFAULT_N_EVAL_LAYER,
    batch_size: int = 8,
    device: torch.device,
) -> dict[str, object]:
    """Teacher-forced per-layer evaluation on held-out odd docs."""
    eval_idx = cache.eval_indices[:n_eval]
    skip = cache.skip
    was_training = {l: s.training for l, s in students.items()}
    for s in students.values():
        s.eval()

    acc = {
        l: {"kl": 0.0, "pass": 0.0, "zmean": 0.0, "zstd": 0.0, "key_pr": 0.0, "work_pr": 0.0, "n": 0}
        for l in students
    }
    for start in range(0, len(eval_idx), batch_size):
        batch = eval_idx[start : start + batch_size]
        bs = len(batch)
        for l, student in students.items():
            x = cache.load_x(l, batch, device=device)
            cos, sin = ropes[l]
            lp_t, _, _ = teachers[l].attn_logp(x, cos, sin, masks[l])
            lp_s, q_s, k_s, z_s = student.attn_logp(x, masks[l], return_all=True)
            a = acc[l]
            a["kl"] += kl_rows(lp_t, lp_s)[..., skip:].mean().item() * bs
            zv = z_s[:, skip:]
            a["pass"] += (zv > student.threshold).float().mean().item() * bs
            a["zmean"] += zv.mean().item() * bs
            a["zstd"] += zv.std().item() * bs
            a["key_pr"] += pr_rows(k_s[:, :, skip:]).mean().item() * bs
            a["work_pr"] += tga_work_pr(lp_s, q_s, k_s, student.spec.scaling, skip) * bs
            a["n"] += bs

    layer_metrics = {}
    dq_sum, dk_sum = 0.0, 0.0
    for l, student in students.items():
        a = acc[l]
        n = max(1, a["n"])
        wq0, wk0 = init_weights[l]
        dq = ((student.q_proj.detach().float() - wq0).norm() / wq0.norm().clamp_min(1e-12)).item()
        dk = ((student.k_proj.detach().float() - wk0).norm() / wk0.norm().clamp_min(1e-12)).item()
        dq_sum += dq
        dk_sum += dk
        layer_metrics[l] = {
            "kl": a["kl"] / n,
            "pass": a["pass"] / n,
            "zmean": a["zmean"] / n,
            "zstd": a["zstd"] / n,
            "key_pr": a["key_pr"] / n,
            "work_pr": a["work_pr"] / n,
            "dWq": dq,
            "dWk": dk,
        }

    for l, st in was_training.items():
        students[l].train(st)

    return {
        "mean_layer_kl": sum(m["kl"] for m in layer_metrics.values()) / len(layer_metrics),
        "dWq": dq_sum / len(layer_metrics),
        "dWk": dk_sum / len(layer_metrics),
        "layers": layer_metrics,
    }


@torch.no_grad()
def evaluate_e2e(
    adapter: ModelAdapter,
    cache: TeacherCache,
    students: dict[int, TGALayer],
    teacher_logps: list[Tensor] | None,
    *,
    n_eval: int = DEFAULT_N_EVAL_E2E,
    batch_size: int = 8,
    device: torch.device,
) -> tuple[dict[str, float], list[Tensor]]:
    """Batched end-to-end next-token KL and Δloss on held-out odd docs."""
    eval_idx = cache.eval_indices[:n_eval]
    skip = cache.skip
    t0 = time.time()

    if teacher_logps is None:
        teacher_logps = []
        for start in range(0, len(eval_idx), batch_size):
            ids = cache.docs[eval_idx[start : start + batch_size]].to(device=device, dtype=torch.long)
            logits = adapter.lm(input_ids=ids, use_cache=False).logits[:, skip:-1].float()
            teacher_logps.append(logits.log_softmax(dim=-1).cpu())

    for s in students.values():
        s.eval()

    kl_sum, dl_sum, count = 0.0, 0.0, 0
    with adapter.patch_students(students):
        for bi, start in enumerate(range(0, len(eval_idx), batch_size)):
            ids = cache.docs[eval_idx[start : start + batch_size]].to(device=device, dtype=torch.long)
            bs = ids.shape[0]
            lp_t = teacher_logps[bi].to(device)
            lp_s = adapter.lm(input_ids=ids, use_cache=False).logits[:, skip:-1].float().log_softmax(dim=-1)
            tgt = ids[:, skip + 1 :, None]
            kl_sum += kl_rows(lp_t, lp_s).mean().item() * bs
            dl_sum += (lp_t.gather(-1, tgt) - lp_s.gather(-1, tgt)).mean().item() * bs
            count += bs

    return {"kl": kl_sum / max(1, count), "dloss": dl_sum / max(1, count), "secs": time.time() - t0}, teacher_logps


def _layer_step(student: TGALayer, x: Tensor, lp_t: Tensor, mask: Tensor, skip: int) -> Tensor:
    lp_s = student.attn_logp(x, mask, return_all=False)
    return kl_rows(lp_t, lp_s)[..., skip:].mean()


_compiled_layer_step = torch.compile(_layer_step, fullgraph=True, mode="max-autotune-no-cudagraphs")


def distill(
    cache: TeacherCache,
    *,
    run_name: str | None = None,
    basis: str = "ica",
    threshold: float = DEFAULT_THRESHOLD,
    q_gate: bool = True,
    steps: int = DEFAULT_STEPS,
    ref_steps: int | None = None,
    batch_size: int = DEFAULT_BATCH_SIZE,
    lr: float = DEFAULT_LR,
    eval_every: int = 500,
    eval_e2e: bool = True,
    e2e_batch_size: int = 8,
    n_eval_e2e: int = DEFAULT_N_EVAL_E2E,
    n_eval_layer: int = DEFAULT_N_EVAL_LAYER,
    dtype_name: str = "auto",
    device_name: str | None = None,
    seed: int = 0,
    log=print,
) -> Path:
    """Stages 2 + 3: absorb ICA into NoPE pre-norm SiLU TGA/DGA layers and locally distill."""
    device = torch.device(device_name) if device_name else default_device()
    compute_dtype = parse_dtype(dtype_name, device)
    effective_ref = steps if ref_steps is None else ref_steps
    warmup_steps, flat_step, decay_start, decay_steps = resolve_schedule(steps, ref_steps=effective_ref)
    gate_tag = "" if q_gate else "dga_"
    name = run_name or f"{gate_tag}{basis}_b{threshold:+.1f}_s{steps}"
    out_dir = run_dir(cache.model_id, name)
    out_dir.mkdir(parents=True, exist_ok=True)
    SUMMARY.mkdir(parents=True, exist_ok=True)

    t0 = time.time()
    arch_tag = "TGA (Q+K SiLU, S, unpinned Q, q_gain>0)" if q_gate else "DGA (K SiLU, s)"
    log(
        f"=== Stage 2+3 Distill [{arch_tag}]: {cache.model_id} | run={name} | basis={basis} b={threshold:+.1f} "
        f"lr={lr:g} steps={steps} (ref={effective_ref} wu={warmup_steps} flat={flat_step} cd={decay_steps}) "
        f"B={batch_size} dtype={compute_dtype} dev={device} ==="
    )

    bases = _load_bases_for_init(cache, basis, device)
    teachers: dict[int, TeacherAttention] = {}
    students: dict[int, TGALayer] = {}
    masks: dict[int, Tensor] = {}
    ropes: dict[int, tuple[Tensor | None, Tensor | None]] = {}
    init_weights: dict[int, tuple[Tensor, Tensor]] = {}

    calib_batch = cache.calib_fit_indices[:16]
    for l in cache.att_layers:
        sp = cache.specs[l]
        masks[l] = causal_mask(cache.seq_len, device, sliding_window=sp.sliding_window)
        ropes[l] = cache.rope_on(l, device)
        ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=compute_dtype).to(device)
        st = TGALayer.from_teacher_and_basis(
            sp, cache.teacher_weights[l], bases[l], threshold=threshold, q_gate=q_gate
        ).to(device)
        x_cal = cache.load_x(l, calib_batch, device=device)
        cal_info = st.calibrate_init(ta, x_cal, ropes[l][0], ropes[l][1], masks[l], cache.skip)
        teachers[l] = ta
        students[l] = st
        init_weights[l] = (st.q_proj.detach().float().clone(), st.k_proj.detach().float().clone())
        log(f"  init L{l}: q_gain mean={cal_info['mean_q_gain']:.2f} "
            f"[{cal_info['min_q_gain']:.2f}, {cal_info['max_q_gain']:.2f}]")

    optimizers = build_optimizers(students, lr=lr)
    for st in students.values():
        st.cast_working_weights(compute_dtype)

    init_local = evaluate_local(
        cache, teachers, students, masks, ropes, init_weights,
        n_eval=n_eval_layer, batch_size=max(batch_size, 8), device=device,
    )
    log(f"  init local: mean_layer_kl={init_local['mean_layer_kl']:.4f}")

    adapter = None
    teacher_logps = None
    init_e2e = None
    if eval_e2e:
        from transformers import AutoModelForCausalLM
        log(f"  loading {cache.model_id} in {compute_dtype} for batched e2e eval ({n_eval_e2e} docs) ...")
        lm = AutoModelForCausalLM.from_pretrained(cache.model_id, dtype=compute_dtype).to(device).eval().requires_grad_(False)
        adapter = ModelAdapter(cache.model_id, lm, layers=cache.att_layers)
        init_e2e, teacher_logps = evaluate_e2e(
            adapter, cache, students, None, n_eval=n_eval_e2e, batch_size=e2e_batch_size, device=device
        )
        log(f"  init e2e: KL={init_e2e['kl']:.4f} Δloss={init_e2e['dloss']:+.4f} ({init_e2e['secs']:.1f}s)")

    skip = cache.skip
    train_idx = cache.train_indices
    n_train = len(train_idx)
    if n_train == 0:
        raise ValueError("Teacher cache has n_train=0; rebuild cache with training docs")

    gen = torch.Generator().manual_seed(seed)
    perm = torch.randperm(n_train, generator=gen).tolist()

    def _next_batch(step_i: int) -> list[int]:
        nonlocal perm
        start = (step_i * batch_size) % n_train
        if start + batch_size <= n_train:
            return [train_idx[i] for i in perm[start : start + batch_size]]
        rem = [train_idx[i] for i in perm[start:]]
        perm = torch.randperm(n_train, generator=gen).tolist()
        rem.extend(train_idx[i] for i in perm[: batch_size - len(rem)])
        return rem

    step_fn = _compiled_layer_step if device.type == "cuda" else _layer_step
    for st in students.values():
        st.train()

    t_train = time.time()
    hist_local: list[float] = []
    eval_curve: list[dict] = []
    running_loss = 0.0
    log_every = max(1, min(20, steps // 10)) if steps >= 10 else 1

    with ThreadPoolExecutor(max_workers=1) as prefetcher:
        def _fetch(batch_ids: list[int]) -> dict[int, Tensor]:
            return {l: cache.load_x(l, batch_ids, device=device) for l in cache.att_layers}

        fut = prefetcher.submit(_fetch, _next_batch(0))
        for step in range(steps):
            x_batch = fut.result()
            if step + 1 < steps:
                fut = prefetcher.submit(_fetch, _next_batch(step + 1))

            mult = lr_multiplier(step, steps, ref_steps=effective_ref)
            set_lr_multiplier(optimizers, mult)

            for opt in optimizers:
                opt.zero_grad(set_to_none=True)

            total_loss_val = 0.0
            for l in cache.att_layers:
                x = x_batch[l]
                cos, sin = ropes[l]
                with torch.no_grad():
                    lp_t, _, _ = teachers[l].attn_logp(x, cos, sin, masks[l])
                loss_l = step_fn(students[l], x, lp_t, masks[l], skip)
                loss_l.backward()
                total_loss_val += loss_l.item()

            for opt in optimizers:
                opt.step()
            if q_gate:
                for st in students.values():
                    st.clamp_positive_q_gain()

            running_loss += total_loss_val
            if (step + 1) % log_every == 0 or step == steps - 1:
                count = log_every if (step + 1) % log_every == 0 else (step + 1) % log_every
                avg = running_loss / count
                hist_local.append(avg)
                running_loss = 0.0
                dt = time.time() - t_train
                log(f"  step {step + 1:4d}/{steps} | sum_kl={avg:.4f} (mean={avg / len(students):.4f}) | "
                    f"lr_mult={mult:.3f} | {1000.0 * dt / (step + 1):.1f} ms/step ({dt:.1f}s)")

            if eval_every > 0 and (step + 1) % eval_every == 0 and (step + 1) < steps:
                ev = evaluate_local(
                    cache, teachers, students, masks, ropes, init_weights,
                    n_eval=n_eval_layer, batch_size=max(batch_size, 8), device=device,
                )
                eval_curve.append({"step": step + 1, "mean_layer_kl": ev["mean_layer_kl"]})
                log(f"    [eval @ {step + 1}] mean_layer_kl={ev['mean_layer_kl']:.4f} "
                    f"pass={[round(ev['layers'][l]['pass'], 3) for l in cache.att_layers]}")

    train_secs = time.time() - t_train
    log(f"  finished {steps} local steps in {train_secs:.1f}s ({1000.0 * train_secs / max(1, steps):.1f} ms/step)")

    final_local = evaluate_local(
        cache, teachers, students, masks, ropes, init_weights,
        n_eval=n_eval_layer, batch_size=max(batch_size, 8), device=device,
    )
    frozen_students = {l: st.freeze() for l, st in students.items()}
    for st in frozen_students.values():
        st.cast_working_weights(compute_dtype)
    frozen_local = evaluate_local(
        cache, teachers, frozen_students, masks, ropes, init_weights,
        n_eval=n_eval_layer, batch_size=max(batch_size, 8), device=device,
    )

    final_e2e = None
    frozen_e2e = None
    if eval_e2e and adapter is not None:
        final_e2e, _ = evaluate_e2e(
            adapter, cache, students, teacher_logps, n_eval=n_eval_e2e, batch_size=e2e_batch_size, device=device
        )
        frozen_e2e, _ = evaluate_e2e(
            adapter, cache, frozen_students, teacher_logps, n_eval=n_eval_e2e, batch_size=e2e_batch_size, device=device
        )
        log(f"  final e2e (pinned): KL={final_e2e['kl']:.4f} Δloss={final_e2e['dloss']:+.4f}")
        log(f"  final e2e (frozen): KL={frozen_e2e['kl']:.4f} Δloss={frozen_e2e['dloss']:+.4f}")

    config = {
        "model_id": cache.model_id,
        "run_name": name,
        "seq_len": cache.seq_len,
        "skip": cache.skip,
        "att_layers": cache.att_layers,
        "basis": basis,
        "threshold": threshold,
        "q_gate": q_gate,
        "steps": steps,
        "ref_steps": effective_ref,
        "warmup_steps": warmup_steps,
        "flat_step": flat_step,
        "decay_start": decay_start,
        "decay_steps": decay_steps,
        "batch_size": batch_size,
        "lr": lr,
        "dtype": str(compute_dtype),
        "device": str(device),
        "seed": seed,
    }
    metrics = {
        "config": config,
        "train_secs": train_secs,
        "ms_per_step": 1000.0 * train_secs / max(1, steps),
        "total_secs": time.time() - t0,
        "init_local": init_local,
        "final_local": final_local,
        "frozen_local": frozen_local,
        "init_e2e": init_e2e,
        "final_e2e": final_e2e,
        "frozen_e2e": frozen_e2e,
        "hist_local": hist_local,
        "eval_curve": eval_curve,
    }

    ckpt = {
        "config": config,
        "specs": {l: cache.meta["specs"][str(l)] for l in cache.att_layers},
        "layers": {l: students[l].export_state() for l in cache.att_layers},
        "init_q_proj": {l: init_weights[l][0].cpu() for l in cache.att_layers},
        "init_k_proj": {l: init_weights[l][1].cpu() for l in cache.att_layers},
        "metrics": metrics,
    }
    ckpt_path = out_dir / "checkpoint.pt"
    torch.save(ckpt, ckpt_path)
    (out_dir / "metrics.json").write_text(json.dumps(metrics, indent=2, default=str) + "\n")

    md = _format_distill_report(metrics, cache.att_layers)
    (out_dir / "report.md").write_text(md)
    summary_md = SUMMARY / f"distill_{model_stem(cache.model_id)}_{name.replace(' ', '_')}.md"
    summary_md.write_text(md)
    log(f"saved checkpoint to {ckpt_path} and summary to {summary_md}")
    return ckpt_path


def _format_distill_report(m: dict, att_layers: list[int]) -> str:
    cfg = m["config"]
    q_gate = cfg.get("q_gate", False)
    arch_desc = (
        "NoPE + pre-norm Q+K SiLU (triply gated, condition `S`, unpinned Q, `q_gain > 0`)"
        if q_gate
        else "NoPE + pre-norm key SiLU (doubly gated, condition `s`)"
    )
    title_prefix = "TGA" if q_gate else "DGA"
    lines = [
        f"# {title_prefix} Retrofit: {cfg['model_id']} — `{cfg['run_name']}`",
        "",
        (f"Architecture: {arch_desc}, ICA absorbed into `W_q`/`W_k`. "
        f"Basis `{cfg['basis']}`, `b = {cfg['threshold']:+.1f}`, `NorMuonH` + `NAdam` (`lr={cfg['lr']:g}`, "
        f"WSD+rsqrt `ref={cfg['ref_steps']}`, `flat={cfg['flat_step']}`), "
        f"`{cfg['steps']}` local steps × batch `{cfg['batch_size']}` ({m['train_secs']:.1f}s, {m['ms_per_step']:.1f} ms/step)."),
        "",
        "## Summary",
        "",
        "| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for label, loc_k, e2e_k in (
        ("untrained (init)", "init_local", "init_e2e"),
        ("distilled (pinned)", "final_local", "final_e2e"),
        ("distilled (frozen)", "frozen_local", "frozen_e2e"),
    ):
        loc = m[loc_k]
        e2e = m[e2e_k]
        ekl = f"{e2e['kl']:.4f}" if e2e else "—"
        edl = f"{e2e['dloss']:+.4f}" if e2e else "—"
        dw = m["final_local"] if loc_k == "frozen_local" else loc
        lines.append(
            f"| {label} | {ekl} | {edl} | {loc['mean_layer_kl']:.4f} | {dw['dWq']:.3f} | {dw['dWk']:.3f} |"
        )

    lines += [
        "",
        "## Per-layer metrics (frozen exported model)",
        "",
        "| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for l in att_layers:
        a0 = m["init_local"]["layers"][l]
        a1 = m["frozen_local"]["layers"][l]
        ad = m["final_local"]["layers"][l]
        lines.append(
            f"| L{l} | {a0['kl']:.4f} -> {a1['kl']:.4f} | {a1['pass']:.3f} | "
            f"{a1['zmean']:+.2f} / {a1['zstd']:.2f} | {a1['key_pr']:.1f} | {a1['work_pr']:.1f} | "
            f"{ad['dWq']:.3f} | {ad['dWk']:.3f} |"
        )
    lines.append("")
    return "\n".join(lines)
