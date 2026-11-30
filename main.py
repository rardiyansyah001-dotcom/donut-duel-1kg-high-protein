#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
entry.txt. Python standard library only; deterministic; no network,
no clock, no randomness.
"""

import os

RECIPE = """Cloud-Soft Donuts — 1 kg High-Protein Flour (24 rings)

DOUGH: 1000 g high-protein flour, 12 g instant yeast, 120 g sugar, 15 g salt, 4 eggs, 480 ml warm milk, 80 g soft butter.

1. Mix flour, yeast, sugar, salt. Add eggs and milk (35°C); knead 10–12 min until smooth and elastic. Rest 10 min to relax gluten.
2. Knead in butter until glossy, 3 min. Cover; proof 60–90 min at 28°C until doubled.
3. Roll 1.5 cm thick, cut 24 rings. Proof 30–45 min until puffy.
4. Fry at 170–175°C, 60–90 s a side until golden, 3–4 at a time. Drain on a rack. Pillowy inside, crisp outside — never greasy.

GLAZES: Vanilla — 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla. Chocolate — 120 g dark chocolate, 60 ml cream, 1 tbsp butter, melted. Dip warm.

TIPS: 1) Hold oil at 170–175°C — too cool is greasy, too hot leaves raw centres; a spoon bubbles. 2) Do not over-proof the shaped rings or they collapse in the oil. 3) Cool 5 min, glaze warm to set; fry small batches so the oil stays hot.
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
