#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M. — Make.fun bounty entry.

Writes one PNG image to /output/entry.png: the inside of a fridge at
3 a.m., where the food is living its secret night life.

The image (image.png, shipped in this repo) shows, in one frame:
- a circle of leftover food containers holding a secret midnight
  meeting around a tiny candle on the middle shelf;
- a tall milk carton standing guard at the left, arms crossed,
  watching the door;
- a frosted cake hiding shyly behind a jar at the back, pretending
  it was never touched;
- a jar of pickles with a fanned hand of playing cards (poker night);
- the warm fridge bulb glowing against cold blue darkness.

The program is deterministic: it copies the shipped image bytes
verbatim to /output/entry.png (1024x1024 PNG, under 1 MiB).
"""

import os
import shutil
import sys

ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.png")
OUTPUT = "/output/entry.png"


def main() -> int:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(ASSET, OUTPUT)
    size = os.path.getsize(OUTPUT)
    print(f"wrote {OUTPUT} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
