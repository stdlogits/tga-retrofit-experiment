"""Matched bKDA vs bGDN retrofit suite on Olmicro-810M-base (identical seed=0 DCLM token stream)."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM

from tga_retrofit.adapter import configure_cuda, default_device, default_dtype

from .bkda import ensure_olmicro_compat
from .screen import verify_step0_equivalence
from .train import ALL_MODES, compute_wrapped_base_reference, train_bkda_arm


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="allenai/olmicro-810m-base")
    ap.add_argument("--data", default="data/bgdn/olmicro-810m-base_T512_docs.pt")
    ap.add_argument("--out-root", default="runs/olmicro-810m-base/bkda")
    ap.add_argument("--steps", type=int, default=500)
    ap.add_argument("--ref-steps", type=int, default=None)
    ap.add_argument("--batch-size", type=int, default=32)
    ap.add_argument("--micro-batch", type=int, default=8)
    ap.add_argument("--eval-batch-size", type=int, default=8)
    ap.add_argument("--eval-every", type=int, default=100)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--b-lr", type=float, default=1e-3)
    ap.add_argument("--f-lr", type=float, default=5e-3)
    ap.add_argument("--bias-lr", type=float, default=3e-3)
    ap.add_argument("--scalar-a-lr", type=float, default=1e-3)
    ap.add_argument("--f-optim", choices=["normuon", "nadam"], default="normuon")
    ap.add_argument("--grad-ckpt", action="store_true")
    ap.add_argument(
        "--arms",
        nargs="+",
        choices=ALL_MODES,
        default=["bgdn_b_only", "bgdn_b_a", "kda_alpha_only", "bkda_b_alpha"],
    )
    ap.add_argument("--device", default=None)
    args = ap.parse_args()

    ensure_olmicro_compat()
    device = torch.device(args.device) if args.device else default_device()
    configure_cuda(device)
    dtype = default_dtype(device)

    data = torch.load(args.data, weights_only=True)
    val_dclm, train_dclm, val_code = data["val_dclm"], data["train_dclm"], data["val_code"]

    model = AutoModelForCausalLM.from_pretrained(
        args.model, dtype=dtype, trust_remote_code=True
    ).to(device)
    step0 = verify_step0_equivalence(model, val_dclm, device=device)
    print(
        f"[step0] bKDA(B=I) vs orig: max|dl|={step0['max_abs_dlogits_vs_orig']:.5f} KL={step0['kl_4docs_vs_orig']:.6f} | "
        f"vs wrapped GDN: max|dl|={step0['max_abs_dlogits_vs_wrapped_gdn']:.5f} KL={step0['kl_4docs_vs_wrapped_gdn']:.6f}",
        flush=True,
    )

    base_dclm, base_code, base_hidden = compute_wrapped_base_reference(
        model, val_dclm, val_code, eval_batch_size=args.eval_batch_size, device=device
    )
    print(f"[base] val_dclm={base_dclm['ce']:.5f} (skip={base_dclm['ce_skip']:.5f}) | val_code={base_code['ce']:.5f}", flush=True)

    tag = f"s{args.steps}"
    arm_specs = {
        "bgdn_b_only": (f"bgdn_b_only_{tag}", "bgdn_b_only", args.b_lr, args.f_lr, args.bias_lr),
        "bgdn_b_a": (f"bgdn_b_a_{tag}", "bgdn_b_a", args.b_lr, args.scalar_a_lr, args.scalar_a_lr),
        "kda_alpha_only": (f"kda_alpha_only_{tag}", "kda_alpha_only", args.b_lr, args.f_lr, args.bias_lr),
        "bkda_b_alpha": (f"bkda_b_alpha_{tag}", "bkda_b_alpha", args.b_lr, args.f_lr, args.bias_lr),
        "bkda_b_static": (f"bkda_b_static_{tag}", "bkda_b_static", args.b_lr, args.f_lr, args.bias_lr),
    }

    out_root = Path(args.out_root)
    out_root.mkdir(parents=True, exist_ok=True)
    suite = {
        "model": args.model,
        "step0_verify": step0,
        "base_dclm": base_dclm,
        "base_code": base_code,
        "steps": args.steps,
        "ref_steps": args.ref_steps or args.steps,
        "batch_size": args.batch_size,
        "micro_batch": args.micro_batch,
        "grad_ckpt": args.grad_ckpt,
        "seed": args.seed,
        "arms": [],
    }

    for key in args.arms:
        name, mode, b_lr, f_lr, bias_lr = arm_specs[key]
        res = train_bkda_arm(
            model,
            val_dclm,
            train_dclm,
            val_code,
            base_dclm,
            base_code,
            base_hidden,
            name=name,
            mode=mode,
            b_lr=b_lr,
            f_lr=f_lr,
            bias_lr=bias_lr,
            f_optim=args.f_optim,
            steps=args.steps,
            ref_steps=args.ref_steps,
            batch_size=args.batch_size,
            micro_batch=args.micro_batch,
            eval_batch_size=args.eval_batch_size,
            eval_every=args.eval_every,
            seed=args.seed,
            grad_ckpt=args.grad_ckpt,
            device=device,
            dtype=dtype,
            model_id=args.model,
            out_dir=out_root / name,
            save_ckpt=True,
        )
        suite["arms"].append(res)
        (out_root / f"suite_{tag}.json").write_text(json.dumps(suite, indent=2))

    print(f"\n=== bKDA SUITE SUMMARY ({args.steps} steps x B={args.batch_size}) ===", flush=True)
    for r in suite["arms"]:
        f = r["final"]
        print(
            f"{r['name']:22s} | params={r['n_trainable']:10,d} | "
            f"dclm={f['val_dclm_ce']:.5f} ({f['d_val_dclm']:+.5f}) | "
            f"code={f['val_code_ce']:.5f} ({f['d_val_code']:+.5f}) | kl={f['kl_vs_base']:.5f} | "
            f"cosBI={f['cos_B_I']:.4f} fDiff={f['f_rel_diff']:.4f} fSprd={f['f_ch_spread']:.4f} "
            f"dtStd={f['dt_ch_std']:.4f}",
            flush=True,
        )


if __name__ == "__main__":
    main()
