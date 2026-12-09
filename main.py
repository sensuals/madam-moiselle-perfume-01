# SPDX-License-Identifier: MIT
"""Madam Moiselle inspired-by DIY perfume recipe.

Writes one deterministic recipe text to /output/entry.txt: an original
inspired-by recreation from the public notes, with integer drops per
note (heart-led, rose-dominant, patchouli restrained), perfumer
alcohol to 10ml, three weeks of dark maceration with daily shaking,
and patch-test / eyes / fire safety notes. Standard library only;
no network.
"""
import os

ENTRY = (
    "Madam Moiselle inspired-by drops: orange 3,mandarin 2,bergamot 2,"
    "orange blossom 1; Turkish rose 7,jasmine 5,ylang ylang 3,mimosa 3; "
    "patchouli 2,white musk 3,vanilla 2,vetiver 1,tonka 1,opoponax 1. "
    "Perfumer alcohol to 10ml;macerate 3w dark,shake daily. "
    "Patch test; avoid eyes/fire."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
