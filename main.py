#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — make.fun entry.

Writes one sentence (max 240 characters) reviewing the Moon as a
restaurant to /output/entry.txt. Deterministic, standard library
only, no network.
"""

import os

LINE = (
    "The Moon's restaurant serves dust on dust under Earth rising like a "
    "blue dessert over your plate, the bill takes three days to arrive, "
    "and at $4 billion a seat I'd return \u2014 nowhere else lets you eat "
    "dinner with your feet off the ground."
)

MAX_CHARS = 240


def validate(line: str) -> int:
    """Check the gate rules; return the character count.

    One sentence means exactly one terminal full stop, on a single line.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single sentence on one line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if line.count(".") != 1 or not line.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    return len(line)


def main() -> None:
    count = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"({count} characters)")


if __name__ == "__main__":
    main()
