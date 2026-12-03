#!/usr/bin/env python3
"""One Pan, One Perfect Omelette - writes the recipe to entry.txt.

Python 3 stdlib only, no network. The recipe text below is the entry:
one complete omelette recipe, exact amounts, steps with times and heat,
two variations, three tips. Hard limit: 1000 characters.
"""

import os

RECIPE = """THE GOLDEN OMELETTE (serves 1)

3 large eggs, 1 tbsp milk, 15g butter, 40g grated cheddar, 2 tbsp diced ham, 1 tbsp chopped chives, salt and pepper.

1. Whisk eggs, milk, salt and pepper 20 seconds until just blended - no foam.
2. Melt butter in a 20cm pan over medium heat until it foams and smells nutty, 1 minute. Swirl to coat.
3. Pour in the eggs. Stir gently 20 seconds, then leave to set 30 seconds.
4. Scatter cheese and ham over one half. Cook 1 minute more on medium-low until the top is just wet and glossy.
5. Fold in half, slide onto a warm plate, rest 30 seconds. Scatter chives.

VARIATIONS
- Mushroom & thyme: swap ham for 50g sliced mushrooms, fried 3 minutes first.
- Smoked salmon & dill: swap cheese and ham for 40g salmon and 1 tsp dill, added off the heat.

TIPS
1. Low and slow keeps it golden - high heat turns eggs rubbery.
2. Pull it off the heat while the top still looks wet; it finishes in its own heat.
3. Warm the plate first so the omelette stays fluffy and hot.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out_file = os.environ.get("MAKEFUN_OUTPUT")
    if out_dir:
        path = os.path.join(out_dir, "entry.txt")
    elif out_file:
        path = out_file
    else:
        path = "/output/entry.txt"
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
