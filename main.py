#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — make.fun entry by brandan-johnson.

Writes exactly one line (69 chars, inside the 1-140 gate) to
/output/entry.txt and stdout: Santa's excuse for a late delivery.
No input, no dependencies, no network.
"""

import os

LINE = "I'm late because I got wedged in a chimney and a kid charged me rent."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
