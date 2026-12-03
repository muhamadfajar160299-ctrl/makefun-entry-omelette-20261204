"""One Pan, One Perfect Omelette.

Writes a single complete omelette recipe to entry.txt.
Gate: UTF-8 text, 1 to 1000 characters, not only whitespace.
"""

import os

ENTRY = """ONE PAN, ONE PERFECT OMELETTE

You need: 3 large eggs, 1 tbsp butter, 2 tbsp grated Gruyere, 1 tbsp chopped chives, 1/4 tsp salt, a pinch of pepper, 1 tsp cold water.

1. Whisk the eggs with the salt, pepper and water for 20 seconds, until just blended.
2. Melt the butter in a 20 cm non-stick pan over medium heat, about 1 minute, until foaming. Swirl to coat.
3. Pour in the eggs. Stir gently for 20 seconds, pulling the edges to the centre, then leave 30 seconds on medium-low to set.
4. Scatter the cheese and chives over one half. After 20 seconds, fold, slide onto a warm plate and serve at once.

VARIATIONS
- Mushroom & thyme: fry 4 sliced mushrooms in the butter for 2 minutes first.
- Smoked salmon & dill: swap the cheese for 30 g smoked salmon ribbons and dill.

TIPS
- Never go above medium heat: high heat makes eggs rubbery.
- Take it off 10 seconds before it looks done; the eggs finish on the plate.
- Warm the plate so the omelette stays golden and soft, never stiff.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1..1000"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
