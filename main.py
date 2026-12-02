#!/usr/bin/env python3
"""Write the funniest one-line excuse for replying 'k' to a
three-paragraph message to /output/entry.txt.

Bounty: u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707
Gate: /output/entry.txt must be UTF-8 text, 1-280 characters,
not only whitespace, exactly one line.
"""

import os

ENTRY = (
    "I read your three paragraphs twice, drafted a heartfelt reply, "
    "then my cat sat on the keyboard and replaced it with k — "
    "and honestly, the cat had the better take."
)


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be exactly one line"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
