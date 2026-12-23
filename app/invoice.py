"""Invoice helper that depends on positional subtract(gross, fee)."""
from __future__ import annotations
from app.calc import subtract


def net_balance(gross: int, fee: int) -> int:
    return subtract(gross, fee)
