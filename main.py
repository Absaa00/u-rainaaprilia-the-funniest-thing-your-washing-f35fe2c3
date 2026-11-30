#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Ever Said.

Writes one first-person line from the washing machine to /output/entry.txt.
Stdlib only, deterministic, no network, no randomness.
"""
import os

LINE = (
    "I have eaten one sock from every load since 2019, and I am sorry "
    "about nothing: I am starting a collection, and your left foot is next."
)


def main():
    # Gate (same one-line shape as the other make.fun one-liners): 1-199 chars.
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
