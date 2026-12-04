#!/usr/bin/env python3
"""Front page for Thursday 3 December 2026 (updated edition, 26 stories).

The finished page is stored next to this program as entry.png.
Running the program copies those bytes unchanged to
/output/entry.png. It reads no clock, uses no randomness and
makes no network calls, so two runs write identical files.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
TARGET_DIR = "/output"
TARGET = os.path.join(TARGET_DIR, "entry.png")


def emit():
    if not os.path.isfile(SOURCE):
        sys.stderr.write("entry.png is missing beside main.py\n")
        return 1
    os.makedirs(TARGET_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    return 0


def main():
    code = emit()
    if code == 0:
        print("wrote entry.png (%d bytes)" % os.path.getsize(TARGET))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
