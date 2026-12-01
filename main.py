#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe (v3).

Tangzhong method: a pre-cooked flour-milk paste gelatinises the starch,
so the crumb stays cloud-soft for hours and the strong flour hydrates
fully. Writes one complete donut recipe for 1 kg of high-protein flour
to entry.txt. Python standard library only; deterministic; no network,
no clock, no randomness.
"""

import os

RECIPE = """Tangzhong Cloud Donuts — 1 kg High-Protein Flour

TANGZHONG: Whisk 100 g flour with 400 ml milk; cook 2–3 min at 65°C until thick; cool 15 min.

DOUGH: 900 g high-protein flour, 12 g instant yeast, 110 g sugar, 15 g salt, 4 eggs, 80 ml milk, 100 g butter.

1. Mix tangzhong, flour, yeast, sugar, salt, eggs, milk; knead 8–10 min. Work in butter 3 min, see-through, not torn.
2. Cover; rise 60–90 min at 28°C until doubled, or chill overnight, then warm 30 min. Roll 1.5 cm; cut 24 rings, 8 cm, 3 cm holes.
3. Rise 30–40 min until puffy. Fry in 5 cm oil, 170–175°C, 60–90 s/side, 3–4 at a time, until golden. Pillowy, honeyed, crisp, never greasy.

GLAZES: Maple vanilla — 150 g icing sugar, 3 tbsp milk, 2 tbsp maple, 1 tsp vanilla. Cinnamon sugar — 100 g sugar, 2 tsp cinnamon; toss warm.

TIPS: 1) Cook tangzhong thick, never runny: it keeps the crumb soft for hours. 2) Hold oil 170–175°C: bread cube golden in 30 s; cooler is greasy. 3) Fry puffy and springy: too soon dense, too late falls.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
