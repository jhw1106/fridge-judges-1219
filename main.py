#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM.

Writes one sentence (at most 180 characters) a smart fridge would
send to the family group chat after the fourth 2 AM door opening
to /output/entry.txt.
"""

import os

LINE = (
    "2:04 AM, fourth opening: the pickles have filed a restraining order, "
    "the leftover rice is pretending to sleep, and I am now just a very "
    "cold night-light with opinions."
)


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
