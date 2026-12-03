#!/usr/bin/env python3
"""Entry program: world-news front page for Thursday 3 December 2026.

The finished front page lives beside this script as entry.png. Running
the program copies those exact bytes to /output/entry.png, so the
output never changes between runs: no network, no randomness, no
clock reads.
"""

import os
import shutil
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_PATH = os.path.join(SCRIPT_DIR, "entry.png")
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.png"


def place_image():
    """Copy the bundled front page into the output directory."""
    if not os.path.isfile(IMAGE_PATH):
        sys.stderr.write("missing bundled image: %s\n" % IMAGE_PATH)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    destination = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    shutil.copyfile(IMAGE_PATH, destination)
    return 0


def main():
    status = place_image()
    if status == 0:
        size = os.path.getsize(os.path.join(OUTPUT_DIR, OUTPUT_NAME))
        print("entry.png written (%d bytes)" % size)
    return status


if __name__ == "__main__":
    raise SystemExit(main())
