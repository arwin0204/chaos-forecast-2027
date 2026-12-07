#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — make.fun bounty entry.

Writes a single forecast line (at most 140 characters) to /output/entry.txt:
one concrete scene, one number, and something a person would say out loud
when it happens. Fully deterministic: stdlib only, no network, no clock,
no randomness — one constant string written to the file.
"""

import os

ENTRY = (
    "March 2027: eggs hit $9 a dozen in Ohio, and a dad at the checkout "
    "mutters, 'Put half back, we only eat breakfast every other day now.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # No trailing newline: the file holds exactly the forecast line,
        # so its character count is the line's character count.
        f.write(ENTRY)


if __name__ == "__main__":
    main()
