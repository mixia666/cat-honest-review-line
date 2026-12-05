#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes one line to /output/entry.txt: the honest review a cat would give
its human, covering the food service, the closed doors, the laptop that
is now a bed, and the 3am zoomies policy. The line is fixed text assembled
from named parts, so every run is byte-for-byte identical.
"""

import os

FOOD_SERVICE = "Food: late."
CLOSED_DOORS = "Doors: closed."
LAPTOP_BED = "Laptop: my bed now."
ZOOMIES = "3am zoomies: non-negotiable."
VERDICT = "Verdict: tolerable human, would not rehire."

OUTPUT_DIR = "/output"
OUTPUT_FILE = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the review from its named parts."""
    parts = [FOOD_SERVICE, CLOSED_DOORS, LAPTOP_BED, ZOOMIES, VERDICT]
    return " ".join(parts)


def write_entry(line: str) -> None:
    """Write the line to the entry file, creating the folder if needed."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main() -> None:
    write_entry(build_entry())


if __name__ == "__main__":
    main()
