#!/usr/bin/env python3
"""Name the Robot Band — writes the entry to entry.txt.

A robot band name plus a few words on its hit song.
One line, 158 characters. The entry is written verbatim.
"""

import os

ENTRY = (
    "The Buffer Overflows — hit single 'Segfault My Heart' topped "
    "the charts for 11 weeks, mostly because the charts crashed in "
    "week two and no one could fix them."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
