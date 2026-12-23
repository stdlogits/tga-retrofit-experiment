"""Canonical Split Triply Gated Attention (sTGA, condition DB) retrofitting built on neuron-lens."""

from __future__ import annotations

import os

os.environ.setdefault("TRITON_DEFAULT_FP_FUSION", "1")

from .paths import CACHE, DATA, ROOT, RUNS, SUMMARY

__all__ = ["CACHE", "DATA", "ROOT", "RUNS", "SUMMARY"]
