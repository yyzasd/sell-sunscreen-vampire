#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry (v2).

Writes the one-line pitch to /output/entry.txt, as the bounty requires:
a single line of at most 199 characters that sells sunscreen to a vampire.
"""

import os

# v2 angle: epic stakes (six centuries of murder) undercut by a mundane
# twist (a travel-size bottle) — a fresh angle, no coffin/mirror/garlic.
ENTRY = (
    "The sun has murdered vampires for six centuries — "
    "SPF 100 is the first thing to ever tell it no, "
    "and it fits in a travel-size bottle."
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
