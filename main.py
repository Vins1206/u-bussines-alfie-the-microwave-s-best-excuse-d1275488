#!/usr/bin/env python3
"""The Microwave's Best Excuse - make.fun entry.

Writes one original one-line excuse, in the microwave's own voice,
to /output/entry.txt for the house judge to read.
"""

import os

# The pick, from six drafted candidates, scored against the judge brief
# (excuse first, surprise, deadpan, one-line economy, appliance voice):
# the contract twist wins. It is deadpan, specific, and repeatable out
# loud: the microwave did spin the plate, and heating was never in the
# contract. Runners-up: the heating element retiring mid-cycle, the
# three-minute spin as exercise, and heating the food "in spirit".
LINE = "Technically I did my job: your dinner went round and round, and nowhere in my contract does it say warm."


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 280:
        raise ValueError("line must be 1-280 characters")
    if "\n" in line or line.count(".") != 1:
        raise ValueError("line must be a single line with a single sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
