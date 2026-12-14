#!/usr/bin/env python3
"""Write one line to /output/entry.txt: the line you would say to your
boss if there were no consequences."""
import os
import sys

LINE = (
    "Just so you know, the idea you presented at the all-hands was mine "
    "\u2014 I recognised it, it still had my typos in it."
)


def main() -> int:
    # Gate: one line, 1-200 characters, not only whitespace.
    if "\n" in LINE or not LINE.strip() or len(LINE) > 200:
        print("entry fails the 1-200 character single-line gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
