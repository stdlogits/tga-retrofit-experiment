"""The QK-form symmetry check (like_matches_like.py's part 1) on a dense model, every layer: is similarity search a
property of a hybrid's softmax layers or of softmax attention generally? Lag-0 form (RoPE cancels), whitened by the
attention input's covariance over held-out DCLM documents. Qwen3-style attention (q_norm, k_norm).
usage: dense_form.py <hf model id> [n_docs]"""
import json
import pathlib
import sys

import numpy as np
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from census import OUT, ROOT  # noqa: E402
from like_matches_like import form_stats  # noqa: E402
from tga_retrofit.ica import random_orthogonal  # noqa: E402

CORPUS = pathlib.Path(ROOT).parent / "neuron-lens/data/corpus/act-dclm.jsonl"


@torch.no_grad()
def main(model_id, n_docs=16, T=512, skip=16):
    dev = torch.device("mps")
    tok = AutoTokenizer.from_pretrained(model_id)
    lm = AutoModelForCausalLM.from_pretrained(model_id, dtype=torch.bfloat16).to(dev).eval()
    docs = []
    with open(CORPUS) as f:
        for i, line in enumerate(f):
            if i < 15000:  # held out, as blind.py
                continue
            ids = tok(json.loads(line)["text"])["input_ids"]
            if len(ids) >= T:
                docs.append(ids[:T])
            if len(docs) == n_docs:
                break
    layers = lm.model.layers
    d = lm.config.hidden_size
    acc = {i: [torch.zeros(d, dtype=torch.float64), torch.zeros(d, d, dtype=torch.float64), 0] for i in range(len(layers))}
    hooks = []
    for i, layer in enumerate(layers):
        def pre(m, args, kwargs, i=i):
            x = kwargs.get("hidden_states", args[0] if args else None)[:, skip:].reshape(-1, d).float()
            a = acc[i]
            a[0] += x.sum(0).cpu().double()
            a[1] += (x.T @ x).cpu().double()
            a[2] += x.shape[0]
        hooks.append(layer.self_attn.register_forward_pre_hook(pre, with_kwargs=True))
    for j in range(0, n_docs, 4):
        lm(input_ids=torch.tensor(docs[j:j + 4], device=dev), use_cache=False)
    for h in hooks:
        h.remove()
    cfg = lm.config
    H, KV, HD = cfg.num_attention_heads, cfg.num_key_value_heads, cfg.head_dim
    G = H // KV
    rows = []
    for i, layer in enumerate(layers):
        s, ss, n = acc[i]
        mu = s / n
        ev, U = torch.linalg.eigh(ss / n - torch.outer(mu, mu))
        half = (U * ev.clamp_min(0).sqrt()) @ U.T
        at = layer.self_attn
        Wq = at.q_proj.weight.float().cpu().double().view(H, HD, d)
        Wk = at.k_proj.weight.float().cpu().double().view(KV, HD, d)
        gq = at.q_norm.weight.float().cpu().double()
        gk = at.k_norm.weight.float().cpu().double()
        for h in range(H):
            Qf = (gq[:, None] * Wq[h]) @ half
            Kf = (gk[:, None] * Wk[h // G]) @ half
            fs, pos = form_stats(Qf, Kf)
            nl = [form_stats(random_orthogonal(HD, seed=k) @ Qf, Kf) for k in range(2)]
            rows.append(dict(layer=i, head=h, sym=fs, pos=pos, sym_null=float(np.mean([x[0] for x in nl])),
                             pos_null=float(np.mean([x[1] for x in nl]))))
    name = model_id.split("/")[-1].lower()
    json.dump(rows, open(f"{OUT}/dense_form_{name}.json", "w"))
    print(f"{model_id}: {len(layers)} layers x {H} heads; median sym {np.median([r['sym'] for r in rows]):.2f} "
          f"(chance {np.median([r['sym_null'] for r in rows]):.2f}), pos {np.median([r['pos'] for r in rows]):.2f} "
          f"(chance {np.median([r['pos_null'] for r in rows]):.2f}); heads with sym > .7 and pos > .7: "
          f"{np.mean([(r['sym'] > .7) and (r['pos'] > .7) for r in rows]):.0%}")
    for i in range(0, len(layers), 3):
        rl = [r for r in rows if r["layer"] == i]
        print(f"  L{i:<2d} sym median {np.median([r['sym'] for r in rl]):.2f} [{min(r['sym'] for r in rl):.2f}-{max(r['sym'] for r in rl):.2f}]"
              f"  pos {np.median([r['pos'] for r in rl]):.2f}")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 16)
