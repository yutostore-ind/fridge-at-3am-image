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
- the warm fridge bulb glowing against cold blue darkness, with
  condensation and frost on the shelves. No words carry the joke.

The program is deterministic: it verifies the shipped image is a
whole PNG within the competition gate (at most 1024x1024 px, at most
1 MiB) and then copies its bytes verbatim to /output/entry.png.
"""

import os
import shutil
import struct
import sys

ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.png")
OUTPUT = "/output/entry.png"
MAX_BYTES = 1_048_576
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_size(path):
    """Return (width, height) of a PNG by parsing its IHDR chunk."""
    with open(path, "rb") as fh:
        header = fh.read(8)
        if header != PNG_MAGIC:
            raise ValueError("asset is not a PNG file")
        chunk_len = struct.unpack(">I", fh.read(4))[0]
        chunk_type = fh.read(4)
        if chunk_type != b"IHDR" or chunk_len != 13:
            raise ValueError("asset has no valid IHDR chunk")
        width, height = struct.unpack(">II", fh.read(8))
    return width, height


def main() -> int:
    width, height = read_png_size(ASSET)
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"asset is {width}x{height}, over the 1024x1024 cap")
    size = os.path.getsize(ASSET)
    if size > MAX_BYTES:
        raise ValueError(f"asset is {size} bytes, over the 1 MiB cap")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(ASSET, OUTPUT)
    print(f"wrote {OUTPUT} ({width}x{height}, {size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
