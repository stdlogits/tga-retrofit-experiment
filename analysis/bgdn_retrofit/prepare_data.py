"""Tokenize held-out DCLM, training DCLM, and OOD Code documents for Olmicro bGDN uptraining."""

from __future__ import annotations

import argparse
import time
from pathlib import Path

import torch
from neuron_lens.data.corpus import lens_docs
from neuron_lens.paths import CORPUS_DIR
from transformers import AutoTokenizer


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="allenai/olmicro-810m-base")
    ap.add_argument("--seq-len", type=int, default=512)
    ap.add_argument("--n-val-dclm", type=int, default=128)
    ap.add_argument("--n-train-dclm", type=int, default=32768)
    ap.add_argument("--n-val-code", type=int, default=128)
    ap.add_argument("--out", default="data/bgdn/olmicro-810m-base_T512_docs.pt")
    args = ap.parse_args()

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    t0 = time.time()
    tok = AutoTokenizer.from_pretrained(args.model)

    # First 256 docs: odd indices match tga-retrofit-experiment's eval split (0..127 odd -> 64 docs, plus 128..255 odd).
    n_prefix = 2 * args.n_val_dclm
    n_total_dclm = n_prefix + args.n_train_dclm
    print(f"tokenizing up to {n_total_dclm} DCLM docs (T={args.seq_len})...")
    dclm_list = lens_docs(CORPUS_DIR / "act-dclm.jsonl", tok, n_total_dclm, args.seq_len, args.seq_len, full=True)
    dclm = torch.tensor(dclm_list, dtype=torch.int32)
    val_dclm = dclm[1:n_prefix:2].contiguous()
    train_dclm = dclm[n_prefix:].contiguous()
    print(f"DCLM: total={len(dclm)}, val={tuple(val_dclm.shape)}, train={tuple(train_dclm.shape)} ({time.time()-t0:.1f}s)")

    t1 = time.time()
    print(f"tokenizing {args.n_val_code} Code docs (T={args.seq_len})...")
    code_list = lens_docs(CORPUS_DIR / "act-code.jsonl", tok, args.n_val_code, args.seq_len, args.seq_len, full=True)
    val_code = torch.tensor(code_list, dtype=torch.int32).contiguous()
    print(f"Code: val={tuple(val_code.shape)} ({time.time()-t1:.1f}s)")

    payload = {
        "model_id": args.model,
        "seq_len": args.seq_len,
        "val_dclm": val_dclm,
        "train_dclm": train_dclm,
        "val_code": val_code,
    }
    torch.save(payload, out)
    mb = out.stat().st_size / (1024 ** 2)
    print(f"saved {out} ({mb:.1f} MB)")


if __name__ == "__main__":
    main()
