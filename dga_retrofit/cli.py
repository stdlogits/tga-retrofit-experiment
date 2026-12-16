"""Unified CLI for the four-stage DGA retrofit pipeline.

    dga-retrofit cache     ...   # Stage 0: build reusable BF16 teacher layer-input cache
    dga-retrofit ica       ...   # Stage 1: fit full-head live-subspace ICA rotation per KV head
    dga-retrofit distill   ...   # Stage 2+3: absorb ICA, remove RoPE + add key SiLU, locally distill
    dga-retrofit interpret ...   # Stage 4: collect unit activations/events & S/R-lens reads
    dga-retrofit pipeline  ...   # Run all four stages end-to-end
    dga-retrofit align     ...   # Compare learned units across two checkpoints
"""

from __future__ import annotations

import argparse
from pathlib import Path

from .cache import (
    DEFAULT_N_CALIB,
    DEFAULT_N_EVAL_E2E,
    DEFAULT_N_EVAL_LAYER,
    DEFAULT_N_TRAIN,
    DEFAULT_SEQ_LEN,
    DEFAULT_SKIP,
    TeacherCache,
    build_cache,
)
from .distill import distill
from .ica import fit_model_ica
from .interpret import align_checkpoints, interpret_checkpoint
from .paths import cache_dir, run_dir

DEFAULT_MODEL = "Qwen/Qwen3.5-2B"


def _parse_layers(spec: str | None) -> list[int] | None:
    if not spec:
        return None
    out = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            lo, hi = map(int, part.split("-", 1))
            out.extend(range(lo, hi + 1))
        elif part:
            out.append(int(part))
    return sorted(set(out))


def _add_common(p: argparse.ArgumentParser) -> None:
    p.add_argument("--model", default=DEFAULT_MODEL, help=f"Hugging Face model ID (default: {DEFAULT_MODEL})")
    p.add_argument("--seq-len", type=int, default=DEFAULT_SEQ_LEN)
    p.add_argument("--device", default=None, help="Torch device (default: cuda -> mps -> cpu)")
    p.add_argument("--dtype", default="auto", help="Compute dtype: auto (bf16 on GPU/MPS), bf16, fp16, fp32")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dga-retrofit",
        description="Retrofit Doubly Gated Attention (NoPE + pre-norm key SiLU) into pretrained transformers.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    # --- cache
    p_cache = sub.add_parser("cache", help="Build reusable BF16 teacher layer-input cache.")
    _add_common(p_cache)
    p_cache.add_argument("--n-calib", type=int, default=DEFAULT_N_CALIB)
    p_cache.add_argument("--n-train", type=int, default=DEFAULT_N_TRAIN)
    p_cache.add_argument("--skip", type=int, default=DEFAULT_SKIP)
    p_cache.add_argument("--batch-size", type=int, default=8)
    p_cache.add_argument("--layers", default=None, help="Optional subset of attention layers (e.g. 3,7,11)")
    p_cache.add_argument("--corpus", default="act-dclm.jsonl")
    p_cache.add_argument("--overwrite", action="store_true")

    # --- ica
    p_ica = sub.add_parser("ica", help="Stage 1: fit full-head live-subspace ICA basis per KV head.")
    _add_common(p_ica)
    p_ica.add_argument("--key-space", choices=("post_norm", "pre_norm"), default="post_norm")
    p_ica.add_argument("--rank-tol", type=float, default=1e-4)
    p_ica.add_argument("--max-iter", type=int, default=400)
    p_ica.add_argument("--tol", type=float, default=1e-4)
    p_ica.add_argument("--workers", type=int, default=6)
    p_ica.add_argument("--overwrite", action="store_true")

    # --- distill
    p_dist = sub.add_parser("distill", help="Stages 2+3: NoPE + pre-norm key SiLU + local distillation.")
    _add_common(p_dist)
    p_dist.add_argument("--name", default=None, help="Run name (default: derived from basis/threshold/opt/steps)")
    p_dist.add_argument("--basis", choices=("ica", "ica-neg", "native", "rotated", "whitened-random"), default="ica")
    p_dist.add_argument("--key-space", choices=("post_norm", "pre_norm"), default="post_norm")
    p_dist.add_argument("--threshold", "-b", type=float, default=1.0, help="Pre-SiLU threshold b in sigma units")
    p_dist.add_argument("--no-pin", action="store_true", help="Disable pre-SiLU pinning (allows offset escape)")
    p_dist.add_argument("--pin-momentum", type=float, default=0.05, help="EMA momentum for pre-SiLU pin stats")
    p_dist.add_argument("--steps", type=int, default=1000)
    p_dist.add_argument("--ref-steps", type=int, default=None, help="Fixed reference length for 2%% warmup & 75%% 1/sqrt(t) decay (default: --steps)")
    p_dist.add_argument("--batch-size", type=int, default=4)
    p_dist.add_argument("--optimizer", choices=("normuonh", "normuonh-free", "adamw"), default="normuonh")
    p_dist.add_argument("--lr", type=float, default=3e-2)
    p_dist.add_argument("--gain-lr-mult", type=float, default=1.0)
    p_dist.add_argument("--weight-decay", type=float, default=0.0, help="Decoupled weight decay on 2D matrices (adamw)")
    p_dist.add_argument("--gain-weight-decay", type=float, default=0.0, help="Decoupled weight decay on q_gain/q_bias")
    p_dist.add_argument("--z-loss", type=float, default=0.0, help="Attention logit logsumexp^2 penalty weight")
    p_dist.add_argument("--schedule", choices=("wsd", "cosine"), default="wsd")
    p_dist.add_argument("--lr-shape", choices=("rsqrt", "flat"), default="rsqrt", help="WSD rate shape past 75%% of --ref-steps (default: rsqrt)")
    p_dist.add_argument("--rsqrt-flat-frac", type=float, default=0.75, help="Fraction of --ref-steps held flat before 1/sqrt(t) decay (default: 0.75)")
    p_dist.add_argument("--warmup", type=int, default=None, help="Explicit warmup steps (overrides --warmup-frac/--warmup-cap)")
    p_dist.add_argument("--warmup-frac", type=float, default=0.02, help="Warmup fraction of --ref-steps (default: 0.02)")
    p_dist.add_argument("--warmup-cap", type=int, default=None, help="Optional maximum warmup steps (default: uncapped)")
    p_dist.add_argument("--decay-frac", type=float, default=0.25, help="Cooldown fraction (1-sqrt decay, default: 0.25)")
    p_dist.add_argument("--min-lr-ratio", type=float, default=0.0, help="Terminal LR multiplier at end of cooldown (default: 0.0)")
    p_dist.add_argument("--grad-clip", type=float, default=1.0)
    p_dist.add_argument("--eval-every", type=int, default=200)
    p_dist.add_argument("--no-e2e", action="store_true", help="Skip full-LM end-to-end KL evaluation")
    p_dist.add_argument("--e2e-batch-size", type=int, default=4)
    p_dist.add_argument("--n-eval-e2e", type=int, default=DEFAULT_N_EVAL_E2E)
    p_dist.add_argument("--n-eval-layer", type=int, default=DEFAULT_N_EVAL_LAYER)
    p_dist.add_argument("--seed", type=int, default=0)

    # --- interpret
    p_int = sub.add_parser("interpret", help="Stage 4: collect unit activations/events & S/R-lens reads.")
    _add_common(p_int)
    p_int.add_argument("--ckpt", default=None, help="Path to checkpoint.pt (overrides --name)")
    p_int.add_argument("--name", default=None, help="Run name under runs/<model>/<name>/checkpoint.pt")
    p_int.add_argument("--n-docs", type=int, default=64)
    p_int.add_argument("--batch-size", type=int, default=8)
    p_int.add_argument("--top-units", type=int, default=4, help="Featured units per KV head in cards.md")
    p_int.add_argument("--top-k", type=int, default=8, help="Top tokens per lens read")
    p_int.add_argument("--skip-lenses", action="store_true")

    # --- pipeline (all 4 stages)
    p_pipe = sub.add_parser("pipeline", help="Run all 4 stages end-to-end: cache -> ica -> distill -> interpret.")
    _add_common(p_pipe)
    p_pipe.add_argument("--name", default=None)
    p_pipe.add_argument("--n-calib", type=int, default=DEFAULT_N_CALIB)
    p_pipe.add_argument("--n-train", type=int, default=DEFAULT_N_TRAIN)
    p_pipe.add_argument("--cache-batch-size", type=int, default=8)
    p_pipe.add_argument("--layers", default=None)
    p_pipe.add_argument("--basis", choices=("ica", "ica-neg", "native", "rotated", "whitened-random"), default="ica")
    p_pipe.add_argument("--key-space", choices=("post_norm", "pre_norm"), default="post_norm")
    p_pipe.add_argument("--threshold", "-b", type=float, default=1.0)
    p_pipe.add_argument("--steps", type=int, default=1000)
    p_pipe.add_argument("--batch-size", type=int, default=4)
    p_pipe.add_argument("--optimizer", choices=("normuonh", "normuonh-free", "adamw"), default="normuonh")
    p_pipe.add_argument("--lr", type=float, default=3e-2)
    p_pipe.add_argument("--schedule", choices=("wsd", "cosine"), default="wsd")
    p_pipe.add_argument("--no-e2e", action="store_true")
    p_pipe.add_argument("--n-interpret-docs", type=int, default=64)
    p_pipe.add_argument("--skip-lenses", action="store_true")
    p_pipe.add_argument("--overwrite", action="store_true")

    # --- align
    p_aln = sub.add_parser("align", help="Compare learned units between two checkpoints.")
    _add_common(p_aln)
    p_aln.add_argument("ckpt_a", type=Path)
    p_aln.add_argument("ckpt_b", type=Path)
    p_aln.add_argument("--n-docs", type=int, default=16)

    return parser


def main(argv: list[str] | None = None) -> None:
    args = build_parser().parse_args(argv)
    cdir = cache_dir(args.model, args.seq_len)

    if args.cmd == "cache":
        build_cache(
            args.model,
            n_calib=args.n_calib,
            n_train=args.n_train,
            seq_len=args.seq_len,
            skip=args.skip,
            batch_size=args.batch_size,
            dtype_name=args.dtype,
            device_name=args.device,
            layers=_parse_layers(args.layers),
            corpus_name=args.corpus,
            overwrite=args.overwrite,
        )
        return

    if args.cmd == "ica":
        cache = TeacherCache(cdir)
        fit_model_ica(
            cache,
            key_space=args.key_space,
            rank_tol=args.rank_tol,
            max_iter=args.max_iter,
            tol=args.tol,
            workers=args.workers,
            device_name=args.device,
            overwrite=args.overwrite,
        )
        return

    if args.cmd == "distill":
        cache = TeacherCache(cdir)
        distill(
            cache,
            run_name=args.name,
            basis=args.basis,
            key_space=args.key_space,
            threshold=args.threshold,
            pin=not args.no_pin,
            pin_momentum=args.pin_momentum,
            steps=args.steps,
            ref_steps=args.ref_steps,
            batch_size=args.batch_size,
            optimizer=args.optimizer,
            lr=args.lr,
            gain_lr_mult=args.gain_lr_mult,
            weight_decay=args.weight_decay,
            gain_weight_decay=args.gain_weight_decay,
            z_loss=args.z_loss,
            schedule=args.schedule,
            lr_shape=args.lr_shape,
            rsqrt_flat_frac=args.rsqrt_flat_frac,
            warmup=args.warmup,
            warmup_frac=args.warmup_frac,
            warmup_cap=args.warmup_cap,
            decay_frac=args.decay_frac,
            min_lr_ratio=args.min_lr_ratio,
            grad_clip=args.grad_clip,
            eval_every=args.eval_every,
            eval_e2e=not args.no_e2e,
            e2e_batch_size=args.e2e_batch_size,
            n_eval_e2e=args.n_eval_e2e,
            n_eval_layer=args.n_eval_layer,
            dtype_name=args.dtype,
            device_name=args.device,
            seed=args.seed,
        )
        return

    if args.cmd == "interpret":
        cache = TeacherCache(cdir)
        ckpt_path = Path(args.ckpt) if args.ckpt else (run_dir(args.model, args.name) / "checkpoint.pt")
        interpret_checkpoint(
            ckpt_path,
            cache,
            n_docs=args.n_docs,
            batch_size=args.batch_size,
            top_units_per_kv=args.top_units,
            top_k_tokens=args.top_k,
            skip_lenses=args.skip_lenses,
            dtype_name=args.dtype,
            device_name=args.device,
        )
        return

    if args.cmd == "pipeline":
        build_cache(
            args.model,
            n_calib=args.n_calib,
            n_train=args.n_train,
            seq_len=args.seq_len,
            batch_size=args.cache_batch_size,
            dtype_name=args.dtype,
            device_name=args.device,
            layers=_parse_layers(args.layers),
            overwrite=args.overwrite,
        )
        cache = TeacherCache(cdir)
        if args.basis in ("ica", "ica-neg"):
            fit_model_ica(
                cache,
                key_space=args.key_space,
                device_name=args.device,
                overwrite=args.overwrite,
            )
        ckpt_path = distill(
            cache,
            run_name=args.name,
            basis=args.basis,
            key_space=args.key_space,
            threshold=args.threshold,
            pin=True,
            steps=args.steps,
            batch_size=args.batch_size,
            optimizer=args.optimizer,
            lr=args.lr,
            schedule=args.schedule,
            eval_e2e=not args.no_e2e,
            dtype_name=args.dtype,
            device_name=args.device,
        )
        interpret_checkpoint(
            ckpt_path,
            cache,
            n_docs=args.n_interpret_docs,
            skip_lenses=args.skip_lenses,
            dtype_name=args.dtype,
            device_name=args.device,
        )
        return

    if args.cmd == "align":
        cache = TeacherCache(cdir)
        align_checkpoints(args.ckpt_a, args.ckpt_b, cache, n_docs=args.n_docs, device_name=args.device)


if __name__ == "__main__":
    main()
