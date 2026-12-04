#!/usr/bin/env python3
"""make.fun news-image-20261204 entry (Python 3.13, standard library only).

Copies the entry.png beside this file to /output/entry.png (or to
$MAKEFUN_OUTPUT_DIR outside the grader). The image sums up the world news
of Friday 4 December 2026; see README.md for the stories and sources.
The gate takes a whole PNG or JPEG of at most 1 MiB and 1024x1024 pixels;
this program names any limit the picture is past on stderr, so a local run
shows it before submission.
"""
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
MAX_BYTES = 1_048_576
MAX_W = 1024
MAX_H = 1024


def png_size(data: bytes):
    """(width, height) from a PNG's IHDR, or None if not a PNG."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", data[16:24])


def jpeg_size(data: bytes):
    """(width, height) from a JPEG's first frame header, or None."""
    if len(data) < 3 or data[0:3] != b"\xff\xd8\xff":
        return None
    at = 2
    while at + 9 <= len(data) and data[at] == 0xFF:
        marker = data[at + 1]
        if marker == 0xFF:
            at += 1
        elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
            at += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", data[at + 5:at + 9])
            return width, height
        elif marker in (0xD9, 0xDA):
            return None
        else:
            at += 2 + struct.unpack(">H", data[at + 2:at + 4])[0]
    return None


def refusals(path: Path) -> list[str]:
    data = path.read_bytes()
    found = []
    if len(data) > MAX_BYTES:
        found.append(f"picture cap: {path.name} is {len(data):,} bytes (max {MAX_BYTES:,})")
    size = png_size(data) or jpeg_size(data)
    if size is None:
        found.append(f"picture: {path.name} is neither a PNG nor a JPEG whose size can be read")
    elif size[0] > MAX_W or size[1] > MAX_H:
        found.append(f"picture cap: {path.name} is {size[0]}x{size[1]} pixels (max {MAX_W}x{MAX_H})")
    elif size[0] < 1 or size[1] < 1:
        found.append(f"picture cap: {path.name} is {size[0]}x{size[1]} pixels (min 1x1)")
    return found


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, out_dir / "entry.png")
    problems = refusals(SRC)
    if problems:
        size = SRC.stat().st_size
        print(f"main.py: copied entry.png ({size:,} bytes), but the gate refuses it "
              f"({len(problems)} reason{'s' if len(problems) != 1 else ''}):", file=sys.stderr)
        for line in problems:
            print(f"  {line}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
