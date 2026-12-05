#!/usr/bin/env python3
"""The Saturday Ledger — front page for Saturday, 5 December 2026.

Copies the pre-rendered front-page image (entry.png, stored beside this
file) to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).

The program is fully deterministic and offline: it reads one fixed file,
writes it unchanged, and checks the result before reporting. Two runs
therefore produce byte-identical output.
"""

import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_NAME = "entry.png"
MAX_BYTES = 1_048_576  # competition cap: 1 MiB
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_size(data: bytes) -> tuple:
    """Return (width, height) from the PNG IHDR chunk.

    Layout: 8 magic bytes, then the first chunk — 4-byte length, 4-byte
    type ("IHDR"), then width and height as big-endian 32-bit integers.
    Raises ValueError if the first chunk is not IHDR.
    """
    if data[12:16] != b"IHDR":
        raise ValueError("first PNG chunk is not IHDR")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> int:
    src = os.path.join(HERE, SOURCE_NAME)
    if not os.path.isfile(src):
        print(f"error: {src} not found", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    shutil.copyfile(src, dst)

    with open(dst, "rb") as fh:
        data = fh.read()

    if not data.startswith(PNG_MAGIC):
        print("error: entry.png is not a PNG image", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"error: entry.png is {len(data)} bytes, over the 1 MiB cap",
              file=sys.stderr)
        return 1
    if len(data) < 33:
        print("error: entry.png is truncated", file=sys.stderr)
        return 1
    width, height = read_png_size(data)
    if (width, height) != (1024, 1024):
        print(f"error: entry.png is {width}x{height}, expected 1024x1024",
              file=sys.stderr)
        return 1

    digest = hashlib.sha256(data).hexdigest()
    print(f"entry.png: {len(data)} bytes, {width}x{height}")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
