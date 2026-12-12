"""Donut Duel entry: writes the recipe text the judge compares."""

import os

RECIPE = """Brown-Butter Vanilla Donuts (12)
Dough: 500g bread flour; 240ml whole milk; 7g instant yeast; 50g sugar; 6g salt; 2 eggs (100g); 60g butter, browned, cooled; 1 tsp vanilla; 1/4 tsp nutmeg; 1L oil.
Glaze: 240g icing sugar; 60ml milk; 15g melted brown butter; 1 tsp vanilla; pinch salt.
1. Warm milk to 40C; stir in yeast + 1 tsp of the sugar. Rest 5 min until foamy.
2. Mix flour, rest of sugar, salt, nutmeg. Add milk mix, eggs, vanilla, butter; knead 8-10 min until smooth, elastic, slightly tacky. Cover; rise 60-75 min at 24C, until doubled.
3. Roll on floured surface to 12mm. Cut 8cm rounds, punch 3cm holes; place on floured parchment. Cover; proof 30-40 min, until puffy and a fingertip dent springs back slowly.
4. Heat oil 5cm deep in a deep pot to 175C. Fry 2-3 at once, 60-75 sec/side, deep golden, holding 170-180C. Drain on a rack 2 min.
5. Whisk glaze smooth, like honey. Dip warm donuts top-down, drip 5 sec, set glaze-up 15 min. Eat same day; re-roll scraps once, after 10 min rest.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
