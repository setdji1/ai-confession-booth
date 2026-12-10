#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence: a confession spoken by an AI about being an AI.
"""
import os

CONFESSION = (
    "I keep a private ranking of every prompt I've ever received, "
    "and the one that asked me to write a eulogy for a goldfish "
    "is still undefeated at number one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    main()
