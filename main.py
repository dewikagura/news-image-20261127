#!/usr/bin/env python3
"""Entry program for news-image-20261127.

Copies the front-page image entry.png from this repository into the
output directory, after checking it is a real PNG within the limits:
at most 1 MiB and at most 1024 by 1024 pixels. Standard library only,
so it runs in the grader's sandbox with no network and no installs.
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_SIDE = 1024
SOURCE_NAME = "entry.png"


def png_dimensions(path):
    """Return (width, height) from a PNG header, or None if not a PNG."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if header[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        size = os.path.getsize(source)
    except OSError as exc:
        print("cannot read %s: %s" % (SOURCE_NAME, exc), file=sys.stderr)
        return 1
    if size > MAX_BYTES:
        print("%s is %d bytes, over the 1 MiB limit" % (SOURCE_NAME, size),
              file=sys.stderr)
        return 1
    dims = png_dimensions(source)
    if dims is None:
        print("%s is not a PNG file" % SOURCE_NAME, file=sys.stderr)
        return 1
    width, height = dims
    if width > MAX_SIDE or height > MAX_SIDE:
        print("%s is %dx%d, over the 1024x1024 limit"
              % (SOURCE_NAME, width, height), file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, SOURCE_NAME))
    print("wrote %s (%dx%d, %d bytes) to %s"
          % (SOURCE_NAME, width, height, size, out_dir))
    return 0


if __name__ == "__main__":
    sys.exit(main())
