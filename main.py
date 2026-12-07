#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry: Schrödinger's cat, texting back."""

import os

LINE = "Schrödinger's cat sent me a text: 'Alive, dead, or just ignoring you? Open the box and find out.'"


def emit() -> int:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        return fh.write(LINE)


if __name__ == "__main__":
    emit()
