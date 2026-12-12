"""Emit the wallet's one honest line for the morning after payday."""

import os
from pathlib import Path


CEILING = 200
CONFESSION = (
    "Payday was yesterday: $214 train to your ex's wedding, $86 to fix "
    "the 'money-saving' bike, flowers you'll expense tomorrow. "
    "I'm not empty, I'm holding evidence."
)


# The receipt, metaphorically, stays folded in the back slot.
def deliver() -> None:
    if not 1 <= len(CONFESSION) <= CEILING:
        raise ValueError(f"line is {len(CONFESSION)} characters, ceiling is {CEILING}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    deliver()
