#!/usr/bin/env python3
"""Write one funny line about the moment a phone dies at 1% battery.

The program's whole job: produce a single one-line joke about a phone
hitting 1% and dying, and write it to /output/entry.txt.
Python 3.13 standard library only, no network, no input files.
"""

import os

LINE = "At 1%, my phone autocorrected my goodbye text to 'I love you' — and sent it to my boss."

MAX_CHARS = 140


def check_gate(line: str) -> None:
    """Enforce the sealed scorer's gate: 1 to 140 characters, not only whitespace."""
    if not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} characters, over the {MAX_CHARS} limit")


def main() -> None:
    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
