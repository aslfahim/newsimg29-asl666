#!/usr/bin/env python3
"""Entrypoint for the news-image-20261129 entry (@asl666, TELEGRAM WIRE).

Stdlib-only: the grader runs this in a bare Python 3.13 image with no
third-party packages, so this file imports nothing beyond the standard
library. It copies the pre-rendered entry.png (drawn by gen_image.py,
committed in this repo) into $MAKEFUN_OUTPUT_DIR, after verifying the
PNG magic bytes, the IHDR dimensions (at most 1024x1024) and the
1 MiB size cap. It writes exactly the same bytes on every run.
"""
import os
import shutil
import struct
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
MAX_BYTES = 1048576
MAX_DIM = 1024


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return fail("MAKEFUN_OUTPUT_DIR is not set")
    if not os.path.isfile(SOURCE):
        return fail("entry.png missing next to main.py")
    with open(SOURCE, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        return fail("entry.png is %d bytes, over the 1 MiB cap" % len(data))
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return fail("entry.png does not start with PNG magic bytes")
    if len(data) < 33 or data[12:16] != b"IHDR":
        return fail("entry.png has no IHDR chunk where expected")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        return fail("entry.png is %dx%d, over the 1024x1024 cap"
                    % (width, height))
    if data[-12:] != b"\x00\x00\x00\x00IEND\xaeB`\x82":
        return fail("entry.png has no IEND trailer")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(target, "wb") as handle:
        handle.write(data)
    # Re-read the copy and confirm it is byte-identical to the source,
    # so a partial write can never pass as a successful run.
    with open(target, "rb") as handle:
        written = handle.read()
    if written != data:
        return fail("copy of entry.png does not match the source bytes")
    print("wrote %s (%dx%d, %d bytes)" % (target, width, height, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
