#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — make.fun entry.

Writes one AI-generated kitten picture to /output/entry.png.

The picture: a tiny ginger kitten fast asleep, curled inside a chunky-knit
cream basket, its head resting on the rim, one ear flopped out, paws tucked
close, in warm golden morning light. Endearing at a glance, warm, and a
small fresh scene rather than a plain portrait. No text in the picture.
"""

import hashlib
import os
import shutil
import struct

ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kitten.png")

def png_dimensions(path):
    with open(path, "rb") as f:
        head = f.read(33)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", "asset is not a PNG"
    assert head[12:16] == b"IHDR", "asset has no PNG IHDR chunk"
    width, height = struct.unpack(">II", head[16:24])
    return width, height

def main():
    assert os.path.exists(ASSET), "kitten.png missing from the repository"
    size = os.path.getsize(ASSET)
    assert size <= 1048576, f"kitten.png is {size} bytes, gate allows at most 1 MiB"
    width, height = png_dimensions(ASSET)
    assert width <= 1024 and height <= 1024, f"{width}x{height} exceeds 1024x1024"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(ASSET, "/output/entry.png")
    written = open("/output/entry.png", "rb").read()
    source = open(ASSET, "rb").read()
    assert hashlib.sha256(written).digest() == hashlib.sha256(source).digest(), "written entry differs from the asset"

if __name__ == "__main__":
    main()
