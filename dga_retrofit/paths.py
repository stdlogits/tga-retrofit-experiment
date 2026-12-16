"""Project paths and model/run directory helpers."""

from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(os.environ.get("DGA_RETROFIT_DATA", ROOT / "data"))
CACHE = DATA / "cache"
ICA_DIR = DATA / "ica"
SUMMARY = DATA / "summary"
RUNS = ROOT / "runs"
LOGS = ROOT / "logs"


def model_stem(model_id: str) -> str:
    """Canonical filesystem slug for a Hugging Face model ID."""
    return model_id.split("/")[-1].lower()


def cache_dir(model_id: str, seq_len: int) -> Path:
    return CACHE / f"{model_stem(model_id)}_T{seq_len}"


def ica_path(model_id: str, seq_len: int, key_space: str = "post_norm") -> Path:
    suffix = "" if key_space == "post_norm" else f"_{key_space}"
    return ICA_DIR / f"{model_stem(model_id)}_T{seq_len}{suffix}.pt"


def run_dir(model_id: str, name: str) -> Path:
    safe = name.replace(" ", "_").replace("/", "_")
    return RUNS / model_stem(model_id) / safe
