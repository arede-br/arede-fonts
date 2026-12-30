#!/usr/bin/env python3
"""Requires every TTF and OTF of a family to carry the version being released.

Usage: check_font_version.py <fonts folder> <version>

Reads head.fontRevision with the standard library only, so the release job installs nothing.
"""
import struct
import sys
from pathlib import Path

FOLDERS = ("variable", "ttf", "otf")


def font_version(path):
    data = Path(path).read_bytes()
    for i in range(struct.unpack(">H", data[4:6])[0]):
        tag, _, offset, _ = struct.unpack(">4sIII", data[12 + 16 * i:28 + 16 * i])
        if tag == b"head":
            return "%.3f" % (struct.unpack(">i", data[offset + 4:offset + 8])[0] / 65536)
    sys.exit(f"STOP: {path} has no head table")


def main():
    folder, version = Path(sys.argv[1]), sys.argv[2]
    files = [p for d in FOLDERS for p in sorted((folder / d).glob("*.[to]tf"))]
    wrong = [f"{p.name} is {font_version(p)}" for p in files if font_version(p) != version]
    if wrong or not files:
        sys.exit(f"STOP: the fonts are not version {version}\n" + "\n".join(wrong))
    print(len(files), "fonts are version", version)


if __name__ == "__main__":
    main()
