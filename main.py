#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

The picture (entry.png, shipped beside this file) was drawn
programmatically with PIL during the build session: a hopeful snowman
last in line behind two bundled humans at a warm-lit coffee cart, carrot
nose drooping, melt drips and a puddle trail under him, while a giant
cup steams billowingly on the counter — patiently queuing for the one
hot drink that could melt him. This program copies that PNG
byte-for-byte to the output path so it reproduces offline in the
sandbox with only the standard library.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")
MAX_BYTES = 1_048_576


def main() -> int:
    with open(SRC, "rb") as fh:
        data = fh.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        print(f"entry.png is {width}x{height}, need 1024x1024", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"entry.png is {len(data)} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST}: {width}x{height} PNG, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
