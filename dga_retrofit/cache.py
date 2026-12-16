"""Reusable BF16 teacher layer-input cache for fast ICA fitting and local distillation.

Runs the frozen pretrained model **once** in large batches over ``n_calib + n_train`` DCLM documents
and writes:

- ``meta.json``: model ID, layer specs, document split indices, sequence length, dtype;
- ``docs.pt``: token IDs ``[N_total, T]`` (int32);
- ``rope.pt``: shared ``position_embeddings`` ``(cos, sin)`` per layer (only ``[1, T, rd]``);
- ``eval_logits.pt``: frozen teacher log-probabilities on the held-out eval split (optional, so
  end-to-end eval never needs to rerun the teacher);
- ``x_L<layer>.bin``: raw memmapped ``[N_total, T, D]`` BF16/FP16/FP32 residual inputs entering each
  target attention layer.

Because local distillation trains each attention layer against the frozen teacher's residual stream
and attention probabilities independently of all other layers, caching ``x`` decouples training from
running the full 2B+ teacher model every step — turning 1000 local steps from ~15 minutes into
seconds and making every subsequent experiment (thresholds, bases, optimizers, schedules) reuse the
same cache.
"""

from __future__ import annotations

import json
import time
from dataclasses import asdict
from pathlib import Path

import numpy as np
import torch
from torch import Tensor

from .adapter import AttnSpec, ModelAdapter, default_device, parse_dtype
from .paths import cache_dir

# DCLM corpus split defaults matching qk-basis:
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


def _open_memmap_storage(path: Path, shape: tuple[int, ...], dtype: torch.dtype, write: bool = False) -> np.memmap:
    """Open a raw binary memmap backed by uint16 (for bf16/fp16) or float32."""
    np_dt = np.float32 if dtype == torch.float32 else np.uint16
    mode = "w+" if write else "r"
    return np.memmap(path, dtype=np_dt, mode=mode, shape=shape)


def _tensor_from_mm(mm_slice: np.ndarray, dtype: torch.dtype) -> Tensor:
    """Zero-copy view (or contiguous copy) of a uint16/float32 numpy slice as a PyTorch tensor."""
    arr = np.ascontiguousarray(mm_slice)
    if dtype == torch.float32:
        return torch.from_numpy(arr)
    return torch.from_numpy(arr).view(dtype)


def _write_tensor_to_mm(mm: np.memmap, start: int, end: int, tensor: Tensor) -> None:
    cpu = tensor.detach().cpu().contiguous()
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
            raise FileNotFoundError(f"No teacher cache found at {self.dir} (run `dga-retrofit cache` first)")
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
            l: _open_memmap_storage(self.dir / f"x_L{l}.bin", (self.n_total, self.seq_len, self.d_model), self.dtype, write=False)
            for l in self.att_layers
        }
        self.teacher_weights: dict[int, dict[str, Tensor | None]] = torch.load(
            self.dir / "teacher_qk.pt", weights_only=False
        )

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
            if device.type == "cuda":
                t = t.pin_memory().to(device, non_blocking=True)
            else:
                t = t.to(device)
        return t

    def load_x_all_layers(
        self,
        indices: list[int] | slice,
        device: torch.device,
        layers: list[int] | None = None,
    ) -> dict[int, Tensor]:
        target = self.att_layers if layers is None else layers
        return {l: self.load_x(l, indices, device=device) for l in target}

    def rope_on(self, layer: int, device: torch.device) -> tuple[Tensor | None, Tensor | None]:
        cos, sin = self.rope[layer]
        return (None if cos is None else cos.to(device), None if sin is None else sin.to(device))


def build_cache(
    model_id: str,
    *,
    n_calib: int = DEFAULT_N_CALIB,
    n_train: int = DEFAULT_N_TRAIN,
    seq_len: int = DEFAULT_SEQ_LEN,
    skip: int = DEFAULT_SKIP,
    batch_size: int = 8,
    dtype_name: str = "auto",
    device_name: str | None = None,
    layers: list[int] | None = None,
    corpus_name: str = "act-dclm.jsonl",
    overwrite: bool = False,
    log=print,
) -> Path:
    """Run the frozen teacher model once and populate ``data/cache/<model>_T<seq_len>/``."""
    from neuron_lens.corpus import lens_docs
    from neuron_lens.paths import CORPUS_DIR
    from transformers import AutoModelForCausalLM, AutoTokenizer

    device = torch.device(device_name) if device_name else default_device()
    dtype = parse_dtype(dtype_name, device)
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
        f"({n_total} docs x {seq_len} x {d_model}, {gb_total:.2f} GB in {_DTYPE_NAME[dtype]}) ..."
    )

    mmaps = {
        l: _open_memmap_storage(out / f"x_L{l}.bin", (n_total, seq_len, d_model), dtype, write=True)
        for l in adapter.att_layers
    }
    rope_saved: dict[int, tuple[Tensor | None, Tensor | None]] = {}
    cursor = [0, 0]

    def _on_input(layer: int, x: Tensor, pe) -> None:
        s, e = cursor
        _write_tensor_to_mm(mmaps[layer], s, e, x.to(dtype))
        if layer not in rope_saved:
            if pe is None:
                rope_saved[layer] = (None, None)
            else:
                cos, sin = pe
                rd = adapter.specs[layer].rotary_dim
                if rd == 0:
                    rope_saved[layer] = (None, None)
                else:
                    # Keep [1, T, rd] in FP32 so teacher RoPE is exact across any batch size
                    c = cos[:1, :, :rd].detach().float().cpu().clone()
                    sn = sin[:1, :, :rd].detach().float().cpu().clone()
                    rope_saved[layer] = (c, sn)

    t_pass = time.time()
    with adapter.capture_inputs(_on_input), torch.no_grad():
        for start in range(0, n_total, batch_size):
            end = min(n_total, start + batch_size)
            cursor[0], cursor[1] = start, end
            ids = docs[start:end].to(device=device, dtype=torch.long)
            lm(input_ids=ids, use_cache=False)
            if start == 0 or end == n_total or (start // batch_size) % 32 == 0:
                dt = max(time.time() - t_pass, 1e-6)
                log(f"  cached {end}/{n_total} docs ({end / dt:.1f} docs/s, {dt:.1f}s)")

    for mm in mmaps.values():
        mm.flush()

    teacher_qk = {l: adapter.extract_teacher_qk(l) for l in adapter.att_layers}
    torch.save(docs, out / "docs.pt")
    torch.save(rope_saved, out / "rope.pt")
    torch.save(teacher_qk, out / "teacher_qk.pt")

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
