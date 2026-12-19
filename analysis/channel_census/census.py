"""Channel census of a retrofit's QK bases: which channels carry the attention pattern, which are dead or junk.

For every (layer, kv head) and every channel c of a basis, the exact logit term the channel adds,
    L_c[t, s] = scale * (q_t . RoPE_s(v_c)) * (a_{s,c} - m_c),
where k_s - mu = sum_c a_{s,c} v_c (the basis's coordinates and directions) and m_c is the channel's mean over the
held-out keys (mean ablation; under NoPE the mean is softmax-invariant). Bases on the unmodified teacher (its own
attention, RoPE included): native coordinates, a Haar rotation, the Stage 1 ICA. TGA on the retrofit's own q, k and
attention (NoPE, local: the teacher's cached layer inputs). Per channel:
  work   mean |sum_s A_ts L_c[t,s] - mean_{s<=t} L_c[t,s]| (the blind check's work, made exact under RoPE)
  abl    KL(A || softmax(logits - L_c)) per query row, mean (nats)
  sink   share of the channel's |per-key work| that lands on key position 0; self: on s = t
  kurt   excess kurtosis of a_c over held-out keys
Per (layer, kv) a keep-top-n curve: ablate every channel outside the top n by work at once.
"""
from __future__ import annotations

import json
import pathlib
import sys
import time

import torch

from tga_retrofit.adapter import TeacherAttention, apply_rope, rotate_half
from tga_retrofit.cache import TeacherCache
from tga_retrofit.ica import random_orthogonal
from tga_retrofit.tga import TGALayer

ROOT = str(pathlib.Path(__file__).resolve().parents[2])
OUT = f"{ROOT}/data/census"  # untracked outputs
RUNS = {
    "olmicro-810m-base": ("data/cache/olmicro-810m-base_T512", "data/ica/olmicro-810m-base_T512.pt",
                          "runs/olmicro-810m-base/tga_unpinq_posqg_s4000_ref2k/checkpoint.pt"),
    "qwen3.5-2b": ("data/cache/qwen3.5-2b_T512", "data/ica/qwen3.5-2b_T512.pt",
                   "runs/qwen3.5-2b/tga_canon_ica_s2k/checkpoint.pt"),
}
KEEP = [1, 2, 4, 8, 16, 32, 64, 96, 128, 160, 192, 224, 240, 256]
BETAS = [1.0, 1.15, 1.3, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0]
dev = torch.device("mps")


def kl_rows(lp: torch.Tensor, lq: torch.Tensor, rows: slice) -> torch.Tensor:
    """Mean over query rows (t in rows) of KL(p || q) from log-probs [..., T, T]; returns [...]."""
    p = lp[..., rows, :].exp()
    return (p * (lp[..., rows, :] - lq[..., rows, :])).sum(-1).mean(-1)


@torch.no_grad()
def census_basis(qr, lg, lpA, a, V, rd, cos, sin, scale, mask, skip, chunk=8):
    """qr [B,G,T,HD] post-RoPE queries; lg logits, lpA log-probs [B,G,T,T]; a [B,T,C] coords; V [C,HD] directions.

    Returns per-channel dict of tensors [C] and a keep-top-n KL curve.
    """
    B, G, T, HD = qr.shape
    C = a.shape[-1]
    m = a.mean(dim=(0, 1))  # [C]
    ac = a - m  # [B,T,C]
    rows = slice(skip, T)
    tri = mask.float()  # [T,T] causal
    n_causal = tri.sum(-1)  # [T]
    out = {k: torch.zeros(C) for k in ("work", "abl", "sink", "self")}
    A = lpA.exp()
    base = lpA  # log-probs of the full pattern
    for c0 in range(0, C, chunk):
        cs = slice(c0, min(C, c0 + chunk))
        Vc = V[cs]  # [c,HD]
        n = Vc.shape[0]
        if rd > 0:
            vr, vn = Vc[:, :rd], Vc[:, rd:]
            P1 = qr[None, ..., :rd] * vr[:, None, None, None, :]  # [c,B,G,T,rd]
            P2 = qr[None, ..., :rd] * rotate_half(vr)[:, None, None, None, :]
            M = P1 @ cos.transpose(-1, -2) + P2 @ sin.transpose(-1, -2)  # [c,B,G,T,T]
            M = M + torch.einsum("bgtd,cd->cbgt", qr[..., rd:], vn)[..., None]
        else:
            M = torch.einsum("bgtd,cd->cbgt", qr, Vc)[..., None]  # [c,B,G,T,1] constant in s
        L = scale * M * ac[:, :, cs].permute(2, 0, 1)[:, :, None, None, :]  # [c,B,G,T,T]
        L = L * tri  # causal
        mean_row = L.sum(-1, keepdim=True) / n_causal[:, None]  # [c,B,G,T,1]
        term = A[None] * (L - mean_row) * tri  # per-key work
        w = term.sum(-1)  # [c,B,G,T]
        out["work"][cs] = w[..., rows].abs().mean(dim=(1, 2, 3)).cpu()
        tabs = term[..., rows, :].abs()
        tot = tabs.sum(dim=(1, 2, 3, 4)).clamp_min(1e-30)
        out["sink"][cs] = (tabs[..., 0].sum(dim=(1, 2, 3)) / tot).cpu()
        diag = torch.diagonal(term, dim1=-2, dim2=-1)[..., rows].abs()  # [c,B,G,T']
        out["self"][cs] = (diag.sum(dim=(1, 2, 3)) / tot).cpu()
        # ablation: remove the channel's (mean-ablated) term from the logits
        lq = torch.log_softmax((lg[None] - L).masked_fill(~mask, -1e9), dim=-1)
        out["abl"][cs] = kl_rows(base[None], lq, rows).mean(dim=(1, 2)).cpu()
        del M, L, term, tabs, lq
    # keep-top-n curve, by work; also with the kept channels' term rescaled by the best beta (sharpness put back)
    order = out["work"].argsort(descending=True).to(qr.device)

    def drop_logit(drop):
        dk = (ac[..., drop] @ V[drop])  # [B,T,HD] in native coords
        if rd > 0:
            dk = apply_rope(dk[:, None], cos[None], sin[None])[:, 0]
        return scale * (qr @ dk[:, None].transpose(-1, -2))  # [B,G,T,T]

    dl_all = drop_logit(order)
    l_mean = lg - dl_all  # the mean key's logit (position-dependent under RoPE)
    curve = {}
    for k in [k for k in KEEP if k < C] + [0]:
        dl = drop_logit(order[k:]) if k > 0 else dl_all
        kl1 = None
        best = (float("inf"), None)
        for beta in BETAS:
            lq = torch.log_softmax((l_mean + beta * (dl_all - dl)).masked_fill(~mask, -1e9), dim=-1)
            v = kl_rows(base, lq, rows).mean().item()
            if beta == 1.0:
                kl1 = v
            if v < best[0]:
                best = (v, beta)
        curve[k] = {"kl": kl1, "kl_beta": best[0], "beta": best[1]}
    return out, curve


def kurt(a: torch.Tensor, skip: int) -> torch.Tensor:
    x = a[:, skip:].reshape(-1, a.shape[-1]).cpu().double()
    x = x - x.mean(0)
    return ((x.pow(4).mean(0) / x.pow(2).mean(0).pow(2).clamp_min(1e-30)) - 3.0).float().cpu()


@torch.no_grad()
def run(model: str, n_docs: int, out_path: str):
    cdir, ipath, ckpath = RUNS[model]
    cache = TeacherCache(f"{ROOT}/{cdir}")
    ica = torch.load(f"{ROOT}/{ipath}", weights_only=False)["bases"]
    ck = torch.load(f"{ROOT}/{ckpath}", weights_only=False)
    idx = cache.eval_indices[:n_docs]
    skip = cache.skip
    res = {"model": model, "n_docs": n_docs, "units": [], "curves": []}
    for l in cache.att_layers:
        t0 = time.time()
        sp = cache.specs[l]
        B, T = n_docs, cache.seq_len
        KV, G, HD, rd = sp.kv_heads, sp.gqa_groups, sp.head_dim, sp.rotary_dim
        x = cache.load_x(l, idx, device=dev)
        ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=torch.float32).to(dev)
        qh, kh = ta.qk(x)  # [B,T,H,HD], [B,T,KV,HD]
        cos, sin = cache.rope_on(l, dev)
        if rd > 0:
            cos, sin = cos[0, :, :rd].float(), sin[0, :, :rd].float()  # [T, rd]
        else:
            cos = sin = None
        qr = apply_rope(qh.transpose(1, 2), cos[None] if rd else None, sin[None] if rd else None)
        kr = apply_rope(kh.transpose(1, 2), cos[None] if rd else None, sin[None] if rd else None)
        mask = torch.ones(T, T, dtype=torch.bool, device=dev).tril()
        st = TGALayer.from_checkpoint_state(sp, ck["layers"][l], frozen=True).to(dev).eval()
        qs, ks, zs = st.qk(x.float(), return_z=True)  # [B,H,T,HD], [B,KV,T,HD], z [B,T,KV,HD]?
        qgain = ck["layers"][l]["q_gain"].float()  # [H, HD]
        for g in range(KV):
            hs = slice(g * G, (g + 1) * G)
            # teacher pattern
            lt = (qr[:, hs] @ kr[:, g:g + 1].transpose(-1, -2)) * sp.scaling
            lpT = torch.log_softmax(lt.masked_fill(~mask, -1e9), dim=-1)
            AT = lpT.exp()
            # student pattern
            ls_ = (qs[:, hs] @ ks[:, g:g + 1].transpose(-1, -2)) * sp.scaling
            lpS = torch.log_softmax(ls_.masked_fill(~mask, -1e9), dim=-1)
            AS = lpS.exp()
            k_g = kh[:, :, g]  # [B,T,HD]
            p = ica[(l, g)]
            mu = p["mu"].float().to(dev)
            W, Winv = p["W"].float().to(dev), p["Winv"].float().to(dev)
            R = random_orthogonal(HD, seed=1000 + 10 * l + g).float().to(dev)
            bases = {
                "native": ((k_g - mu), torch.eye(HD, device=dev)),
                "rotated": ((k_g - mu) @ R.T, R),
                "ica": ((k_g - mu) @ W.T, Winv.T.contiguous()),
            }
            for name, (a, V) in bases.items():
                o, curve = census_basis(qr[:, hs], lt, lpT, a, V, rd, cos, sin, sp.scaling, mask, skip)
                kz = kurt(a, skip)
                for c in range(HD):
                    res["units"].append(dict(layer=l, kv=g, c=c, basis=name, live=bool(name != "ica" or c < int(p["rank"])),
                                             work=o["work"][c].item(), abl=o["abl"][c].item(), sink=o["sink"][c].item(),
                                             self=o["self"][c].item(), kurt=kz[c].item()))
                res["curves"].append(dict(layer=l, kv=g, basis=name, kl=curve))
            # TGA in its own coordinates (NoPE)
            a = ks[:, g]  # [B,T,HD] post-SiLU, post-norm keys
            o, curve = census_basis(qs[:, hs], ls_, lpS, a, torch.eye(HD, device=dev), 0, None, None, sp.scaling, mask, skip)
            kz = kurt(a, skip)
            zg = zs[:, :, g] if zs.dim() == 4 and zs.shape[2] == KV else zs[:, g]
            kpass = (zg[:, skip:] > 0).float().mean(dim=(0, 1)).cpu()
            qpass = (qs[:, hs, skip:] > 0).float().mean(dim=(0, 2)).cpu()  # [G,HD]
            for c in range(HD):
                res["units"].append(dict(layer=l, kv=g, c=c, basis="tga", live=True,
                                         work=o["work"][c].item(), abl=o["abl"][c].item(), sink=o["sink"][c].item(),
                                         self=o["self"][c].item(), kurt=kz[c].item(), kpass=kpass[c].item(),
                                         qpass=qpass[:, c].tolist(), qgain=qgain[hs, c].tolist()))
            res["curves"].append(dict(layer=l, kv=g, basis="tga", kl=curve,
                                      kl_teacher_vs_tga=kl_rows(lpT, lpS, slice(skip, T)).mean().item()))
        print(f"{model} L{l}: {time.time() - t0:.1f}s", flush=True)
        del x, ta, qh, kh, qr, kr, st, qs, ks, zs
        torch.mps.empty_cache()
    json.dump(res, open(out_path, "w"))


if __name__ == "__main__":
    run(sys.argv[1], int(sys.argv[2]), sys.argv[3])
