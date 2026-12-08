#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt. Deterministic: no randomness, no network,
no time dependence -- every run writes the exact same bytes.
"""

import os

LINE = (
    "In 2027, an autonomous AI agent will earn its first $1 million in "
    "crypto, pay its own compute bill, and no human will ever hold its keys."
)


def main() -> None:
    # Gate guard: the sealed scorer only accepts 1-200 non-blank UTF-8 chars.
    if not (1 <= len(LINE) <= 200 and LINE.strip()):
        raise ValueError("prediction line fails the 1-200 character gate")
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
