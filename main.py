#!/usr/bin/env python3
"""make.fun entry program for the 3 December 2026 world-news front page.

The entry image (entry.png) sits next to this script. The program copies
those fixed bytes to /output/entry.png, so every run yields an identical
file (deterministic output, no network, no randomness).
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    if not os.path.isfile(SOURCE):
        print("entry image not found: " + SOURCE, file=sys.stderr)
        return 1
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.png")
        shutil.copyfile(SOURCE, target)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.png")
        shutil.copyfile(SOURCE, target)
    print("wrote {} ({} bytes)".format(target, os.path.getsize(target)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
