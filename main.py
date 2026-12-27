#!/usr/bin/env python3
"""Kitchen perfumery entry: a 30g inspired-by Black Opium recipe.

Writes one recipe text (<=1000 characters) to /output/entry.txt.
Stdlib only; resolves its fallback output path from this file's
location so it runs from any working directory.
"""

from pathlib import Path

RECIPE = """BLACK OPIUM, WEIGHED - 30.0g inspired-by batch (not the proprietary formula)
Weigh fragrance oils/accords: vanilla 9.0g, bitter black coffee 6.0g, patchouli 3.6g, cedar 3.6g, jasmine 3.0g, pear 2.4g, orange blossom 1.8g, pink pepper 0.6g. Total 30.0g.
1) Base first in a glass vial: vanilla + patchouli + cedar, swirl 1 minute. 2) Fold in the coffee until no streaks remain - keep it dark, bitter and unsweetened against the vanilla velvet, so the blend reads deep gourmand, never a sweet cafe drink. 3) Heart next: jasmine + orange blossom, swirl gently. 4) Top last: pear + pink pepper, one soft swirl, cap tight.
Macerate 14 days dark and cool, shaking 10 seconds daily; then cure undisturbed 3 days. If the coffee bites too hard, add vanilla 0.3g at a time and rest 2 more days.
To wear, dilute 1 part blend in 4 parts perfumer's alcohol. Patch test first: 1 diluted drop on the inner elbow, wait 24 hours; stop if redness or itch appears. Keep off broken skin, away from eyes and flame."""


def output_path() -> Path:
    server_output = Path("/output")
    if server_output.is_dir():
        return server_output / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


GRAMS = (9.0, 6.0, 3.6, 3.6, 3.0, 2.4, 1.8, 0.6)  # vanilla..pink pepper


def main() -> None:
    assert abs(sum(GRAMS) - 30.0) < 1e-9, sum(GRAMS)
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
