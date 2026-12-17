"""Your Pillow Texts You at Midnight: one short funny line ending with a period.

Editor pass: the pillow now opens with the one thing only a pillow gets
done to it -- being flipped to the cold side -- at 12:04, so the midnight
timing and the pillow's voice land in the first clause; "again" makes the
crying a repeat offence, and the receipts punchline is tightened to two
short beats. Repair pass: "cried into me" (not "it") keeps the pillow
talking about itself, so the first-person voice never slips.
139 of the 140 characters are used.
"""

import os
from pathlib import Path

ENTRY = (
    "You flipped me to the cold side at 12:04, cried into me again, "
    "blamed allergies, then asked ChatGPT if he misses you. "
    "Receipts? Still damp."
)

# Gate check: one line, at most 140 characters, ending with a period.
assert len(ENTRY) == 139, len(ENTRY)
assert 1 <= len(ENTRY) <= 140
assert ENTRY.endswith(".")


def main() -> None:
    output_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
