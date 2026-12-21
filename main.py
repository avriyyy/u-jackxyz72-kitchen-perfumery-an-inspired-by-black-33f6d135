"""Write a beginner inspired-by perfume recipe to /output/entry.txt.

The formula is kept as data so the batch maths is checked before the
text is written: a 30.0 g finished spray at 15% fragrance concentrate.
All scent materials map to the publicly known Black Opium notes and
every amount is weighable in 0.1 g steps on a small kitchen scale.
"""

import os

# (material, grams) -- base, heart and top notes in mixing order.
INGREDIENTS = [
    ("vanilla absolute", 1.0),
    ("coffee absolute", 0.8),
    ("patchouli oil", 0.5),
    ("cedarwood oil", 0.6),
    ("jasmine absolute", 0.5),
    ("orange blossom absolute", 0.3),
    ("skin-safe pear accord", 0.6),
    ("pink pepper oil", 0.2),
]
ALCOHOL_G = 25.5  # perfumer's alcohol, 96% ethanol
BATCH_G = 30.0


def build_recipe() -> str:
    concentrate = round(sum(grams for _, grams in INGREDIENTS), 2)
    total = round(concentrate + ALCOHOL_G, 2)
    assert total == BATCH_G, f"batch is {total} g, expected {BATCH_G} g"
    assert concentrate / BATCH_G == 0.15, "concentrate must be 15%"

    weighed = "; ".join(
        f"{name} {grams:.1f}g" for name, grams in INGREDIENTS
    )
    lines = [
        "Midnight Coffee Blossom (inspired-by, not a dupe): 30.0g spray, ~35ml, 15% EDP.",
        f"Weigh (0.1g scale): {weighed}; perfumer's alcohol (96% ethanol) {ALCOHOL_G:.1f}g.",
        "Mix: warm sealed vanilla/coffee bottles in warm water 5 min so they pour. In clean "
        "glass add vanilla, coffee, patchouli, cedar + half the alcohol; cap, swirl 1 min to "
        "dissolve. Add jasmine, orange blossom, pear, pink pepper, then remaining alcohol. "
        "Cap, shake 30 sec.",
        "Macerate cool/dark 14 days, shaking gently daily in week 1, then cure undisturbed "
        "7 days. If cloudy, chill 2h, coffee-filter into a spray bottle, label/date it.",
        "Safety: wear gloves, mix ventilated. Patch-test 1 spray on inner elbow, wait 24h; "
        "stop if red/itchy. Avoid eyes and broken skin; flammable, keep from flame/heat; "
        "check supplier IFRA limits first.",
    ]
    return "\n".join(lines)


def main() -> None:
    recipe = build_recipe()
    assert 1 <= len(recipe) <= 1000, f"recipe is {len(recipe)} characters"
    # The grader reads /output/entry.txt; OUTPUT_DIR only redirects local runs.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(recipe)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(recipe)
    print(recipe)
    print(f"\n[{len(recipe)} characters -> {path}]")


if __name__ == "__main__":
    main()
