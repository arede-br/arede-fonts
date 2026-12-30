#!/usr/bin/env python3
"""Requires rebuilt fonts to match the committed ones, table by table.

Usage: check_committed_fonts.py <committed fonts folder> <rebuilt fonts folder>

The head table is left out because it carries the build date and the checksum.
"""
import sys
from pathlib import Path

from fontTools.ttLib import TTFont

SKIP = {"head", "GlyphOrder"}


def fonts(folder):
    return {p.relative_to(folder) for p in folder.rglob("*") if p.suffix in (".ttf", ".otf", ".woff2")}


def main():
    committed, rebuilt = Path(sys.argv[1]), Path(sys.argv[2])
    new = fonts(rebuilt)
    old = {p for p in fonts(committed) if p.parts[0] != "historico"}
    new = {p for p in new if p.parts[0] != "historico"}
    problems = [f"{p}: only in one of the folders" for p in sorted(old ^ new)]
    for p in sorted(old & new):
        a, b = TTFont(committed / p), TTFont(rebuilt / p)
        tables = (set(a.keys()) | set(b.keys())) - SKIP
        problems += [f"{p}: {t}" for t in sorted(tables)
                     if t not in a or t not in b or a.getTableData(t) != b.getTableData(t)]
    if problems or not old:
        sys.exit("STOP: rebuilt fonts differ from the committed ones\n" + "\n".join(problems))
    print(len(old), "fonts rebuilt identical to the committed ones")


if __name__ == "__main__":
    main()
