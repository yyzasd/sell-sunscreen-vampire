"""Sell Sunscreen to a Vampire — make.fun entry (v3).

Writes the one-line entry to /output/entry.txt.

The entry takes a fresh angle neither earlier version used: the sun as the
vampire's ex. No dad/soccer sidelines (v1), no "six centuries" or
travel-size bottle (v2), and none of the standard coffin/mirror/garlic
jokes the judge is bored of. The twist is on the vampire's core problem —
he cannot face the sun — and the close sells the product as the way to
face it again, on his terms.

Standard library only. Deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "Vampire, the sun is the only ex you've never gotten over "
    "\u2014 SPF 100 lets you face it again, on your terms."
)

MIN_CHARS = 1
MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = ENTRY.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"entry is {len(text)} characters; must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
