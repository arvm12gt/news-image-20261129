#!/usr/bin/env python3
"""Ship the finished front page.

Copies the entry.png that draw.py produced into the output folder
the harness asks for.  Standard library only.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    if not os.path.isfile(src):
        print("entry.png is missing; run draw.py first", file=sys.stderr)
        return 1
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    print("wrote", os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
