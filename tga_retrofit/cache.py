"""Reusable BF16 teacher layer-input cache for fast ICA fitting and local distillation.

Runs the frozen pretrained decoder stack **once** (skipping ``lm_head``) in large batches over
``n_calib + n_train`` DCLM documents and writes:

- ``meta.json``: model ID, layer specs, document split indices, sequence length, dtype;
- ``docs.pt``: token IDs ``[N_total, T]`` (int32);
- ``rope.pt``: shared ``position_embeddings`` ``(cos, sin)`` per layer (only ``[1, T, rd]``);
- ``teacher_qk.pt``: extracted FP32 teacher ``Wq``/``Wk`` weights, biases, and Q/K norm gains;
- ``teacher_vo.pt``: extracted FP32 frozen ``Wv``/``v_norm``/output-gate/``Wo`` weights for gated-output MSE distillation;
- ``x_L<layer>.bin``: raw memmapped ``[N_total, T, D]`` BF16 (or FP32 on CPU) residual inputs
  entering each target attention layer.

CUDA optimizations (4090 / H100):
- Runs ``adapter.stack`` directly without ``lm_head`` (eliminates the huge vocab projection and
  multi-GB logit tensor on 150k–250k vocab models).
- Overlaps GPU forward passes with background memmap writes.
- Exposes ``load_train_layer_to_gpu`` (chunked pinned DMA at full PCIe bandwidth) and
  ``PinnedBatchPrefetcher`` (zero-alloc double-buffered pinned host staging + async CUDA copy stream)
  for Stage 3 distillation.
"""

from __future__ import annotations

import json
import time
from concurrent.futures import Future, ThreadPoolExecutor
from dataclasses import asdict
from pathlib import Path
from typing import Self

import numpy as np
import torch
from torch import Tensor

from .adapter import (
    AttnSpec,
    ModelAdapter,
    configure_cuda,
    default_device,
    default_dtype,
)
from .paths import cache_dir

# DCLM corpus split defaults:
# - first N_CALIB docs: even -> ICA & calibration fit; odd -> held-out eval
# - next N_TRAIN docs: local distillation training stream
DEFAULT_SEQ_LEN = 512
DEFAULT_SKIP = 16
DEFAULT_N_CALIB = 128
DEFAULT_N_TRAIN = 4096
DEFAULT_N_EVAL_E2E = 32
DEFAULT_N_EVAL_LAYER = 16

_DTYPE_BYTES = {torch.bfloat16: 2, torch.float16: 2, torch.float32: 4}
_DTYPE_NAME = {torch.bfloat16: "bfloat16", torch.float16: "float16", torch.float32: "float32"}
_NAME_DTYPE = {v: k for k, v in _DTYPE_NAME.items()}


def _np_storage_dtype(dtype: torch.dtype):
    return np.float32 if dtype == torch.float32 else np.uint16


def _open_memmap_storage(path: Path, shape: tuple[int, ...], dtype: torch.dtype, write: bool = False) -> np.memmap:
    """Open a raw binary memmap backed by uint16 (for bf16/fp16) or float32."""
    mode = "w+" if write else "r"
    return np.memmap(path, dtype=_np_storage_dtype(dtype), mode=mode, shape=shape)


def _tensor_from_mm(mm_slice: np.ndarray, dtype: torch.dtype) -> Tensor:
    """Zero-copy view (or contiguous copy) of a uint16/float32 numpy slice as a PyTorch tensor."""
    arr = np.ascontiguousarray(mm_slice)
    if dtype == torch.float32:
        return torch.from_numpy(arr)
    return torch.from_numpy(arr).view(dtype)


def _write_cpu_tensor_to_mm(mm: np.memmap, start: int, end: int, cpu: Tensor) -> None:
    if cpu.dtype == torch.float32:
        mm[start:end] = cpu.numpy()
    else:
        mm[start:end] = cpu.view(torch.uint16).numpy()


class TeacherCache:
    """Read-only handle over a built teacher layer-input cache."""

    def __init__(self, directory: Path):
        self.dir = Path(directory)
        meta_path = self.dir / "meta.json"
        if not meta_path.exists():
            raise FileNotFoundError(f"No teacher cache found at {self.dir} (run `tga-retrofit cache` first)")
        self.meta = json.loads(meta_path.read_text())
        self.model_id: str = self.meta["model_id"]
        self.seq_len: int = self.meta["seq_len"]
        self.skip: int = self.meta["skip"]
        self.n_calib: int = self.meta["n_calib"]
        self.n_train: int = self.meta["n_train"]
        self.n_total: int = self.n_calib + self.n_train
        self.dtype: torch.dtype = _NAME_DTYPE[self.meta["dtype"]]
        self.d_model: int = self.meta["d_model"]
        self.att_layers: list[int] = list(self.meta["att_layers"])
        self.specs: dict[int, AttnSpec] = {
            int(k): AttnSpec(**v) for k, v in self.meta["specs"].items()
        }
        self.docs: Tensor = torch.load(self.dir / "docs.pt", weights_only=True)
        self.rope: dict[int, tuple[Tensor | None, Tensor | None]] = torch.load(
            self.dir / "rope.pt", weights_only=False
        )
        self._mmaps: dict[int, np.memmap] = {
            l: _open_memmap_storage(
                self.dir / f"x_L{l}.bin", (self.n_total, self.seq_len, self.d_model), self.dtype, write=False
            )
            for l in self.att_layers
        }
        self.teacher_weights: dict[int, dict[str, Tensor | None]] = torch.load(
            self.dir / "teacher_qk.pt", weights_only=False
        )
        vo_path = self.dir / "teacher_vo.pt"
        self.teacher_vo: dict[int, dict[str, Tensor | float | bool | None]] | None = (
            torch.load(vo_path, weights_only=False) if vo_path.exists() else None
        )

    def ensure_teacher_vo(self, adapter: ModelAdapter | None = None, log=print) -> dict[int, dict[str, Tensor | float | bool | None]]:
        """Return cached frozen V/gate/O weights, extracting and saving ``teacher_vo.pt`` once if absent."""
        if self.teacher_vo is not None:
            return self.teacher_vo
        vo_path = self.dir / "teacher_vo.pt"
        if adapter is not None:
            vo = {l: adapter.extract_teacher_vo(l) for l in self.att_layers}
        else:
            import gc

            from transformers import AutoModelForCausalLM

            log(f"  extracting frozen V/gate/O weights into {vo_path} ...")
            lm = AutoModelForCausalLM.from_pretrained(self.model_id, dtype=torch.bfloat16).eval().requires_grad_(False)
            ad = ModelAdapter(self.model_id, lm, layers=self.att_layers)
            vo = {l: ad.extract_teacher_vo(l) for l in self.att_layers}
            del ad, lm
            gc.collect()
        torch.save(vo, vo_path)
        self.teacher_vo = vo
        return vo

    @property
    def train_layer_bytes(self) -> int:
        """Bytes required to hold one attention layer's full training slice in memory."""
        return self.n_train * self.seq_len * self.d_model * _DTYPE_BYTES[self.dtype]

    @property
    def calib_fit_indices(self) -> list[int]:
        """Even indices of the calibration block (used for ICA fitting and init calibration)."""
        return list(range(0, self.n_calib, 2))

    @property
    def eval_indices(self) -> list[int]:
        """Odd indices of the calibration block (held-out eval, never seen by ICA or training)."""
        return list(range(1, self.n_calib, 2))

    @property
    def train_indices(self) -> list[int]:
        """Training document indices after the calibration/eval block."""
        return list(range(self.n_calib, self.n_total))

    def load_x(self, layer: int, indices: list[int] | slice, device: torch.device | None = None) -> Tensor:
        """Load cached layer input ``x`` ``[B, T, D]`` for ``indices``."""
        t = _tensor_from_mm(self._mmaps[layer][indices], self.dtype)
        if device is not None:
            t = t.to(device, non_blocking=device.type == "cuda")
        return t

    def load_train_layer_to_gpu(
        self, layer: int, device: torch.device, *, chunk_docs: int = 256
    ) -> Tensor:
        """Sequentially stream one layer's full training slice into VRAM using double-buffered pinned DMA."""
        mm = self._mmaps[layer]
        gpu = torch.empty((self.n_train, self.seq_len, self.d_model), device=device, dtype=self.dtype)
        c_docs = min(chunk_docs, self.n_train)
        raw_dt = torch.float32 if self.dtype == torch.float32 else torch.uint16
        slots = []
        for _ in range(2):
            raw = torch.empty((c_docs, self.seq_len, self.d_model), dtype=raw_dt, pin_memory=True)
            view = raw if self.dtype == torch.float32 else raw.view(self.dtype)
            slots.append((raw, raw.numpy(), view))
        events: list[torch.cuda.Event | None] = [None, None]
        copy_stream = torch.cuda.Stream(device=device)

        for ci, off in enumerate(range(0, self.n_train, c_docs)):
            slot_i = ci & 1
            if events[slot_i] is not None:
                events[slot_i].synchronize()
            n = min(c_docs, self.n_train - off)
            src_start = self.n_calib + off
            np.copyto(slots[slot_i][1][:n], mm[src_start : src_start + n])
            with torch.cuda.stream(copy_stream):
                gpu[off : off + n].copy_(slots[slot_i][2][:n], non_blocking=True)
                ev = torch.cuda.Event()
                ev.record(copy_stream)
                events[slot_i] = ev
        torch.cuda.current_stream(device).wait_stream(copy_stream)
        return gpu

    def rope_on(self, layer: int, device: torch.device) -> tuple[Tensor | None, Tensor | None]:
        cos, sin = self.rope[layer]
        return (None if cos is None else cos.to(device), None if sin is None else sin.to(device))


class PinnedBatchPrefetcher:
    """Zero-allocation double-buffered pinned host staging + async CUDA copy stream."""

    def __init__(
        self,
        cache: TeacherCache,
        layers: list[int],
        batch_size: int,
        device: torch.device,
    ):
        self.cache = cache
        self.layers = layers
        self.batch_size = batch_size
        self.device = device
        self.is_cuda = device.type == "cuda"
        self.dtype = cache.dtype
        self._raw_dtype = torch.float32 if self.dtype == torch.float32 else torch.uint16
        self._pool = ThreadPoolExecutor(max_workers=1)
        self._copy_stream = torch.cuda.Stream(device=device) if self.is_cuda else None

        # Two reusable staging slots (double buffering -> zero cudaHostAlloc during training)
        self._slots: list[dict[int, tuple[Tensor, np.ndarray, Tensor]]] = []
        for _ in range(2):
            slot: dict[int, tuple[Tensor, np.ndarray, Tensor]] = {}
            for l in layers:
                raw = torch.empty(
                    (batch_size, cache.seq_len, cache.d_model),
                    dtype=self._raw_dtype,
                    pin_memory=self.is_cuda,
                )
                view = raw if self.dtype == torch.float32 else raw.view(self.dtype)
                slot[l] = (raw, raw.numpy(), view)
            self._slots.append(slot)
        self._slot_idx = 0
        self._pending: tuple[Future, int] | None = None

    def _gather(self, slot_idx: int, batch_ids: list[int]) -> dict[int, Tensor]:
        slot = self._slots[slot_idx]
        idx_arr = np.asarray(batch_ids, dtype=np.int64)
        n = len(batch_ids)
        for l in self.layers:
            _, np_buf, _ = slot[l]
            np.take(self.cache._mmaps[l], idx_arr, axis=0, out=np_buf[:n])
        if not self.is_cuda:
            return {l: slot[l][2][:n].to(self.device) for l in self.layers}
        assert self._copy_stream is not None
        with torch.cuda.stream(self._copy_stream):
            out = {l: slot[l][2][:n].to(self.device, non_blocking=True) for l in self.layers}
            ev = torch.cuda.Event()
            ev.record(self._copy_stream)
        return out, ev

    def submit(self, batch_ids: list[int]) -> None:
        slot_idx = self._slot_idx
        self._slot_idx ^= 1
        self._pending = (self._pool.submit(self._gather, slot_idx, batch_ids), slot_idx)

    def get(self) -> dict[int, Tensor]:
        assert self._pending is not None
        fut, _ = self._pending
        self._pending = None
        res = fut.result()
        if not self.is_cuda:
            return res
        out, ev = res
        torch.cuda.current_stream(self.device).wait_event(ev)
        return out

    def close(self) -> None:
        self._pool.shutdown(wait=True)

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *exc) -> None:
        self.close()


def build_cache(
    model_id: str,
    *,
    n_calib: int = DEFAULT_N_CALIB,
    n_train: int = DEFAULT_N_TRAIN,
    seq_len: int = DEFAULT_SEQ_LEN,
    skip: int = DEFAULT_SKIP,
    batch_size: int = 32,
    device_name: str | None = None,
    layers: list[int] | None = None,
    corpus_name: str = "act-dclm.jsonl",
    overwrite: bool = False,
    log=print,
) -> Path:
    """Run the frozen teacher decoder stack once and populate ``data/cache/<model>_T<seq_len>/``."""
    from neuron_lens.data.corpus import lens_docs
    from neuron_lens.paths import CORPUS_DIR
    from transformers import AutoModelForCausalLM, AutoTokenizer

    device = torch.device(device_name) if device_name else default_device()
    configure_cuda(device)
    dtype = default_dtype(device)
    out = cache_dir(model_id, seq_len)
    n_total = n_calib + n_train

    if (out / "meta.json").exists() and not overwrite:
        existing = json.loads((out / "meta.json").read_text())
        if existing.get("n_total", 0) >= n_total and existing.get("n_calib") == n_calib:
            log(f"cache already present at {out} (n_total={existing['n_total']}); pass --overwrite to rebuild")
            return out

    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    log(f"loading tokenizer & {n_total} docs ({seq_len} tok) from {corpus_name} ...")
    tok = AutoTokenizer.from_pretrained(model_id)
    docs_list = lens_docs(CORPUS_DIR / corpus_name, tok, n_total, seq_len, seq_len, full=True)
    docs = torch.tensor(docs_list, dtype=torch.int32)
    assert docs.shape == (n_total, seq_len), f"Unexpected docs shape {docs.shape}"

    log(f"loading {model_id} in {dtype} on {device} ...")
    lm = AutoModelForCausalLM.from_pretrained(model_id, dtype=dtype).to(device).eval().requires_grad_(False)
    adapter = ModelAdapter(model_id, lm, layers=layers)
    d_model = adapter.specs[adapter.att_layers[0]].d_model
    bytes_per_layer = n_total * seq_len * d_model * _DTYPE_BYTES[dtype]
    gb_total = bytes_per_layer * len(adapter.att_layers) / (1024 ** 3)
    log(
        f"caching {len(adapter.att_layers)} attention layers {adapter.att_layers} "
        f"({n_total} docs x {seq_len} x {d_model}, {gb_total:.2f} GB in {_DTYPE_NAME[dtype]}, B={batch_size}) ..."
    )

    mmaps = {
        l: _open_memmap_storage(out / f"x_L{l}.bin", (n_total, seq_len, d_model), dtype, write=True)
        for l in adapter.att_layers
    }
    rope_saved: dict[int, tuple[Tensor | None, Tensor | None]] = {}
    batch_captured: dict[int, Tensor] = {}

    def _on_input(layer: int, x: Tensor, pe) -> None:
        # Stay on GPU inside hook (no mid-forward host sync!)
        batch_captured[layer] = x.detach().to(dtype)
        if layer not in rope_saved:
            if pe is None:
                rope_saved[layer] = (None, None)
            else:
                cos, sin = pe
                rd = adapter.specs[layer].rotary_dim
                if rd == 0:
                    rope_saved[layer] = (None, None)
                else:
                    c = cos[:1, :, :rd].detach().float().cpu().clone()
                    sn = sin[:1, :, :rd].detach().float().cpu().clone()
                    rope_saved[layer] = (c, sn)

    def _write_batch(cpu_tensors: dict[int, Tensor], start: int, end: int) -> None:
        for l, t in cpu_tensors.items():
            _write_cpu_tensor_to_mm(mmaps[l], start, end, t)

    # Prefer running the base decoder stack directly to skip lm_head & vocab logits
    use_stack = True
    t_pass = time.time()
    writer_fut: Future | None = None
    with ThreadPoolExecutor(max_workers=1) as writer, adapter.capture_inputs(_on_input), torch.inference_mode():
        for start in range(0, n_total, batch_size):
            end = min(n_total, start + batch_size)
            batch_captured.clear()
            ids = docs[start:end].to(device=device, dtype=torch.long, non_blocking=device.type == "cuda")
            if use_stack:
                try:
                    adapter.stack(input_ids=ids, use_cache=False)
                except TypeError:
                    use_stack = False
                    batch_captured.clear()
                    lm(input_ids=ids, use_cache=False)
            else:
                lm(input_ids=ids, use_cache=False)

            # Copy all captured layer tensors to CPU once per batch, then write asynchronously
            cpu_batch = {l: t.cpu().contiguous() for l, t in batch_captured.items()}
            if writer_fut is not None:
                writer_fut.result()
            writer_fut = writer.submit(_write_batch, cpu_batch, start, end)

            if start == 0 or end == n_total or (start // batch_size) % 16 == 0:
                dt = max(time.time() - t_pass, 1e-6)
                log(f"  cached {end}/{n_total} docs ({end / dt:.1f} docs/s, {dt:.1f}s)")
        if writer_fut is not None:
            writer_fut.result()

    for mm in mmaps.values():
        mm.flush()

    teacher_qk = {l: adapter.extract_teacher_qk(l) for l in adapter.att_layers}
    teacher_vo = {l: adapter.extract_teacher_vo(l) for l in adapter.att_layers}
    torch.save(docs, out / "docs.pt")
    torch.save(rope_saved, out / "rope.pt")
    torch.save(teacher_qk, out / "teacher_qk.pt")
    torch.save(teacher_vo, out / "teacher_vo.pt")

    meta = {
        "model_id": model_id,
        "seq_len": seq_len,
        "skip": skip,
        "n_calib": n_calib,
        "n_train": n_train,
        "n_total": n_total,
        "dtype": _DTYPE_NAME[dtype],
        "d_model": d_model,
        "att_layers": adapter.att_layers,
        "specs": {str(l): asdict(adapter.specs[l]) for l in adapter.att_layers},
        "corpus": corpus_name,
    }
    (out / "meta.json").write_text(json.dumps(meta, indent=2) + "\n")
    log(f"cache written to {out} in {time.time() - t0:.1f}s")
    return out
