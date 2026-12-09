#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — DIY inspired-by recipe.

Writes one short DIY perfume recipe to /output/entry.txt
(or the path in $OUTPUT_PATH when set, for local testing).
Python 3.13, standard library only.
"""

import os

# The recipe, authored as a single constant. 278 chars, 14 public notes,
# exact drop counts in a 30 mL bottle of perfumer's alcohol, grouped
# top -> heart -> base, with a 4-week maceration and a safety note.
RECIPE = (
    "Madam Moiselle DIY \u2014 30ml perfumer's alcohol: "
    "orange 6, mandarin 4, bergamot 4, orange blossom 3; "
    "Turkish rose 4, jasmine 4, ylang ylang 3, mimosa 2; "
    "patchouli 3, white musk 2, vanilla 3, vetiver 2, tonka 2, opoponax 1. "
    "Macerate 4 weeks. "
    "Patch-test; bergamot phototoxic, no sun."
)


NOTES = (
    "orange", "mandarin", "bergamot", "orange blossom",
    "Turkish rose", "jasmine", "ylang ylang", "mimosa",
    "patchouli", "white musk", "vanilla", "vetiver", "tonka", "opoponax",
)


def validate(text: str) -> None:
    """Per-part validation, run BEFORE writing anything."""
    # Gate: 1-280 chars, not only whitespace.
    assert text.strip(), "recipe must not be empty or whitespace-only"
    assert text == text.strip(), "recipe must not have leading/trailing whitespace"
    assert 1 <= len(text) <= 280, f"recipe is {len(text)} chars, must be 1-280"
    # Must be encodable as UTF-8.
    text.encode("utf-8")
    # Sections: ingredients / maceration / safety — each present, non-empty.
    parts = text.split(". ")
    assert len(parts) == 3, f"expected 3 sections, got {len(parts)}"
    assert all(part.strip() for part in parts), "empty section in recipe"
    assert "perfumer's alcohol" in parts[0], "missing alcohol base"
    assert parts[1].startswith("Macerate"), "missing maceration step"
    assert parts[2].startswith("Patch-test"), "missing safety note"
    # Fidelity: every one of the 14 public notes named.
    missing = [note for note in NOTES if note.lower() not in text.lower()]
    assert not missing, f"missing notes: {missing}"
    # Proportions: every note carries a drop count.
    assert text.count(", ") + text.count("; ") >= 13, "drop list incomplete"


def main() -> None:
    validate(RECIPE)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
