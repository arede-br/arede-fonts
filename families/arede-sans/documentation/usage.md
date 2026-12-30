# Arede Sans: usage guide

This guide covers Arede Sans 1.000. The design was approved with version 0.004 and the name is final (Marcel, 2026-12-16).

## Which file to use

| Where | File | Folder |
| --- | --- | --- |
| Figma, browsers and design applications that support variable font axes | `AredeSans[wght].ttf` and `AredeSans-Italic[wght].ttf` (unhinted) | `fonts/variable/` |
| Word, PowerPoint, Excel, Keynote, Pages, InDesign, Illustrator, print and any application without axis support | 18 static fonts, such as `AredeSans-Regular.ttf` and `AredeSans-BoldItalic.ttf` | `fonts/ttf/` |
| Websites and web products | `AredeSans[wght].woff2`, `AredeSans-Italic[wght].woff2` and `arede-sans.css` | `fonts/webfonts/` |
| Variable fonts with hinting (ttfautohint), for technical comparison | the same variable fonts | `fonts/com-hinting/` |

All of them carry the same design. The static fonts come from the variable font, with the same outlines, metrics and OpenType features, and were checked against it. Install either the static fonts or the variable font on a computer, not both: their names collide.

## Installing

On macOS, open the `.ttf` files and click *Install Font*. On Windows, select the `.ttf` files, right-click and choose *Install*. Restart the application afterwards.

## Weights and names

Nine weights, roman and italic: Thin 100, ExtraLight 200, Light 300, Regular 400, Medium 500, SemiBold 600, Bold 700, ExtraBold 800, Black 900.

With the static fonts, Word and PowerPoint list `Arede Sans` with Regular, Italic, Bold and Bold Italic, and every other weight as its own family (`Arede Sans Light`, `Arede Sans SemiBold`, `Arede Sans Black` and so on). This is how those applications work, not a fault in the font.

## Web

```css
@import "arede-sans.css";
body { font-family: "Arede Sans", system-ui, sans-serif; font-weight: 400; }
h1   { font-weight: 800; }
.table { font-variant-numeric: tabular-nums; }
```

`arede-sans.css` declares both variable fonts with `font-weight: 100 900`. Each WOFF2 file is about 135 KB.

## OpenType features

`kern`, `mark`, `mkmk`, `ccmp`, `locl` (Romanian and Moldovan), `liga` (fi fl ff ffi ffl), `dlig`, `ss01`, `zero` (slashed zero), `tnum` (tabular figures) and `case` (forms for capitals). Figures are proportional by default. Coverage is extended Latin, 533 characters (Google Fonts Kernel, Core, Plus and Vietnamese), without Greek or Cyrillic.

## Points to watch

- Spacing comes from R13 and is tight, as in a display face. For small running text, use 12 px or more and generous line height.
- Hinting affects Windows only. It sharpens text from 12 to 14 px and makes no difference from 18 px up. The static fonts and the WOFF2 files are hinted; `fonts/variable/` is not.
- Three details in the heaviest weights were recorded and left as they are: the dense `ð` in Black, the small counters of `⁴` and `¼` from ExtraBold up, and the small hollow triangles in Black. Avoid those signs in those weights in prominent pieces.
- There is no `opsz` axis.
- Use only the original approved logomark. The font does not contain it.

## Changes to the design

The design is closed. Only problems of function, legibility, integrity or compatibility are corrected, and any correction that touches the character of the family goes back to Marcel.
