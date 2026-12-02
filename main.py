import os

ENTRY = (
    "ONE POUND BANANA CAKE\n"
    "1 pound (454g) each: flour, soft butter, sugar, eggs (8-9 large, 454g shelled), very ripe bananas; plus 2 tsp baking powder, 1 tsp salt, 2 tsp vanilla.\n"
    "Heat oven 175C (350F). Grease/line two 9x5-inch loaf pans.\n"
    "Beat butter+sugar 4-5 min, pale, fluffy. Eggs one at a time, then vanilla. Mash bananas smooth, mix in. Fold flour, baking powder, salt gently, just combined, no dry streaks. Divide, smooth tops.\n"
    "Bake 60-70 min (check 55) until golden: skewer moist crumbs, top springs back lightly, edges pull from pans. Cool 15 min in pans, then rack; slice cool.\n"
    "Tender moist crumb, caramel-banana butter aroma, banana every bite.\n"
    "Variations (five pounds stay): 1) Brown butter cooled soft, 2 tsp cinnamon, 120g toasted walnuts. 2) Swirl: 30g cocoa + 1 tsp espresso in 1/3 batter.\n"
    "Tips: 1) Moist: black-spotted bananas, stop at last streak; overmixing toughens. 2) Even rise: room-temp butter/eggs cream well, fold gently. 3) Banana flavour: wrap, rest overnight; taste deepens."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
