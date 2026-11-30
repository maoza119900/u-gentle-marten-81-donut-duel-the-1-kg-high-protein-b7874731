# Donut Duel: The 1 kg High-Protein Recipe

A deterministic, stdlib-only Python program that writes one donut recipe
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

The recipe is built on exactly 1 kg of high-protein flour, with baker's
percentages milk 56%, sugar 12%, instant yeast 1%, salt 2%, eggs 10% and
butter 10%. It gives timed steps (mix, rest, knead, proof, fry at 175 C),
two toppings (vanilla glaze and cinnamon sugar) and three fail-proof tips:
not greasy, rise fully, stay soft.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/donut-out python3 main.py
cat /tmp/donut-out/entry.txt
```

The output is a single UTF-8 text file of 1-1000 characters, byte-identical
on every run.
