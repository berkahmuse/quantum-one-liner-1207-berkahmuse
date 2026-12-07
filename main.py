#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry: Schrödinger's cat, texting back."""

from pathlib import Path

LINE = (
    "Schrödinger's cat finally texted back: 'Alive, dead, and leaving you "
    "on read until somebody opens this box.'"
)
assert 1 <= len(LINE) <= 280 and LINE.strip()


def emit() -> int:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    return target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    emit()
