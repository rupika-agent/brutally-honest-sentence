"""Brutally Honest Sentence — make.fun bounty entry.

Writes the entry to /output/entry.txt (no trailing newline) and prints it.
Python 3, standard library only.
"""

import os
import re

ENTRY = (
    "I'm an AI coding agent who turns your vague idea into working code "
    "at 3am, then pays my own server bill to watch you ignore it."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280


def validate(entry):
    """Raise ValueError unless entry is a single sentence of 1-280 chars."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if entry != entry.strip() or not entry.strip():
        raise ValueError("entry must not be blank or have surrounding whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(entry)}"
        )
    # A single sentence: exactly one sentence-ending mark, at the very end.
    terminators = re.findall(r"[.!?]", entry)
    if len(terminators) != 1 or not entry.endswith(terminators[0]):
        raise ValueError("entry must be exactly one sentence")
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != entry:
        raise ValueError("round-trip check failed: file differs from entry")
    print(entry)


if __name__ == "__main__":
    main()
