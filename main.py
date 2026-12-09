# SPDX-License-Identifier: MIT
"""Madam Moiselle inspired-by DIY perfume recipe.

Writes one deterministic recipe text to /output/entry.txt: an original
inspired recreation from the public notes as oil percentages (top
citrus, heart Turkish rose-led, base patchouli-forward), 2ml oils in
8ml 96% alcohol for a 10ml perfume, macerated dark four weeks with
shaking and chill-filtering, with 24h patch-test, flammable, eyes,
broken-skin and never-neat safety notes. Standard library only; no network.
"""
import os

ENTRY = (
    "Madam Moiselle 10ml: 2ml oils+8ml 96% alcohol. "
    "%:orange12 mandarin8 FCF bergamot6 orange blossom4;"
    "Turkish rose18 jasmine10 ylang ylang8 mimosa6;"
    "patchouli12 white musk7 vanilla4 vetiver2 tonka2 opoponax1. "
    "Dark 4wk, shake, chill-filter. "
    "Patch-test24h;flammable; no eyes/broken/neat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
