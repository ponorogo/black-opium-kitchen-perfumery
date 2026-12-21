#!/usr/bin/env python3
"""Kitchen perfumery entry: inspired-by Black Opium recipe (<=1000 chars).

Validates the gram arithmetic (8.00 g fragrance = 16% of a 50.00 g batch),
that every publicly known note is present, and the character gate, then
writes the entry to /output/entry.txt (or ./output/entry.txt locally).
"""
import os

# (ingredient, grams) -- fragrance concentrate, in weighing order:
# sticky base first, then heart florals, then bright top notes last.
CONCENTRATE = [
    ("Vanilla absolute", 2.20),
    ("Black coffee CO2 extract", 1.80),
    ("Patchouli essential oil", 0.60),
    ("Cedarwood essential oil", 0.40),
    ("Jasmine absolute", 1.20),
    ("Orange blossom absolute", 0.60),
    ("Pear accord", 1.00),
    ("Pink pepper essential oil", 0.20),
]
ALCOHOL_G = 42.00  # perfumer's alcohol, 96%
TOTAL_G = 50.00

ENTRY = """Counter Espresso & Pear Skin - inspired by Black Opium, 50g EDP
Weigh (0.01g scale, tared glass beaker, fresh pipette each):
Vanilla absolute 2.20g; black coffee CO2 extract 1.80g; patchouli oil 0.60g; cedarwood oil 0.40g; jasmine absolute 1.20g; orange blossom absolute 0.60g; pear accord 1.00g; pink pepper oil 0.20g. Fragrance = 8.00g.
Add perfumer's alcohol 96% 42.00g (not rubbing alcohol/vodka). Total 50.00g, 16% fragrance, ~60ml.
Method: warm sealed vanilla/coffee jars in hand 2 min to pour. Weigh in listed order, stir with glass rod, add alcohol in 3 stirred pours. Funnel into labelled 75ml amber spray bottle (date+ingredients); leave headspace.
Macerate cool/dark 3 weeks, shake daily week 1, then weekly. Chill 24h; paper-filter only if sediment; cure 1 more week.
Safety: ventilated; flammable, no flame/heat; never ingest; keep from children. Patch-test 1 spray inside elbow, wait 24 hours; wash off/stop if itch/redness. Avoid eyes, broken skin, pale fabric (vanilla stains)."""


def validate() -> None:
    concentrate = round(sum(g for _, g in CONCENTRATE), 2)
    assert concentrate == 8.00, concentrate
    assert round(concentrate + ALCOHOL_G, 2) == TOTAL_G
    assert round(concentrate / TOTAL_G * 100) == 16
    # Every publicly known note must appear, by name, in the entry text.
    for note in ("coffee", "vanilla", "jasmine", "orange blossom",
                 "pear", "pink pepper", "patchouli", "cedarwood"):
        assert note in ENTRY.lower(), note
    # Each weighed amount in the code must be printed in the entry.
    for _, grams in CONCENTRATE:
        assert f"{grams:.2f}g" in ENTRY, grams
    assert f"{ALCOHOL_G:.2f}g" in ENTRY and f"{TOTAL_G:.2f}g" in ENTRY
    # Signature balance: vanilla+coffee lead the concentrate (half of it),
    # pink pepper stays the smallest, least irritating accent.
    grams = dict(CONCENTRATE)
    assert round(grams["Vanilla absolute"]
                 + grams["Black coffee CO2 extract"], 2) == 4.00
    assert grams["Pink pepper essential oil"] == min(grams.values())
    for required in ("Macerate", "3 weeks", "cure 1 more week",
                     "Patch-test", "24 hours", "flammable",
                     "not rubbing alcohol/vodka", "75ml",
                     "keep from children", "ventilated"):
        assert required in ENTRY, required
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()


def main() -> None:
    validate()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
