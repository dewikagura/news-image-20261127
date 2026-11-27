#!/usr/bin/env python3
"""Entry program for news-image-20261127 (v2).

The finished front page ships in this repository as entry.png. This
program checks that the picture is a real PNG inside the competition
limits (at most 1 MiB, at most 1024 by 1024 pixels) and copies it into
the grader's output directory. It uses only the Python standard
library, reads nothing outside this repository, writes nothing
outside the output directory, and needs no network.
"""

import os
import shutil
import struct
import sys

LIMIT_BYTES = 1048576
LIMIT_SIDE = 1024
ARTWORK = "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_size(path):
    """Read (width, height) out of a PNG file's IHDR chunk.

    Raises ValueError when the file is not a PNG or is too short to
    hold a header.
    """
    with open(path, "rb") as handle:
        head = handle.read(33)
    if len(head) < 33 or head[:8] != PNG_MAGIC:
        raise ValueError("%s is not a PNG file" % ARTWORK)
    if head[12:16] != b"IHDR":
        raise ValueError("%s has no IHDR chunk" % ARTWORK)
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, ARTWORK)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        nbytes = os.path.getsize(source)
    except OSError as exc:
        print("cannot stat %s: %s" % (ARTWORK, exc), file=sys.stderr)
        return 1
    if nbytes > LIMIT_BYTES:
        print("%s is %d bytes, over the 1 MiB limit" % (ARTWORK, nbytes),
              file=sys.stderr)
        return 1
    try:
        width, height = read_png_size(source)
    except (OSError, ValueError) as exc:
        print("cannot read %s: %s" % (ARTWORK, exc), file=sys.stderr)
        return 1
    if width > LIMIT_SIDE or height > LIMIT_SIDE:
        print("%s is %dx%d, over the 1024x1024 limit"
              % (ARTWORK, width, height), file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, ARTWORK)
    shutil.copyfile(source, target)
    if os.path.getsize(target) != nbytes:
        print("copy of %s came out short" % ARTWORK, file=sys.stderr)
        return 1
    print("wrote %s (%dx%d, %d bytes) to %s"
          % (ARTWORK, width, height, nbytes, out_dir))
    return 0


if __name__ == "__main__":
    sys.exit(main())
