#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse.

Writes one line to /output/entry.txt: the excuse a robot vacuum gives
for missing a spot, in the vacuum's own voice. Standard library only.

The joke: the missed spot is not a failure of suction but a labour
dispute. The dust bunny under the rug organised, and a polite little
machine refuses to cross a picket line. The twist lands in the vacuum's
own words, needs no setup, and stays inside its world: dust, pet hair,
rugs, and a machine making peace with its failure.
"""

import os

MAX_CHARS = 120

EXCUSE = (
    "I didn't miss that spot \u2014 the dust bunny unionized, "
    "and I refuse to cross a picket line of pet hair."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= MAX_CHARS:
        raise ValueError("excuse must be 1 to 120 characters")
    if "\n" in EXCUSE:
        raise ValueError("excuse must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
