"""Top key firings and top query events of chosen channels, for reading by eye.

usage: contexts.py <model> <basis: ica|tga|rotated|native> <L:kv:c> [<L:kv:c> ...]
Docs: held-out eval docs 16-47 (the census used 0-15). A key firing is the channel's coordinate at a key (one per doc);
a query event is the position where the channel's work is largest, with the key that takes most of it.
"""
from __future__ import annotations

import pathlib
import sys

import torch
from transformers import AutoTokenizer

from tga_retrofit.adapter import TeacherAttention, apply_rope
from tga_retrofit.cache import TeacherCache
from tga_retrofit.ica import random_orthogonal
from tga_retrofit.tga import TGALayer

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from census import ROOT, RUNS  # noqa: E402

dev = torch.device("mps")


def ctx(tok, ids, pos, a="⟪", b="⟫", before=10, after=2):
    s = tok.decode(ids[max(0, pos - before):pos]) + a + tok.decode(ids[pos:pos + 1]) + b + tok.decode(ids[pos + 1:pos + 1 + after])
    return s.replace("\n", "⏎")


@torch.no_grad()
def main(model, basis, specs):
    cdir, ipath, ckpath = RUNS[model]
    cache = TeacherCache(f"{ROOT}/{cdir}")
    tok = AutoTokenizer.from_pretrained(cache.model_id)
    ica = torch.load(f"{ROOT}/{ipath}", weights_only=False)["bases"]
    ck = torch.load(f"{ROOT}/{ckpath}", weights_only=False)
    idx = cache.eval_indices[16:48]
    docs = cache.docs[idx]
    skip, T = cache.skip, cache.seq_len
    mask = torch.ones(T, T, dtype=torch.bool, device=dev).tril()
    for spec in specs:
        l, g, c = map(int, spec.split(":"))
        sp = cache.specs[l]
        G, HD, rd = sp.gqa_groups, sp.head_dim, sp.rotary_dim
        hs = slice(g * G, (g + 1) * G)
        x = cache.load_x(l, idx, device=dev)
        if basis == "tga":
            st = TGALayer.from_checkpoint_state(sp, ck["layers"][l], frozen=True).to(dev).eval()
            q, k = st.qk(x.float())
            q, k = q[:, hs], k[:, g]
            lg = (q @ k[:, None].transpose(-1, -2)) * sp.scaling
            a = k[..., c]
            qc = q[..., c]  # [B,G,T]
            L = sp.scaling * qc[..., None] * (a - a.mean())[:, None, None, :]
        else:
            ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=torch.float32).to(dev)
            qh, kh = ta.qk(x)
            cos, sin = cache.rope_on(l, dev)
            cs = (cos[0, :, :rd][None].float(), sin[0, :, :rd][None].float()) if rd else (None, None)
            qr = apply_rope(qh.transpose(1, 2), *cs)[:, hs]
            kr = apply_rope(kh.transpose(1, 2), *cs)[:, g]
            lg = (qr @ kr[:, None].transpose(-1, -2)) * sp.scaling
            p = ica[(l, g)]
            mu = p["mu"].float().to(dev)
            if basis == "ica":
                w_row, v = p["W"].float()[c].to(dev), p["Winv"].float()[:, c].to(dev)
            elif basis == "rotated":
                R = random_orthogonal(HD, seed=1000 + 10 * l + g).float().to(dev)
                w_row, v = R[c], R[c]
            else:
                w_row = v = torch.eye(HD, device=dev)[c]
            a = (kh[:, :, g] - mu) @ w_row  # [B,T]
            dk = (a - a.mean())[..., None] * v  # [B,T,HD]
            if rd:
                dk = apply_rope(dk[:, None], *cs)[:, 0]
            L = sp.scaling * (qr @ dk[:, None].transpose(-1, -2))
            if basis == "ica" and p["s"][c] < 0:
                a = -a
        A = torch.softmax(lg.masked_fill(~mask, -1e9), -1)
        term = A * (L - (L * mask).sum(-1, keepdim=True) / mask.sum(-1)) * mask  # [B,G,T,T]
        w = term.sum(-1)  # [B,G,T]
        print(f"\n## {model} {basis} L{l} kv{g} c{c}")
        top = a[:, skip:].max(dim=1)
        order = top.values.argsort(descending=True)[:6]
        peak = top.values[order[0]].item()
        print("keys:")
        for d in order.tolist():
            pos = top.indices[d].item() + skip
            print(f"  {top.values[d].item() / peak:4.2f}  {ctx(tok, docs[d].tolist(), pos)}")
        wq = w[..., skip:].amax(dim=1)  # [B,T'] max over heads
        topq = wq.max(dim=1)
        order = topq.values.argsort(descending=True)[:5]
        print("query events (query ⟦⟧ ← key ⟪⟫ taking most of the channel's work):")
        for d in order.tolist():
            t = topq.indices[d].item() + skip
            h = w[d, :, t].argmax().item()
            s = term[d, h, t, : t + 1].argmax().item()
            share = (term[d, h, t, s] / w[d, h, t]).item()
            print(f"  {topq.values[d].item() / topq.values[order[0]].item():4.2f}  {ctx(tok, docs[d].tolist(), t, '⟦', '⟧')}"
                  f"  ←  {t - s} back ({share:.2f}): {ctx(tok, docs[d].tolist(), s, before=6, after=0)}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
