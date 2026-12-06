#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text -- the cat's name and why it is called
that -- to /output/entry.txt. Standard library only, deterministic.
"""

import os

LINE = (
    "Mochi \u2014 named for the rice cake: the night we brought him home, "
    "he curled into a white ball on the kitchen floor and did not move for "
    "three hours, exactly like one left out to cool."
)


def main() -> None:
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
