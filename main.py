"""Kitchen Perfumery: an inspired-by Libre recipe (original, not the formula)."""

import os

RECIPE = """Kitchen Libre (inspired-by, not the real formula)
10 ml spray, 10.00 g total, ~16% oils. Weigh (0.01 g scale)
into a clean amber bottle; oils/absolutes unless noted:
Perfumer's alcohol 8.40 g
Lavender (top+heart) 0.50 g, mandarin 0.18 g,
blackcurrant bud 0.05 g, petitgrain 0.12 g,
orange blossom 0.12 g, jasmine 0.08 g,
musk (ethylene brassylate) 0.30 g, vanilla 0.12 g,
cedarwood 0.08 g, ambroxan (ambergris-style) 0.05 g.
Twist: boosted mandarin-blackcurrant = iced lavender opening.
Method: alcohol first; dissolve ambroxan/musk/vanilla; add
cedar + florals; lavender/petitgrain/mandarin/blackcurrant
last. Cap, shake 1 minute.
Macerate dark/cool 14 days, shake daily week 1; chill 24 h.
Safety: patch-test inner elbow, wait 24 h; stop if itchy/red.
Avoid broken skin and flame.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
