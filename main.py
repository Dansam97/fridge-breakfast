"""Fridge Raid Breakfast entry.

Writes one complete 10-minute high-protein student breakfast recipe to
the output entry file. Python 3, standard library only, deterministic.
"""

import os

ENTRY_TEXT = """The Fridge-Raid Oat & Egg Skillet
Serves 1 - about 28 g protein, 10 minutes, one pan.
Ingredients: 2 eggs; 40 g rolled oats (about 1/2 cup); 80 g frozen peas or mixed veg (a big handful); 100 g plain yogurt (4 tbsp); 1 tsp oil; 1/2 tsp salt; black pepper; a pinch of chilli flakes, if you have them.
Steps:
1. Heat a dry frying pan on medium. Add the oats and toast, stirring, for 1 minute until they smell nutty.
2. Add the oil, frozen veg and 120 ml water. Simmer 2 minutes, stirring, until the oats are soft and the veg is hot.
3. Beat the eggs with the salt in a mug. Push the oats to one side of the pan, pour in the eggs and scramble gently for 1-2 minutes, then fold everything together so the egg coats the oats like fried rice. Take the pan off the heat while the egg still looks slightly soft; it sets in the leftover heat.
4. Tip onto a plate, spoon the yogurt over the top and finish with black pepper and chilli flakes. Eat it straight from the pan and save the washing up."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
