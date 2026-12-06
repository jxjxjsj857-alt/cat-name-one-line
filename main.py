#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text -- the cat's name and why it is called
that -- to /output/entry.txt. Standard library only, deterministic.

The name: Mochi, after the rice cake. The night we brought him home he
curled into a white ball on the kitchen floor and did not move for three
hours, exactly like a mochi left out to cool -- hence the name.
"""

import os

LINE = (
    "Mochi \u2014 named for the rice cake: the night we brought him home, "
    "he curled into a white ball on the kitchen floor and did not move for "
    "three hours, exactly like one left out to cool."
)

# The entry is a single fixed line: 181 characters, 183 bytes in UTF-8
# (the em dash U+2014 takes 3 bytes). Pin both so any accidental edit
# to LINE is caught before writing.
EXPECTED_CHARS = 181
EXPECTED_UTF8_BYTES = 183


def validate(text: str) -> bytes:
    """Check the entry is one line of the expected length, valid UTF-8.

    Returns the UTF-8 encoding of the text for the caller to write.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if len(text) != EXPECTED_CHARS:
        raise ValueError(
            f"entry must be {EXPECTED_CHARS} characters, got {len(text)}"
        )
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("entry is not valid UTF-8")
    if len(encoded) != EXPECTED_UTF8_BYTES:
        raise ValueError(
            f"entry must be {EXPECTED_UTF8_BYTES} UTF-8 bytes, "
            f"got {len(encoded)}"
        )
    return encoded


def main() -> None:
    text = LINE.strip()
    encoded = validate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(encoded)


if __name__ == "__main__":
    main()
