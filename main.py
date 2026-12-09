#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Deterministic: no network, no input, no randomness, no extra dependencies.
Writes the single entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it.
"""

import os

ENTRY = (
    "My orange tabby steals one sock a night, drags it to the bathtub, "
    "guards the pile like a dragon, then naps across my keyboard mid-sentence."
)


def build_entry():
    """Return the single entry line (1-200 chars, hard gate)."""
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(
            "entry must be 1-200 characters, got %d" % len(ENTRY)
        )
    return ENTRY


def main():
    entry = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
