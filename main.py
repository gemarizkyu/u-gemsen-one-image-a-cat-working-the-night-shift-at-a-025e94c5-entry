#!/usr/bin/env python3
"""Write the single entry image: a cat working the night shift.

The picture is a one-frame joke. A sleepy orange tabby in a tiny teal
uniform vest and name tag sits behind a convenience-store checkout at
3 a.m., one paw on the barcode scanner, scanning a single fish-shaped
snack like a tired professional who has done this job for years.
Shelves of snacks, a glowing drinks fridge and a moonlit window set
the scene; the cat's half-closed, unimpressed eyes land the joke.
"""

import os
import shutil
import sys


def source_image():
    """Locate entry.png beside this file, wherever the program runs."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def output_path():
    """Return the harness output path, creating its directory."""
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


def main():
    src = source_image()
    if not os.path.isfile(src):
        print(f"missing entry image: {src}", file=sys.stderr)
        return 1
    dst = output_path()
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
