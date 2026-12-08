#!/usr/bin/env python3
"""One-Line Memecoin Pitch — entry program.

Writes exactly one 150-character pitch to /output/entry.txt, with no
trailing newline, so the sealed gate counts exactly 150 characters
(1-160 allowed). Fully deterministic: no clock, no randomness, no I/O
besides the single output write.
"""

import os
import sys

ENTRY = (
    "PlantWateringCoin pays 12 tokens per fern watered on time, "
    "verified by 2,048 very judgmental succulents, "
    "and the fern you forgot is now your landlord."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
