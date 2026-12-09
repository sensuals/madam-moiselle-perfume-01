# SPDX-License-Identifier: MIT
"""Madam Moiselle inspired-by DIY perfume recipe (v0 placeholder).

Writes one deterministic recipe text to /output/entry.txt.
The coordinator will revise ENTRY with the locked candidate before submit.
Standard library only; no network.
"""
import os

ENTRY = (
    "Madam Moiselle inspired-by: in 30ml alcohol mix "
    "orange/mandarin/bergamot/orange blossom 6/5/4/3 drops; "
    "Turkish rose/jasmine/ylang ylang/mimosa 6/4/2/2; "
    "patchouli/white musk/vanilla/vetiver/tonka/opoponax 3/4/3/1/2/1. "
    "Macerate 14d dark. Patch test; avoid flame, eyes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
