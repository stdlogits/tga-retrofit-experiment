"""NorMuonH (Hyperball) + NAdam optimizer stack and WSD+rsqrt schedule for canonical sTGA retrofitting.

Matches ``pretrain-experiment``'s authoritative recipe:
- ``NorMuonH`` updates the 2D attention matrices (``q_proj``, ``k_proj``, and per-head
  ``q_bilinear``) in packed shape buckets: Nesterov momentum, quintic Newton-Schulz
  orthogonalization (BF16 Tensor Cores on CUDA), longer-axis second-moment adaptation,
  spectral-norm scaling, and exact FP32 Hyperball retraction onto each matrix's initial
  Frobenius sphere.
- ``NAdam`` updates elementwise gains and biases (``q_gain``, ``q_sink``, optional ``q_bias``)
  in packed shape buckets with constant-momentum Nesterov Adam (``momentum=0.95, beta2=0.95``),
  fusing the canonical ``q_gain >= Q_GAIN_MIN`` positivity projection directly into the compiled
  kernel.
- Schedule (``lr_multiplier``): ``2%`` linear warmup of a fixed reference horizon ``ref_steps``,
  flat through ``75%`` of ``ref_steps``, ``1/sqrt(t)`` extended-stable decay past ``75%`` of
  ``ref_steps``, and ``1 - sqrt(u)`` cooldown to ``0`` over the final ``25%`` of ``total_steps``.

CUDA optimizations (4090 / H100):
- Static-shape compiled ``NorMuonH`` (``dynamic=False``) with in-place state updates and pre-allocated
  grad/lr buffers (zero per-step HBM allocation churn or CPU scalar syncs).
- BF16 power-iteration matvecs inside ``_spectral_norm`` (halves HBM traffic and fits working tiles
  inside 4090's 72 MB / H100's 50 MB L2 cache while keeping Hyperball retraction exact in FP32).
- Batched, compiled ``NAdam`` with fused ``q_gain > 0`` clamp (replaces ~80 tiny eager launches with 1).
"""

from __future__ import annotations

import math
from collections import defaultdict
from dataclasses import dataclass

import torch
from torch import Tensor

from .tga import Q_GAIN_MIN

NS_COEFFS = (3.4445, -4.7750, 2.0315)
NS_CUDA_DTYPE = torch.bfloat16
MOMENTUM_CUDA_DTYPE = torch.bfloat16
SPECTRAL_POWER_STEPS = 3

WARMUP_FRAC = 0.02
RSQRT_FLAT_FRAC = 0.75
COOLDOWN_FRAC = 0.25


def _momentum_dtype(sample: Tensor) -> torch.dtype:
    return MOMENTUM_CUDA_DTYPE if sample.is_cuda else torch.float32


def _ns_dtype(sample: Tensor) -> torch.dtype:
    return NS_CUDA_DTYPE if sample.device.type in ("cuda", "mps") else torch.float32


def _second_moment_shape(rows: int, cols: int) -> tuple[int, int]:
    return (rows, 1) if rows >= cols else (1, cols)


def _spectral_norm(
    matrix: Tensor,
    vector: Tensor,
    eps: float,
    work_dtype: torch.dtype,
    steps: int = SPECTRAL_POWER_STEPS,
) -> tuple[Tensor, Tensor]:
    """Deterministic warm/restart power-iteration lower bound on batched spectral norms."""
    row = matrix.square().sum(dim=-1).argmax(dim=-1)
    restart = matrix.gather(
        -2, row[:, None, None].expand(-1, 1, matrix.shape[-1])
    ).squeeze(-2)
    restart = restart / restart.norm(dim=-1, keepdim=True).clamp_min(eps)
    mat_w = matrix.to(work_dtype)
    mat_wt = mat_w.mT
    warm_image = (mat_w @ vector.to(work_dtype).unsqueeze(-1)).squeeze(-1).float()
    restart_image = (mat_w @ restart.to(work_dtype).unsqueeze(-1)).squeeze(-1).float()
    use_warm = warm_image.square().sum(dim=-1, keepdim=True) > (
        restart_image.square().sum(dim=-1, keepdim=True)
    )
    image = torch.where(use_warm, warm_image, restart_image)
    for it in range(steps):
        if it:
            image = (mat_w @ vector.to(work_dtype).unsqueeze(-1)).squeeze(-1).float()
        left = image / image.norm(dim=-1, keepdim=True).clamp_min(eps)
        vector = (mat_wt @ left.to(work_dtype).unsqueeze(-1)).squeeze(-1).float()
        vector = vector / vector.norm(dim=-1, keepdim=True).clamp_min(eps)
    image = (mat_w @ vector.to(work_dtype).unsqueeze(-1)).squeeze(-1).float()
    return image.norm(dim=-1), vector


def _spectral_tangent_step(
    parameters: Tensor,
    update: Tensor,
    radii: Tensor,
    vector: Tensor,
    lr: Tensor,
    eps: float,
    work_dtype: torch.dtype,
) -> tuple[Tensor, Tensor]:
    """Normalize tangent trial step and retract to each matrix's initial FP32 Frobenius sphere."""
    update = update / update.norm(dim=(-2, -1), keepdim=True).clamp_min(eps)
    weight_sq = parameters.square().sum(dim=(-2, -1), keepdim=True)
    radial = (parameters * update).sum(dim=(-2, -1), keepdim=True) / weight_sq.clamp_min(eps)
    tangent = update - radial * parameters
    tangent_norm = tangent.norm(dim=(-2, -1), keepdim=True)
    moving = tangent_norm > 32 * torch.finfo(parameters.dtype).eps
    tangent = torch.where(
        moving, tangent / tangent_norm.clamp_min(eps), torch.zeros_like(tangent)
    )
    sigma, vector = _spectral_norm(tangent, vector, eps, work_dtype)
    factor = math.sqrt(parameters.shape[-2] / parameters.shape[-1])
    trial = parameters - lr * factor * tangent / sigma[:, None, None].clamp_min(eps)
    projected = radii[:, None, None] * trial / trial.norm(dim=(-2, -1), keepdim=True).clamp_min(eps)
    return torch.where(moving & (lr != 0), projected, parameters), vector


def _normuonh_batch_core(
    momentum: Tensor,
    second_moment: Tensor,
    parameters: Tensor,
    radii: Tensor,
    spectral_vectors: Tensor,
    gradient: Tensor,
    lr: Tensor,
    momentum_beta: float,
    beta2: float,
    eps: float,
    ns_steps: int,
    ns_dtype: torch.dtype,
) -> tuple[Tensor, Tensor, Tensor, Tensor]:
    a, b, c = NS_COEFFS
    grad_f32 = gradient.float()
    updated = torch.lerp(momentum.float(), grad_f32, 1.0 - momentum_beta)
    direction = torch.lerp(grad_f32, updated, momentum_beta)
    transposed = direction.shape[-2] > direction.shape[-1]
    x = direction.mT if transposed else direction
    x = x / (x.norm(dim=(-2, -1), keepdim=True) + 1e-7)
    x = x.to(ns_dtype)
    for _ in range(ns_steps):
        gram = x @ x.mT
        gram2 = gram @ gram
        x = a * x + (b * gram + c * gram2) @ x
    x = x.to(direction.dtype)
    update = x.mT if transposed else x
    reduce_dim = -1 if update.shape[-2] >= update.shape[-1] else -2
    second_moment = torch.lerp(
        second_moment, update.square().mean(dim=reduce_dim, keepdim=True), 1.0 - beta2
    )
    update = update / (second_moment.sqrt() + eps)
    projected, spectral_vectors = _spectral_tangent_step(
        parameters, update, radii, spectral_vectors, lr, eps, ns_dtype
    )
    return updated.to(momentum.dtype), second_moment, projected, spectral_vectors


def _normuonh_batch_inplace(
    momentum: Tensor,
    second_moment: Tensor,
    parameters: Tensor,
    radii: Tensor,
    spectral_vectors: Tensor,
    gradient: Tensor,
    lr: Tensor,
    momentum_beta: float,
    beta2: float,
    eps: float,
    ns_steps: int,
    ns_dtype: torch.dtype,
) -> None:
    nm, ns, proj, nv = _normuonh_batch_core(
        momentum,
        second_moment,
        parameters,
        radii,
        spectral_vectors,
        gradient,
        lr,
        momentum_beta,
        beta2,
        eps,
        ns_steps,
        ns_dtype,
    )
    momentum.copy_(nm)
    second_moment.copy_(ns)
    parameters.copy_(proj)
    spectral_vectors.copy_(nv)


_compiled_normuonh_inplace = torch.compile(
    _normuonh_batch_inplace,
    fullgraph=True,
    dynamic=False,
)

_compiled_normuonh_subset = torch.compile(
    _normuonh_batch_core,
    fullgraph=True,
    dynamic=True,
)


@dataclass
class _ShapeBucket:
    group_index: int
    params: tuple[torch.nn.Parameter, ...]
    master: Tensor | None = None
    momentum: Tensor | None = None
    second_moment: Tensor | None = None
    radius: Tensor | None = None
    spectral_vector: Tensor | None = None
    grad_buf: Tensor | None = None


class NorMuonH(torch.optim.Optimizer):
    """Batched NorMuon with spectral scaling and Hyperball retraction."""

    def __init__(
        self,
        params,
        *,
        lr: float = 3e-2,
        momentum: float = 0.95,
        beta2: float = 0.95,
        eps: float = 1e-8,
        ns_steps: int = 5,
    ):
        defaults = {
            "lr": lr,
            "momentum": momentum,
            "beta2": beta2,
            "eps": eps,
            "ns_steps": ns_steps,
        }
        super().__init__(params, defaults)
        self._initial_radii: dict[torch.nn.Parameter, Tensor] = {}
        self._lr_bufs: dict[torch.device, Tensor] = {}
        for group in self.param_groups:
            for p in group["params"]:
                if p.ndim != 2:
                    raise ValueError(f"NorMuonH requires 2D matrices, got {tuple(p.shape)}")
                radius = p.detach().float().norm()
                if not math.isfinite(radius.item()) or radius.item() <= 0:
                    raise ValueError(f"Hyperball requires finite nonzero norm, got {radius.item()}")
                self._initial_radii[p] = radius
        self._buckets = self._build_buckets()

    def _build_buckets(self) -> list[_ShapeBucket]:
        buckets = []
        for idx, group in enumerate(self.param_groups):
            shapes: dict[tuple[torch.device, tuple[int, int]], list[torch.nn.Parameter]] = defaultdict(list)
            for p in group["params"]:
                shapes[(p.device, tuple(p.shape))].append(p)
            for members in shapes.values():
                buckets.append(_ShapeBucket(idx, tuple(members)))
        return buckets

    def _allocate(self, bucket: _ShapeBucket) -> None:
        if bucket.master is not None:
            return
        sample = bucket.params[0]
        if any(p.dtype != torch.float32 for p in bucket.params):
            raise RuntimeError("NorMuonH.materialize() must run while parameters hold FP32 weights")
        count = len(bucket.params)
        rows, cols = sample.shape
        kw = {"device": sample.device, "dtype": torch.float32}
        bucket.master = torch.stack([p.detach().clone() for p in bucket.params])
        bucket.momentum = torch.zeros(count, rows, cols, device=sample.device, dtype=_momentum_dtype(sample))
        bucket.second_moment = torch.zeros(count, *_second_moment_shape(rows, cols), **kw)
        bucket.spectral_vector = torch.zeros(count, cols, **kw)
        bucket.radius = torch.stack([self._initial_radii[p].to(sample.device) for p in bucket.params])

    def _get_lr_tensor(self, dev: torch.device, lr_val: float) -> Tensor:
        buf = self._lr_bufs.get(dev)
        if buf is None:
            buf = torch.empty((), device=dev, dtype=torch.float32)
            self._lr_bufs[dev] = buf
        buf.fill_(lr_val)
        return buf

    @torch.no_grad()
    def materialize(self) -> None:
        """Allocate FP32 masters and optimizer state before casting working parameters to BF16."""
        for bucket in self._buckets:
            self._allocate(bucket)

    @torch.no_grad()
    def step(self, closure=None):
        loss = None if closure is None else closure()
        for bucket in self._buckets:
            present = [i for i, p in enumerate(bucket.params) if p.grad is not None]
            if not present:
                continue
            self._allocate(bucket)
            group = self.param_groups[bucket.group_index]
            params = [bucket.params[i] for i in present]
            dev = bucket.master.device
            lr_t = self._get_lr_tensor(dev, group["lr"])
            ns_dtype = _ns_dtype(bucket.master)

            if len(present) == len(bucket.params):
                g0 = params[0].grad.detach()
                if bucket.grad_buf is None or bucket.grad_buf.dtype != g0.dtype:
                    bucket.grad_buf = torch.empty(
                        len(params), *g0.shape, device=dev, dtype=g0.dtype
                    )
                torch.stack([p.grad.detach() for p in params], out=bucket.grad_buf)
                fn = _compiled_normuonh_inplace if bucket.master.is_cuda else _normuonh_batch_inplace
                fn(
                    bucket.momentum,
                    bucket.second_moment,
                    bucket.master,
                    bucket.radius,
                    bucket.spectral_vector,
                    bucket.grad_buf,
                    lr_t,
                    group["momentum"],
                    group["beta2"],
                    group["eps"],
                    group["ns_steps"],
                    ns_dtype,
                )
                torch._foreach_copy_([p.data for p in params], list(bucket.master.unbind(0)))
            else:
                grad = torch.stack([p.grad.detach() for p in params])
                idx = torch.tensor(present, device=dev, dtype=torch.long)
                fn = _compiled_normuonh_subset if bucket.master.is_cuda else _normuonh_batch_core
                nm, ns, proj, nv = fn(
                    bucket.momentum.index_select(0, idx),
                    bucket.second_moment.index_select(0, idx),
                    bucket.master.index_select(0, idx),
                    bucket.radius.index_select(0, idx),
                    bucket.spectral_vector.index_select(0, idx),
                    grad,
                    lr_t,
                    group["momentum"],
                    group["beta2"],
                    group["eps"],
                    group["ns_steps"],
                    ns_dtype,
                )
                bucket.momentum.index_copy_(0, idx, nm)
                bucket.second_moment.index_copy_(0, idx, ns)
                bucket.spectral_vector.index_copy_(0, idx, nv)
                bucket.master.index_copy_(0, idx, proj)
                torch._foreach_copy_([p.data for p in params], list(proj.unbind(0)))
        return loss


def _nadam_batch_inplace(
    master: Tensor,
    exp_avg: Tensor,
    exp_avg_sq: Tensor,
    grad: Tensor,
    lr: Tensor,
    bias_corr_g: Tensor,
    bias_corr_m: Tensor,
    inv_bias_corr_v: Tensor,
    mom: float,
    beta2: float,
    eps: float,
    has_min: bool,
    min_val: float,
) -> None:
    g = grad.float()
    exp_avg.lerp_(g, 1.0 - mom)
    exp_avg_sq.mul_(beta2).addcmul_(g, g, value=1.0 - beta2)
    denom = (exp_avg_sq * inv_bias_corr_v).sqrt().add_(eps)
    step_vec = (bias_corr_g * g + bias_corr_m * exp_avg) / denom
    master.sub_(lr * step_vec)
    if has_min:
        master.clamp_min_(min_val)


_compiled_nadam_inplace = torch.compile(
    _nadam_batch_inplace,
    fullgraph=True,
    dynamic=False,
)


@dataclass
class _NAdamBucket:
    group_index: int
    params: tuple[torch.nn.Parameter, ...]
    min_val: float | None
    step: int = 0
    master: Tensor | None = None
    exp_avg: Tensor | None = None
    exp_avg_sq: Tensor | None = None
    grad_buf: Tensor | None = None


class NAdam(torch.optim.Optimizer):
    """Batched constant-momentum Nesterov Adam for gains and biases (with optional ``min_val`` projection)."""

    def __init__(
        self,
        params,
        *,
        lr: float = 3e-2,
        momentum: float = 0.95,
        beta2: float = 0.95,
        eps: float = 1e-8,
        min_val: float | None = None,
    ):
        super().__init__(
            params,
            {"lr": lr, "momentum": momentum, "beta2": beta2, "eps": eps, "min_val": min_val},
        )
        self._buckets = self._build_buckets()
        self._scalar_bufs: dict[torch.device, tuple[Tensor, Tensor, Tensor, Tensor]] = {}

    def _build_buckets(self) -> list[_NAdamBucket]:
        buckets = []
        for idx, group in enumerate(self.param_groups):
            min_val = group.get("min_val")
            shapes: dict[tuple[torch.device, tuple[int, ...]], list[torch.nn.Parameter]] = defaultdict(list)
            for p in group["params"]:
                shapes[(p.device, tuple(p.shape))].append(p)
            for members in shapes.values():
                buckets.append(_NAdamBucket(idx, tuple(members), min_val))
        return buckets

    def _allocate(self, bucket: _NAdamBucket) -> None:
        if bucket.master is not None:
            return
        sample = bucket.params[0]
        bucket.master = torch.stack([p.detach().float().clone() for p in bucket.params])
        bucket.exp_avg = torch.zeros_like(bucket.master)
        bucket.exp_avg_sq = torch.zeros_like(bucket.master)

    def _get_scalars(
        self, dev: torch.device, lr: float, bg: float, bm: float, inv_bv: float
    ) -> tuple[Tensor, Tensor, Tensor, Tensor]:
        bufs = self._scalar_bufs.get(dev)
        if bufs is None:
            bufs = tuple(torch.empty((), device=dev, dtype=torch.float32) for _ in range(4))
            self._scalar_bufs[dev] = bufs
        bufs[0].fill_(lr)
        bufs[1].fill_(bg)
        bufs[2].fill_(bm)
        bufs[3].fill_(inv_bv)
        return bufs

    @torch.no_grad()
    def materialize(self) -> None:
        for bucket in self._buckets:
            self._allocate(bucket)

    @torch.no_grad()
    def step(self, closure=None):
        loss = None if closure is None else closure()
        for bucket in self._buckets:
            if not any(p.grad is not None for p in bucket.params):
                continue
            self._allocate(bucket)
            group = self.param_groups[bucket.group_index]
            mom, beta2, lr, eps = group["momentum"], group["beta2"], group["lr"], group["eps"]
            dev = bucket.master.device
            bucket.step += 1
            t = bucket.step
            bg = (1.0 - mom) / (1.0 - mom ** t)
            bm = mom / (1.0 - mom ** (t + 1))
            inv_bv = 1.0 / (1.0 - beta2 ** t)

            grads = [
                torch.zeros_like(p.data) if p.grad is None else p.grad.detach()
                for p in bucket.params
            ]
            if bucket.grad_buf is None or bucket.grad_buf.dtype != grads[0].dtype:
                bucket.grad_buf = torch.empty(
                    len(grads), *grads[0].shape, device=dev, dtype=grads[0].dtype
                )
            torch.stack(grads, out=bucket.grad_buf)

            lr_t, bg_t, bm_t, inv_bv_t = self._get_scalars(dev, lr, bg, bm, inv_bv)
            fn = _compiled_nadam_inplace if bucket.master.is_cuda else _nadam_batch_inplace
            has_min = bucket.min_val is not None
            fn(
                bucket.master,
                bucket.exp_avg,
                bucket.exp_avg_sq,
                bucket.grad_buf,
                lr_t,
                bg_t,
                bm_t,
                inv_bv_t,
                mom,
                beta2,
                eps,
                has_min,
                float(bucket.min_val) if has_min else 0.0,
            )
            torch._foreach_copy_([p.data for p in bucket.params], list(bucket.master.unbind(0)))
        return loss


def build_optimizers(layers: dict[int, torch.nn.Module], *, lr: float = 3e-2) -> list[torch.optim.Optimizer]:
    """Build the authoritative NorMuonH + NAdam stack (call before casting working weights to BF16)."""
    matrices = []
    q_gains = []
    unconstrained = []
    for l in sorted(layers):
        mod = layers[l]
        matrices.extend(mod.matrices())
        q_gains.append(mod.q_gain)
        unconstrained.extend(mod.unconstrained_params())

    opt_m = NorMuonH([{"params": matrices, "lr": lr, "base_lr": lr}], lr=lr)
    nadam_groups = [{"params": q_gains, "lr": lr, "base_lr": lr, "min_val": Q_GAIN_MIN}]
    if unconstrained:
        nadam_groups.append({"params": unconstrained, "lr": lr, "base_lr": lr, "min_val": None})
    opt_g = NAdam(nadam_groups, lr=lr)
    opt_m.materialize()
    opt_g.materialize()
    return [opt_m, opt_g]


def resolve_schedule(
    total_steps: int,
    *,
    ref_steps: int | None = None,
) -> tuple[int, int, int, int]:
    """Return ``(warmup_steps, flat_step, decay_start, decay_steps)`` for the WSD+rsqrt schedule.

    Matches ``pretrain-experiment``:
    - ``warmup_steps``: first 2% of the fixed reference length ``ref_steps`` (defaults to ``total_steps``).
    - ``flat_step``: last 1-indexed step held flat (75% of ``ref_steps``); past it the rate scales as
      ``sqrt(flat_step / s)``.
    - ``decay_steps``: final 25% of ``total_steps``, cooled as ``1 - sqrt(u)`` to ``0`` starting after
      ``decay_start = total_steps - decay_steps``.
    """
    if total_steps < 1:
        raise ValueError(f"total_steps must be positive, got {total_steps}")
    ref = total_steps if ref_steps is None else ref_steps
    if ref < 1:
        raise ValueError(f"ref_steps must be positive, got {ref}")
    decay_steps = max(1, round(total_steps * COOLDOWN_FRAC))
    warmup_steps = min(max(1, round(ref * WARMUP_FRAC)), max(0, total_steps - decay_steps))
    flat_step = max(1, round(ref * RSQRT_FLAT_FRAC))
    decay_start = total_steps - decay_steps
    return warmup_steps, flat_step, decay_start, decay_steps


def lr_multiplier(step: int, total_steps: int, *, ref_steps: int | None = None) -> float:
    """Learning-rate multiplier at 0-indexed ``step`` (1-indexed ``s = step + 1``)."""
    s = step + 1
    warmup_steps, flat_step, decay_start, decay_steps = resolve_schedule(
        total_steps, ref_steps=ref_steps
    )
    if warmup_steps > 0 and s <= warmup_steps:
        env = s / warmup_steps
    elif s <= decay_start:
        env = 1.0
    else:
        u = min(1.0, (s - decay_start) / decay_steps)
        env = 1.0 - math.sqrt(u)
    ramp = 1.0 if s <= flat_step else math.sqrt(flat_step / s)
    return env * ramp


def set_lr_multiplier(optimizers: list[torch.optim.Optimizer], mult: float) -> None:
    for opt in optimizers:
        for group in opt.param_groups:
            group["lr"] = group["base_lr"] * mult
