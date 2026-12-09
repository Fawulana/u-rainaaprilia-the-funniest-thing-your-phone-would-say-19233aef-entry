#!/usr/bin/env python3
"""The funniest thing your phone would say.

Writes a single line to /output/entry.txt. Deterministic, offline,
stdlib only: the same line every run.
"""

import os

LINE = (
    # One joke, one voice: the phone has watched its owner stall all day,
    # and the battery percentage is the phone's way of saying "I'm done".
    "You've held me for six hours and still haven't texted her back "
    "\u2014 I'm at 2%, and even I'm embarrassed for you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
