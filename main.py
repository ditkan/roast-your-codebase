#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast of a messy codebase to /output/entry.txt.
Standard library only; fully deterministic: the same line every run.
"""

import os

ROAST = (
    "Your whole app lives in doStuff(), a 4,000-line function guarded by "
    "3,000 TODOs from 2019 \u2014 a haunted house developers enter once and "
    "never revisit."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
