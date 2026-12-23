"""JAM-AGY v3 dual-factory parity helper: bounded integer exponentiation."""
from __future__ import annotations


def safe_power(base: int, exponent: int) -> int:
    if exponent < 0:
        raise ValueError("exponent must be non-negative")
    return base ** exponent
