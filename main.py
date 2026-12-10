#!/usr/bin/env python3
"""Entry for "The Houseplant's Long Memory".

Writes exactly one line (at most 200 characters) to /output/entry.txt:
the note a neglected houseplant leaves for the person who forgot to water it.
Standard library only, no network, reads nothing.
"""

import os

LINE = "No rush. I have only been holding this one leaf up since Tuesday, and it is doing fine. Mostly."

assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
