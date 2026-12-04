#!/usr/bin/env python3
"""News-image entry for 4 December 2026 (Python 3.13, standard library only).

The image is the entry.png beside this file, drawn in code by draw.py at
build time. This program just copies it to the output directory, so both
grader runs write the same bytes.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(data):
    """Width and height from a PNG's IHDR or a JPEG's first frame header."""
    png_sig = b"\x89PNG\r\n\x1a\n"
    if len(data) >= 24 and data[:8] == png_sig and data[12:16] == b"IHDR":
        width, height = struct.unpack(">II", data[16:24])
        return width, height
    if len(data) < 3 or data[0] != 0xFF or data[1] != 0xD8 or data[2] != 0xFF:
        return None
    at = 2
    while at + 9 <= len(data) and data[at] == 0xFF:
        marker = data[at + 1]
        if marker == 0xFF:
            at += 1
        elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
            at += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height = (data[at + 5] << 8) | data[at + 6]
            width = (data[at + 7] << 8) | data[at + 8]
            return width, height
        elif marker == 0xD9 or marker == 0xDA:
            return None
        else:
            at += 2 + ((data[at + 2] << 8) | data[at + 3])
    return None


def picture_refusals(path):
    """Each gate limit the picture at `path` is past, one line each."""
    with open(path, "rb") as fh:
        head = fh.read(4 * 1024 * 1024)
    size = os.path.getsize(path)
    name = os.path.basename(path)
    found = []
    dims = picture_size(head)
    if size > MAX_BYTES:
        found.append(f"picture cap: {name} is {size:,} bytes (max {MAX_BYTES:,})")
    if dims is None:
        found.append(f"picture: {name} is neither a PNG nor a JPEG whose size "
                      "can be read (by its first bytes, whatever its name says)")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        found.append(f"picture cap: {name} is {dims[0]}x{dims[1]} pixels "
                     f"(max {MAX_WIDTH}x{MAX_HEIGHT})")
    elif dims[0] < 1 or dims[1] < 1:
        found.append(f"picture cap: {name} is {dims[0]}x{dims[1]} pixels (min 1x1)")
    if not found:
        return []
    facts = f"{size:,} bytes" if dims is None else f"{size:,} bytes, {dims[0]}x{dims[1]} pixels"
    lines = [f"main.py: copied {name} ({facts}), but the gate refuses it "
             f"({len(found)} reason{'s' if len(found) != 1 else ''}):"]
    lines += [f"  {line}" for line in found]
    return lines


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))
    for line in picture_refusals(source):
        print(line, file=sys.stderr)


if __name__ == "__main__":
    main()
