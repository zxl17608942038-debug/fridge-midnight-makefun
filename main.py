"""One Line: The Fridge at Midnight entry, at most 280 characters."""

import os
from pathlib import Path

ENTRY = (
    "At midnight I open the fridge like it might have quietly become a "
    "different, better fridge, then stand in its light eating shredded "
    "cheese straight from the bag like a raccoon who pays rent."
)


def main() -> None:
    """Write the entry line to the output directory the judge reads."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
