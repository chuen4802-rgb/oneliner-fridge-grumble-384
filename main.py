"""Write the fridge's 2 a.m. grumble for the make.fun bounty.

The fridge itself is speaking, and it is keeping score: this is the
third visit tonight, the pizza has not respawned, and all that is
left inside is pickles, March yogurt, and the consequences of the
owner's choices. The inventory makes the judgment land, and the
respawn hope is the exact delusion of every 2 a.m. fridge visit.
"""

import os
from pathlib import Path

LINE = (
    "Third visit tonight, still hoping the pizza respawned. "
    "It hasn't — just pickles, March yogurt, and the consequences "
    "of his choices."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139, "entry must be 1-139 characters"
    assert "\n" not in LINE, "entry must stay on one line"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
