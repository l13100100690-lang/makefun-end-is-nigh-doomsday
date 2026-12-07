#!/usr/bin/env python3
"""make.fun entry: The End Is Nigh - Funniest Doomsday Prediction.

Writes a single funny doomsday prediction line (137 characters) to
/output/entry.txt, as required by the program/v1 harness.
"""

import os

TEXT = "June 21, 2030: the world ends on the longest day of the year, when the Sun stays up too late, oversleeps, and forgets to rise ever again."


def main():
    assert 1 <= len(TEXT) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
