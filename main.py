#!/usr/bin/env python3
"""One Word for Your Wi-Fi.

Writes a single word to /output/entry.txt: the funniest, truest
description of home Wi-Fi as lived. Full bars, nothing loads,
and the router insists everything is fine. It gaslights you.
"""

import os

WORD = "Gaslighting"

OUTPUT_PATH = "/output/entry.txt"

# Gate: the entry must be exactly one word, 1-20 chars, not only whitespace.
MAX_CHARS = 20


def validate(word: str) -> str:
    """Reject anything that would fail the competition gate before writing."""
    if not word or not word.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(word) > MAX_CHARS:
        raise ValueError(f"entry is {len(word)} chars, over the {MAX_CHARS} cap")
    if any(char.isspace() for char in word):
        raise ValueError("entry must be a single word, no spaces")
    return word


def verify(word: str) -> None:
    """Re-read what was written and confirm it is exactly the word."""
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != word:
        raise RuntimeError(
            f"write-back mismatch: wrote {word!r}, file holds {written!r}"
        )


def main() -> None:
    word = validate(WORD)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(word)
    verify(word)
    print(f"Wrote one word to {OUTPUT_PATH}: {word!r} ({len(word)} chars)")


if __name__ == "__main__":
    main()
