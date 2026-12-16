"""dga-retrofit-experiment: retrofitting Doubly Gated Attention (NoPE + pre-norm key SiLU)
into pretrained transformers via ICA rotation, local distillation, and lens interpretation.
"""

from .paths import CACHE, DATA, LOGS, ROOT, RUNS, SUMMARY

__all__ = ["CACHE", "DATA", "LOGS", "ROOT", "RUNS", "SUMMARY"]
