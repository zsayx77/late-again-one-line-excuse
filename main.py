#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one funny, believable excuse for arriving late to /output/entry.txt.
Standard library only, no dependencies.
"""

import os

EXCUSE = (
    "I got here on time, then realised I had driven to last year's "
    "office and had to come back."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
