#!/usr/bin/env python3
"""Fridge Raid Breakfast: writes one 10-minute, high-protein student
recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The recipe is a single fixed text: deterministic, no network, no clock,
no randomness. The gate allows 1-1000 UTF-8 characters.
"""

import os

RECIPE = """Golden Fridge-Raid Oat Fritters
One pan, 10 minutes, ~38g protein. Crispy outside, melty inside, no blender, no oven.

Ingredients (1 serving):
- 2 eggs
- 40g rolled oats
- 30g grated cheddar (any hard cheese works)
- 100g Greek yogurt
- 60g frozen peas (or sweetcorn)
- 1 slice bread, 1 tsp oil, pinch of salt, a grind of black pepper, pinch of chilli flakes

Steps:
1. Whisk the eggs, oats, cheddar, peas, salt and pepper in a bowl; rest 2 minutes so the oats soften.
2. Heat the oil in a pan on medium-high. Spoon in two fritters and flatten them.
3. Fry 3 minutes until golden and set underneath, then flip and fry 2 more minutes.
4. Toast the bread in the same pan while the fritters finish.
5. Serve the fritters on the toast with a big spoonful of yogurt and chilli flakes on top.

Protein: ~38g per serving (eggs 12g, yogurt 10g, cheddar 7g, oats 5g, bread 4g). Cost about $1.50, all from a basic fridge.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
