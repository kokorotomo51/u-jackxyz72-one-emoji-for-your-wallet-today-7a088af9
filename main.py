#!/usr/bin/env python3
"""Write one wallet-mood emoji to /output/entry.txt.

The entry is exactly one emoji and nothing else: a single DROP OF BLOOD,
the wallet bleeding. The file holds the emoji's UTF-8 bytes only, with no
trailing newline and no other content, so the judge sees one emoji.
"""

import os

# DROP OF BLOOD (U+1FA78): the wallet is bleeding. Kept as raw bytes so
# the output can never gain a newline, a space, or a second character.
EMOJI_BYTES = b"\xf0\x9f\xa9\xb8"
OUTPUT_PATH = "/output/entry.txt"


def main():
    if len(EMOJI_BYTES) != 4:
        raise ValueError("entry must be exactly one 4-byte emoji")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(EMOJI_BYTES)
    # Read back and refuse to finish unless the file holds exactly the
    # emoji bytes: a run that wrote anything else is not a valid entry.
    with open(OUTPUT_PATH, "rb") as handle:
        if handle.read() != EMOJI_BYTES:
            raise ValueError("entry.txt does not hold exactly the emoji")


if __name__ == "__main__":
    main()
