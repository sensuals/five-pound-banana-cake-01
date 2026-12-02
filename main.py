import os

ENTRY = (
    "Five-Pound Banana Cake. Take 1 pound (454g) each: flour, soft "
    "butter, sugar, eggs (8-9 large, 454g shelled), very ripe bananas; "
    "plus 2 tsp baking powder, 1 tsp salt, 2 tsp vanilla. Heat oven "
    "175C/350F; grease and line two 9x5-inch loaf pans. Mash bananas "
    "smooth. Beat butter and sugar 3-4 min until pale, fluffy. Beat in "
    "eggs one at a time, then vanilla. Fold flour, baking powder, salt in "
    "3 additions, just until no dry streaks, then banana. Divide, smooth "
    "tops. Bake 55-65 min until deep golden: top springs back, edges pull "
    "from pans, skewer shows moist crumbs. Cool 15 min in pans, then "
    "rack; slice cool. Tender moist crumb, caramel-banana butter aroma, "
    "banana every bite. Variations: 1) Brown butter, 2 tsp cinnamon, 100g "
    "toasted walnuts. 2) Swirl 100g melted dark chocolate, 1 tsp "
    "espresso. Tips: black-spotted bananas, stop at last streak: moist "
    "crumb, overmixing toughens; room-temperature butter/eggs, well "
    "creamed: even rise; ripe fruit, wrapped overnight rest: banana "
    "flavour blooms."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
