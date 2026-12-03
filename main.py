"""One Pound, One Perfect Banana Cake entry program.

Writes the final recipe text to /output/entry.txt. The text is a classic
five-pound banana cake: one pound each of flour, butter, sugar, eggs and
very ripe bananas, with grams for every amount, ordered steps, two
variations and three fail-proof tips, in 1000 characters.
"""

import os

ENTRY = """Roasted banana cake: caramel edges, jammy crumb, toffee perfume.
1 lb/454g each: flour, butter (20C), brown sugar, eggs (8-9 shelled), very ripe bananas (700g whole, 6-7); +12g baking powder, 6g salt, 10ml vanilla.
1) Roast bananas unpeeled 175C/350F 15min till black; cool, peel, weigh 454g flesh+juices, mash coarse.
2) Oven 165C/325F mid-rack; line 9x13in tray, paper handles. Whisk flour+powder+salt.
3) Cream butter+sugar 4-5min pale; eggs, 30s each, curdled? +15g flour+vanilla.
4) Fold flour+banana, 3 lots, stop at last streak; level, 2/3 full.
5) Bake 55-65min, rotate 40: deep gold, edges pull, springy, moist crumbs, no wet batter, centre 93-96C/200-205F. Cool 20, rack 30.
Variations (5lb stay): A) brown butter, cool soft; fold 120g toasted walnuts+3g cinnamon. B) marble 1/3 batter: 30g cocoa+30ml water+6g orange zest.
Tips: 1) Moist: weigh 454g flesh+juices; moist crumbs=done, clean=dry. 2) Rise: creaming traps air; door shut to 40. 3) Flavour: roast fruit+juices; wrap overnight."""


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
