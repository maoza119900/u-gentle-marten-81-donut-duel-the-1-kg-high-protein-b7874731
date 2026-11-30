#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one deterministic recipe text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only, no clock, no randomness,
no network, no file reads. Rebuilt from the SPEC text alone.
"""

import os

RECIPE = """Donut Duel: 1 kg High-Protein Donuts

Dough (makes about 24): high-protein flour 1000 g, milk 560 ml, sugar 120 g, instant yeast 10 g, salt 20 g, eggs 100 g (2 large), butter 100 g.

1. Mix flour, milk, sugar, yeast, eggs and salt; rest 10 min so the strong flour hydrates.
2. Knead 8 min, work in the soft butter, knead 8 min more until windowpane; dough 26 C.
3. Bulk proof 60-75 min at 26 C until doubled in size.
4. Roll 1.5 cm thick, cut rings, rest 10 min, proof 30 min until puffy.
5. Fry at 175 C, 90 sec per side, until golden; drain on a rack.

Toppings: vanilla glaze - icing sugar, milk and vanilla, dipped while warm; cinnamon sugar - sugar tossed with cinnamon, rolled while warm.

Tips: not greasy - keep the oil at 170-175 C; below 165 C donuts soak up fat. Rise fully - float-test a pinch of dough; if it floats, it is ready to fry. Stay soft - eat the same day or keep airtight; microwave 10 sec to revive.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR is a directory; tolerate a full file path too.
    if out_dir.endswith(".txt"):
        path = out_dir
        directory = os.path.dirname(path) or "."
    else:
        directory = out_dir
        path = os.path.join(directory, "entry.txt")
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
