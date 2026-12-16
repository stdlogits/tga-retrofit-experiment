"""NorMuonH (Hyperball) + NAdam optimizer stack and WSD+rsqrt schedule for DGA retrofitting.

Matches ``pretrain-experiment``'s authoritative recipe:
- ``NorMuonH`` updates the 2D attention projection matrices (``q_proj``, ``k_proj``) in packed shape
  buckets: Nesterov momentum, quintic Newton-Schulz orthogonalization, longer-axis second-moment
  adaptation, spectral-norm scaling, and Hyperball retraction onto each matrix's initial FP32
  Frobenius sphere.
- ``NAdam`` updates 1D/elementwise gains and biases (``q_gain``, optional ``q_bias``) along the
  constant-momentum Nesterov direction (``momentum=0.95, beta2=0.95``).
- Schedule (``lr_multiplier``): ``2%`` linear warmup of a fixed reference horizon ``ref_steps``,
  flat through ``75%`` of ``ref_steps``, ``1/sqrt(t)`` extended-stable decay past ``75%`` of
  ``ref_steps``, and ``1 - sqrt(u)`` cooldown to ``0`` over the final ``25%`` of ``total_steps``.
"""

from __future__ import annotations

import math
from collections import defaultdict
from dataclasses import dataclass

import torch
from torch import Tensor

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
    steps: int = SPECTRAL_POWER_STEPS,
) -> tuple[Tensor, Tensor]:
    """Deterministic warm/restart power-iteration lower bound on batched spectral norms."""
    row = matrix.square().sum(dim=-1).argmax(dim=-1)
    restart = matrix.gather(
        -2, row[:, None, None].expand(-1, 1, matrix.shape[-1])
    ).squeeze(-2)
    restart = restart / restart.norm(dim=-1, keepdim=True).clamp_min(eps)
    warm_image = (matrix @ vector.unsqueeze(-1)).squeeze(-1)
    restart_image = (matrix @ restart.unsqueeze(-1)).squeeze(-1)
    use_warm = warm_image.square().sum(dim=-1, keepdim=True) > (
        restart_image.square().sum(dim=-1, keepdim=True)
    )
    image = torch.where(use_warm, warm_image, restart_image)
    for it in range(steps):
        if it:
            image = (matrix @ vector.unsqueeze(-1)).squeeze(-1)
        left = image / image.norm(dim=-1, keepdim=True).clamp_min(eps)
        vector = (matrix.mT @ left.unsqueeze(-1)).squeeze(-1)
        vector = vector / vector.norm(dim=-1, keepdim=True).clamp_min(eps)
    image = (matrix @ vector.unsqueeze(-1)).squeeze(-1)
    return image.norm(dim=-1), vector


def _spectral_tangent_step(
    parameters: Tensor,
    update: Tensor,
    radii: Tensor,
    vector: Tensor,
    lr: Tensor,
    eps: float,
) -> tuple[Tensor, Tensor]:
    """Normalize tangent trial step and retract to each matrix's initial Frobenius sphere."""
    update = update / update.norm(dim=(-2, -1), keepdim=True).clamp_min(eps)
    weight_sq = parameters.square().sum(dim=(-2, -1), keepdim=True)
    radial = (parameters * update).sum(dim=(-2, -1), keepdim=True) / weight_sq.clamp_min(eps)
    tangent = update - radial * parameters
    tangent_norm = tangent.norm(dim=(-2, -1), keepdim=True)
    moving = tangent_norm > 32 * torch.finfo(parameters.dtype).eps
    tangent = torch.where(
        moving, tangent / tangent_norm.clamp_min(eps), torch.zeros_like(tangent)
    )
    sigma, vector = _spectral_norm(tangent, vector, eps)
    factor = math.sqrt(parameters.shape[-2] / parameters.shape[-1])
    trial = parameters - lr * factor * tangent / sigma[:, None, None].clamp_min(eps)
    projected = radii[:, None, None] * trial / trial.norm(dim=(-2, -1), keepdim=True).clamp_min(eps)
    return torch.where(moving & (lr != 0), projected, parameters), vector


def _normuonh_batch(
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
        x = a * x + (b * gram + c * gram @ gram) @ x
    x = x.to(direction.dtype)
    update = x.mT if transposed else x
    reduce_dim = -1 if update.shape[-2] >= update.shape[-1] else -2
    second_moment = torch.lerp(
        second_moment, update.square().mean(dim=reduce_dim, keepdim=True), 1.0 - beta2
    )
    update = update / (second_moment.sqrt() + eps)
    projected, spectral_vectors = _spectral_tangent_step(
        parameters, update, radii, spectral_vectors, lr, eps
    )
    return updated.to(momentum.dtype), second_moment, projected, spectral_vectors


_compiled_normuonh_batch = torch.compile(
    _normuonh_batch,
    fullgraph=True,
    dynamic=True,
    mode="max-autotune-no-cudagraphs",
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
            grad = torch.stack([p.grad.detach() for p in params])
            dev = bucket.master.device
            lr_t = torch.scalar_tensor(group["lr"], device=dev, dtype=torch.float32)
            fn = _compiled_normuonh_batch if bucket.master.is_cuda else _normuonh_batch
            ns_dtype = _ns_dtype(bucket.master)

            if len(present) == len(bucket.params):
                nm, ns, proj, nv = fn(
                    bucket.momentum, bucket.second_moment, bucket.master, bucket.radius,
                    bucket.spectral_vector, grad, lr_t,
                    group["momentum"], group["beta2"], group["eps"], group["ns_steps"], ns_dtype,
                )
                bucket.momentum.copy_(nm)
                bucket.second_moment.copy_(ns)
                bucket.spectral_vector.copy_(nv)
                bucket.master.copy_(proj)
            else:
                idx = torch.tensor(present, device=dev, dtype=torch.long)
                nm, ns, proj, nv = fn(
                    bucket.momentum.index_select(0, idx),
                    bucket.second_moment.index_select(0, idx),
                    bucket.master.index_select(0, idx),
                    bucket.radius.index_select(0, idx),
                    bucket.spectral_vector.index_select(0, idx),
                    grad, lr_t,
                    group["momentum"], group["beta2"], group["eps"], group["ns_steps"], ns_dtype,
                )
                bucket.momentum.index_copy_(0, idx, nm)
                bucket.second_moment.index_copy_(0, idx, ns)
                bucket.spectral_vector.index_copy_(0, idx, nv)
                bucket.master.index_copy_(0, idx, proj)
            for p, m in zip(params, proj.unbind(0)):
                p.data.copy_(m)
        return loss


class NAdam(torch.optim.Optimizer):
    """Constant-momentum Nesterov Adam for gains and biases (pretrain-experiment form)."""

    def __init__(
        self,
        params,
        *,
        lr: float = 3e-2,
        momentum: float = 0.95,
        beta2: float = 0.95,
        eps: float = 1e-8,
    ):
        super().__init__(params, {"lr": lr, "momentum": momentum, "beta2": beta2, "eps": eps})

    @torch.no_grad()
    def materialize(self) -> None:
        for group in self.param_groups:
            for p in group["params"]:
                st = self.state[p]
                if not st:
                    st["step"] = 0
                    st["exp_avg"] = torch.zeros_like(p, dtype=torch.float32)
                    st["exp_avg_sq"] = torch.zeros_like(p, dtype=torch.float32)

    @torch.no_grad()
    def step(self, closure=None):
        loss = None if closure is None else closure()
        self.materialize()
        for group in self.param_groups:
            mom, beta2, lr, eps = group["momentum"], group["beta2"], group["lr"], group["eps"]
            for p in group["params"]:
                if p.grad is None:
                    continue
                st = self.state[p]
                st["step"] += 1
                t = st["step"]
                g = p.grad.detach().float()
                m, v = st["exp_avg"], st["exp_avg_sq"]
                m.lerp_(g, 1.0 - mom)
                v.mul_(beta2).addcmul_(g, g, value=1.0 - beta2)
                denom = (v / (1.0 - beta2 ** t)).sqrt().add_(eps)
                step_vec = (
                    (1.0 - mom) / (1.0 - mom ** t) * g
                    + mom / (1.0 - mom ** (t + 1)) * m
                ) / denom
                p.data.copy_(p.data.float() - lr * step_vec)
        return loss


def build_optimizers(dga_layers: dict[int, torch.nn.Module], *, lr: float = 3e-2) -> list[torch.optim.Optimizer]:
    """Build the authoritative NorMuonH + NAdam stack (call before casting working weights to BF16)."""
    matrices = []
    gains = []
    for l in sorted(dga_layers):
        mod = dga_layers[l]
        matrices.extend([mod.q_proj, mod.k_proj])
        gains.append(mod.q_gain)
        if mod.q_bias is not None:
            gains.append(mod.q_bias)

    opt_m = NorMuonH([{"params": matrices, "lr": lr, "base_lr": lr}], lr=lr)
    opt_g = NAdam([{"params": gains, "lr": lr, "base_lr": lr}], lr=lr)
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
