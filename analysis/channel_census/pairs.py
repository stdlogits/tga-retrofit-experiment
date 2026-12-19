"""Do symmetric heads attend to repeats? Per head: the attention mass a query position puts on earlier positions
holding the same token (lowercased, stripped), out of its mass off the sink (position 0) and off itself, against
the same share under uniform attention; correlated over heads with like_matches_like.py's symmetric share. Then the
top attention pairs of the most and least symmetric heads, for reading by eye.
usage: pairs.py <model> [n_docs]"""
import json
import pathlib
import sys

import numpy as np
import torch
from transformers import AutoTokenizer

from tga_retrofit.adapter import TeacherAttention, apply_rope
from tga_retrofit.cache import TeacherCache

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from census import OUT, ROOT, RUNS  # noqa: E402
from contexts import ctx  # noqa: E402

dev = torch.device("mps")


@torch.no_grad()
def main(model, n_docs=16):
    cdir, _, _ = RUNS[model]
    cache = TeacherCache(f"{ROOT}/{cdir}")
    tok = AutoTokenizer.from_pretrained(cache.model_id)
    idx, skip, T = cache.eval_indices[:n_docs], cache.skip, cache.seq_len
    docs = cache.docs[idx]
    norm = {}
    def key(i):
        if i not in norm:
            norm[i] = tok.decode([i]).strip().lower() or f"<{i}>"
        return norm[i]
    ids_n = torch.tensor([[hash(key(int(i))) % (1 << 31) for i in d] for d in docs], device=dev)
    same = (ids_n[:, :, None] == ids_n[:, None, :])  # [B,T,T]
    tri = torch.ones(T, T, dtype=torch.bool, device=dev).tril(-1)
    tri[:, 0] = False
    valid = same & tri  # same token, earlier, not the sink
    lml = {(h["layer"], h["head"]): h for h in json.load(open(f"{OUT}/lml_{model}.json"))["heads"]}
    rows, pairs = [], {}
    for l in cache.att_layers:
        sp = cache.specs[l]
        ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=torch.float32).to(dev)
        qh, kh = ta.qk(cache.load_x(l, idx, device=dev))
        rd = sp.rotary_dim
        cs = (None, None)
        if rd:
            c, s = cache.rope_on(l, dev)
            cs = (c[0, :, :rd][None].float(), s[0, :, :rd][None].float())
        qr, kr = apply_rope(qh.transpose(1, 2), *cs), apply_rope(kh.transpose(1, 2), *cs)
        mask = torch.ones(T, T, dtype=torch.bool, device=dev).tril()
        for h in range(sp.q_heads):
            lg = (qr[:, h] @ kr[:, h // sp.gqa_groups].transpose(-1, -2)) * sp.scaling
            A = torch.softmax(lg.masked_fill(~mask, -1e9), -1)[:, skip:]  # [B,T',T]
            off = A * tri[skip:]
            m_off = off.sum(-1)
            m_same = (A * valid[:, skip:]).sum(-1)
            share = (m_same.sum() / m_off.sum()).item()
            base = (valid[:, skip:].sum(-1) / tri[skip:].sum(-1)).float().mean().item()
            self_sh = A[:, :, skip:].diagonal(dim1=1, dim2=2).mean().item()
            sink = A[..., 0].mean().item()
            rows.append(dict(layer=l, head=h, same=share, base=base, self=self_sh, sink=sink, sym=lml[(l, h)]["sym"]))
            pairs[(l, h)] = off  # keep for the top pairs
        print(f"{model} L{l} done", flush=True)
    sym = np.array([r["sym"] for r in rows]); same = np.array([r["same"] for r in rows])
    print(f"\n{model}: off-sink, off-self attention mass on earlier repeats of the query's token: median {np.median(same):.2f} "
          f"(uniform {np.median([r['base'] for r in rows]):.3f}); corr with symmetric share over heads "
          f"{np.corrcoef(sym, same)[0, 1]:+.2f} (Spearman {np.corrcoef(sym.argsort().argsort(), same.argsort().argsort())[0, 1]:+.2f})")
    for r in sorted(rows, key=lambda r: -r["sym"]):
        print(f"  L{r['layer']:<2d} h{r['head']:<2d} sym {r['sym']:.2f}  repeats {r['same']:.2f}  self {r['self']:.2f}  sink {r['sink']:.2f}")
    json.dump(rows, open(f"{OUT}/pairs_{model}.json", "w"))
    byl = sorted(rows, key=lambda r: r["sym"])
    for r in [byl[-1], byl[-2], byl[0], byl[1]]:
        off = pairs[(r["layer"], r["head"])]
        flat = off.reshape(-1)
        top = flat.topk(400).indices
        seen, shown = set(), 0
        print(f"\n--- L{r['layer']} h{r['head']} (sym {r['sym']:.2f}, repeats {r['same']:.2f}): top off-sink, off-self attention")
        for i in top.tolist():
            b, rem = divmod(i, off.shape[1] * T)
            t, s = divmod(rem, T)
            t += skip
            if (b, t) in seen:
                continue
            seen.add((b, t))
            d = docs[b].tolist()
            print(f"  {off[b, t - skip, s]:.2f}  q: {ctx(tok, d, t, before=8, after=0)}   ->  k: {ctx(tok, d, s, before=6, after=2)}")
            shown += 1
            if shown == 10:
                break


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 16)
