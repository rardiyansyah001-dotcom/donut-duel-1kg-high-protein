#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe (v2).

Writes one complete donut recipe for 1 kg of high-protein flour to
entry.txt. Python standard library only; deterministic; no network,
no clock, no randomness.
"""

import os

RECIPE = """Cloud-Crumb Donuts — 1 kg High-Protein Flour

DOUGH: 1000 g high-protein flour, 12 g instant yeast, 120 g sugar, 15 g salt, 4 eggs, 480 ml milk, 100 g butter.

1. Stir flour and milk (35°C); rest 20 min — an autolyse for strong flour.
2. Add yeast, sugar, salt, eggs; knead 8–10 min. Work in butter 3 min; stretch thin, see-through, not torn (windowpane).
3. Cover; rise 60–90 min at 28°C until doubled, or chill overnight. Roll 1.5 cm; cut 26 rings, 8 cm, 3 cm holes.
4. Rise 30–40 min until puffy. Fry in 5 cm oil, 170–175°C, 60–90 s/side, 3–4 at a time, until golden; drain on a rack. Airy crumb, honeyed aroma, crisp shell, never greasy.

GLAZES: Brown-butter vanilla — 100 g butter, browned, 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla. Espresso chocolate — melt 120 g dark chocolate, 60 ml cream, 1 tsp instant coffee.

TIPS: 1) Hold oil 170–175°C: a bread cube turns golden in 30 s; cooler is greasy. 2) Fry puffy and springy: too soon dense, too late falls. 3) Cool 5 min; glaze warm.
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
