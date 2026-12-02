"""Write the five-pound banana cake recipe to entry.txt."""

import os

RECIPE_LINES = [
    "ONE POUND BANANA CAKE: crackly, damp crumb, banana-butter perfume, banana every bite.",
    "1lb/454g each: flour, 20C butter, sugar, eggs (8-9, shelled), peeled very ripe bananas (4-5, black); +10g baking powder, 5g salt, 5g vanilla.",
    "1) Oven 175C/350F mid-rack; line two greased 9x5in loaves.",
    "2) Whisk flour+baking powder+salt. Cream butter+sugar 4-5 min pale/fluffy.",
    "3) Eggs one by one, 30s each; curdled? +15g flour. +vanilla.",
    "4) Mash bananas, pea bits left; fold in; dry mix 3 lots, streak-free.",
    "5) Fill 2/3, level. Bake 60-70 min: springs back, moist-crumb skewer, 96C/205F. Cool 15 min, rack 1h; slice cool.",
    "Variations: 1) Caramel crown: bases 60g butter+80g brown sugar+banana slices; flip warm. 2) Brown-butter walnut: brown butter, soft+2 tsp cinnamon+120g walnuts.",
    "Tips: 1) Moist: weigh bananas peeled (<454g=dry); moist crumbs=done, clean=overbaked. 2) Even rise: creaming traps air; level tops, door shut 45 min. 3) Banana flavour: black fruit+salt wakes flavour; wrap overnight, aroma grows.",
]

ENTRY = "\n".join(RECIPE_LINES)

# The harness runs this program twice and compares the bytes, so the
# recipe above is a fixed constant: no clock, no randomness, no input.
OUTPUT_NAME = "entry.txt"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
