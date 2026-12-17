"""Write a small inspired-by perfume recipe."""

RECIPE = """Lavender Freedom, one 10 g bottle (original inspired-by blend)
Top: lavender oil 0.30 g, mandarin oil 0.25 g, blackcurrant bud absolute 0.10 g, petitgrain oil 0.15 g.
Heart: lavender absolute 0.20 g, orange blossom absolute 0.20 g, jasmine absolute 0.15 g.
Base: clean musk accord 0.20 g, vanilla absolute 0.15 g, cedarwood oil 0.10 g, ambergris accord 0.05 g.
Carrier: perfumer's alcohol 8.15 g.
Method: put the base in a clean glass bottle, add the heart, then the top. Pour in the alcohol, cap, and roll gently for 1 minute; do not shake hard. Rest it in a dark cupboard for 14 days, rolling once daily, then let it settle 3 more days before wearing.
Safety: patch-test one drop on the inner elbow and wait 24 hours; skip use if it itches or reddens."""


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(RECIPE)


if __name__ == "__main__":
    main()
