"""Tiny deterministic math module for live GEK V4 PR-1..PR-7 verification."""
from __future__ import annotations


def add(a: int, b: int) -> int:
    return a + b


def multiply(a: int, b: int) -> int:
    return a * b


def subtract(*, a: int, b: int) -> int:
    return a - b
