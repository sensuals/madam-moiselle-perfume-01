# SPDX-License-Identifier: MIT
"""Madam Moiselle inspired-by DIY perfume recipe.

Writes one deterministic recipe text to /output/entry.txt: an original
inspired-by recreation from the public notes, integer drops per note
in mixing order (base, then heart, sealed seven days; top last into
96% ethanol to 10ml at 18%, sealed dark two weeks, shaken daily),
heart-led with rose dominant and patchouli restrained, with patch-test
and eyes / broken skin / flame / sun safety notes. Standard library
only; no network.
"""
import os

ENTRY = (
    "Madam Moiselle inspired-by drops—B:patchouli2 white musk3 "
    "vanilla2 vetiver1 tonka1 opoponax1;H:Turkish rose7 jasmine5 "
    "ylang ylang3 mimosa3;seal 7d.T:orange3 mandarin2 bergamot2 "
    "orange blossom1+96%ethanol to10ml(18%);seal dark 2wk,shake/day."
    "Patch-test;no eyes/broken skin/flame/sun"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
