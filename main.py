#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes the one-line pitch to /output/entry.txt, as the bounty requires:
a single line of at most 199 characters that sells sunscreen to a vampire.
"""

import os

ENTRY = (
    "Your daughter plays soccer at 10 a.m., and you're a vampire — "
    "SPF 100 lets you be the dad on the sidelines, not the ash on them. "
    "The sun doesn't get a vote."
)


def main() -> None:
    # Guard the bounty gate: one line, 1–199 chars, vampire and SPF unmistakable.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY
    assert "vampire" in ENTRY.lower() and "SPF" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
