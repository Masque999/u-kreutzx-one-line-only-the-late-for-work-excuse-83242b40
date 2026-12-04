#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes one hand-written excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is a single line of UTF-8 text, 118 characters, no trailing
newline, so the sealed gate (1-120 characters) accepts it as-is.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 my houseplants staged an intervention this "
    "morning and I had to negotiate my exit one leaf at a time."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
