"""Write a three-ingredient 2 AM snack recipe to the output file."""

import os
from pathlib import Path


RECIPE = """2 AM Cheesy Egg Ramen

Exactly 3 ingredients:
1. One pack instant ramen (savory flavor)
2. One egg
3. One slice American cheese

Steps:
1. Boil noodles in just enough water to cover, about 3 minutes.
2. Drain almost all the water, leaving a few spoonfuls. Stir in the seasoning packet.
3. Crack the egg onto the hot noodles; stir fast 30 seconds. The heat turns it silky, like a sauce.
4. Lay cheese on top, lid on 20 seconds, then fold through until every strand is glossy.

Eat from the pot: salty, rich, chewy, no extra dishes. Exactly what 2 AM was asking for.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 600, len(text)
    assert text.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
