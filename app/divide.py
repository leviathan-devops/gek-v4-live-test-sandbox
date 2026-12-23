"""AO/OMP local worktree parity helper: safe integer division."""
from __future__ import annotations


def safe_divide(numerator: int, denominator: int) -> float:
    if denominator == 0:
        raise ValueError("denominator must be non-zero")
    return numerator / denominator
