# How Arede Display 1.0 was derived

Historical record, not part of the build. These scripts turned the Arede Grotesk 1.1 source into
the Arede Display 1.0 source: they draw the 30 new glyphs from the geometry of the hooked r
(`a2.py`, `redondo.py`, `harmonia.py`, `harmonia2.py`, `caps.py`, …), write them into a copy of
the Grotesk UFO, recentre the marks of the composed glyphs, give j the dot of i, keep the mark
anchors, and set the new names and metadata (`make_display.py`).

To run it again you need a clone of aredebr/arede-grotesk at v1.1.0 next to this repository
(`make_display.py` and `study.py` read `../arede-grotesk/sources/AredeGrotesk-Regular.ufo`):

```sh
python3 scripts/derivation/make_display.py sources/AredeDisplay-Regular.ufo
```

From 1.0 on, `sources/AredeDisplay-Regular.ufo` is the source of truth; edit it directly.

The aredebr/arede-grotesk repository is no longer available, so the 1.0 derivation cannot be run again. `AredeGrotesk-Regular.woff2`, in this folder, is the compiled Arede Grotesk 1.1 that the Arede Display specimen used, kept as a record under the same license.
