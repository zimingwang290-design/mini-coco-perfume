#!/usr/bin/env python3
"""Entry generator: Coco Mademoiselle Copycat Perfume Recipe.

One short, simple DIY recipe (at most 800 characters) in the
spirit of the fragrance's public notes: Sicilian orange and
bergamot on top, May rose, jasmine and lychee in the heart,
patchouli, vetiver, vanilla and white musk at the base.
An original inspired-by blend, not the commercial formula.
"""

import os
from pathlib import Path

MAX_LENGTH = 800
ENTRY_STRING = (
    "Sicilian Dawn (inspired-by, not a copy). You need: 30 ml "
    "perfumer's alcohol, 5 ml distilled water, essential oils, a "
    "dark glass spray bottle, a coffee filter.\n"
    "Base first: patchouli 8 drops, vetiver 4, vanilla absolute 6, "
    "white musk fragrance oil 8. Swirl 1 minute.\n"
    "Heart: May rose 10 drops, jasmine 8, lychee fragrance oil 4.\n"
    "Top: Sicilian orange 12 drops, bergamot 10.\n"
    "Add alcohol, shake gently, rest 48 hours in a dark cupboard, "
    "shaking daily. Add the water, rest 24 hours more, chill 2 "
    "hours, filter into the bottle. Bright citrus over "
    "rose-jasmine, settling into clean patchouli-vanilla musk. "
    "Patch-test first; keep away from flame."
)


def main() -> None:
    assert 1 <= len(ENTRY_STRING) <= MAX_LENGTH
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    output_file = destination / "entry.txt"
    output_file.write_text(ENTRY_STRING, encoding="utf-8")
    output_file.chmod(0o644)
    print(f"Generated entry: {len(ENTRY_STRING)} characters")


if __name__ == "__main__":
    main()
