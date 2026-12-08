#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes the single final sentence (chosen by pairwise comparison of 24
candidates in CANDIDATES.md) to /output/entry.txt.

Deterministic, stdlib only, no network, no randomness, no wall-clock.
"""

import os

SENTENCE = (
    "You are somebody's favorite notification, the reason a stranger held a "
    "door, and the plot twist in at least one person's perfectly ordinary Tuesday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
