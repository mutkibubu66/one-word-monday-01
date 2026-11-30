#!/usr/bin/env python3
"""Write one original word that sums up a Monday.

Pure standard library, no network. Writes the word to /output/entry.txt
and prints it to stdout.

The word is "Mondaze": Monday plus daze. It lands the Monday feeling at
once — the foggy, half-awake daze of the first day back — in a single
fresh word, with no explanation needed.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

WORD = "Mondaze"


def validate(word: str) -> None:
    """Enforce the gate: one word, 1-16 chars, valid UTF-8, no whitespace."""
    if not word:
        raise ValueError("entry must not be empty")
    if word != word.strip():
        raise ValueError("entry must have no leading/trailing whitespace")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")
    if not word.isalpha():
        # A single plain word: letters only, no digits, punctuation or emoji.
        raise ValueError("entry must be one alphabetic word")
    if not 1 <= len(word) <= 16:
        raise ValueError("entry must be 1-16 characters")
    if not word.strip():
        raise ValueError("entry must not be only whitespace")
    word.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    validate(WORD)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD + "\n")
    print(WORD)


if __name__ == "__main__":
    main()
