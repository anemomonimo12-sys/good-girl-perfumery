"""Write the Good Girl inspired kitchen-perfumery recipe to /output/entry.txt.

Set ENTRY_OUTPUT to another path for local testing; the competition harness
runs this with no override, so the entry lands at /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = """Good Girl, Inspired — Kitchen Perfumery (30.0 g, ~20% parfum)

Weigh skin-safe fragrance oils on a 0.1 g scale: tuberose 1.2 g; jasmine sambac 1.0 g; almond 0.8 g; coffee 0.8 g; vanilla 0.8 g; cacao 0.7 g; tonka bean 0.7 g; perfumer's alcohol 24.0 g. Total 30.0 g.
Tuberose + jasmine sambac = bright floral heart; coffee + cacao = dark roasted middle; almond + tonka bean + vanilla = sweet, creamy base.

Mix: in a clean, dry glass bottle add vanilla, tonka bean, cacao, almond, then coffee, tuberose, jasmine sambac. Add alcohol last, cap, shake gently 1 minute. Label and date it; keep from flames.
Macerate 3 weeks in a cool, dark cupboard: shake daily in week 1, then rest undisturbed. Let any sediment settle; decant the clear perfume.
Safety: never exceed a supplier's leave-on limit—if one is lower, cut that oil and make up the weight with alcohol. Patch-test a dab inside your elbow; wait 24 hours. Stop if red, itchy or burning; avoid broken skin and eyes. Wear only if it passes."""


# Ingredient weights in grams; the recipe text above must name every one of
# these and the batch must total exactly 30.0 g.
WEIGHTS_G = {
    "tuberose": 1.2,
    "jasmine sambac": 1.0,
    "almond": 0.8,
    "coffee": 0.8,
    "vanilla": 0.8,
    "cacao": 0.7,
    "tonka bean": 0.7,
    "perfumer's alcohol": 24.0,
}


def validate(entry: str) -> None:
    """Fail loudly rather than ship a recipe that breaks a gate."""
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-1000")
    if not entry.strip():
        raise ValueError("entry is whitespace only")
    total = round(sum(WEIGHTS_G.values()), 1)
    if total != 30.0:
        raise ValueError(f"ingredients total {total} g, expected 30.0 g")
    for name, grams in WEIGHTS_G.items():
        if f"{name} {grams:.1f} g" not in entry:
            raise ValueError(f"entry does not state {name} {grams:.1f} g")


def main() -> None:
    validate(ENTRY)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
