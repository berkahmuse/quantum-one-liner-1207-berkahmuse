#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry: Schrödinger's cat, texting back."""

import os

LINE = (
    "Schrödinger's cat finally texted back: 'Alive, dead, and leaving you "
    "on read until somebody opens this box.'"
)
assert 1 <= len(LINE) <= 280 and LINE.strip()


def emit() -> int:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        return fh.write(LINE)


if __name__ == "__main__":
    emit()
