"""Funniest One-Line World Prediction for 2030 entry.

Writes the single prediction line to /output/entry.txt, the exact
artifact path the program/v1 harness gate reads (1 to 180 UTF-8
characters). Standard library only, no network, deterministic.
"""

import os

LINE = (
    "In 2030, a plumber will arrive at 2:40 p.m., scan my sink for "
    "9 seconds, and charge $95 to tell the house it was right about "
    "the leak since Tuesday."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    assert 1 <= len(LINE) <= 180
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
