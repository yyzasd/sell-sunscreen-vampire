#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes the one-line pitch to /output/entry.txt, as the bounty requires:
a single line of at most 199 characters that sells sunscreen to a vampire.
"""

import os

ENTRY = (
    "Your daughter plays soccer at 10 a.m., and you're a vampire — "
    "be the dad on the sidelines, not the ash on them. "
    "SPF 100: the sun stops being your enemy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
