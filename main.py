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


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
