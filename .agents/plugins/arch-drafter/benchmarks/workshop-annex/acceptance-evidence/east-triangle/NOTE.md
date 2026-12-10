# East-triangle 37 fix evidence (E8, fix-up-4)

Window: front-elevation 90000,-500,106000,6500 (2400x1600 px).

## Before / after (src vs blind, tolerance 0)

- before (blind rectangle 37): ref-only 346489, gen-only 645731, both 176725,
  diff-ratio 0.8488 (`trip-before.png`).
- after (blind triangle 37): ref-only 347158, gen-only 324441, both 176056,
  diff-ratio 0.7923 (`trip-after.png`).
- Reading: gen-only halves (645731 -> 324441): the wrong upper-right
  rectangle fill is gone; the triangle shape now matches (white in full-sheet
  diff). Residual is NOT shape: 37 crosshatch phase (origin intentionally
  default; 39.7 mm pitch is sub-pixel at the 46 mm/px acceptance scale),
  1px font/leader effects, and annotation glyphs. Full-sheet front diff-ratio
  moved 0.3153 -> 0.2579 on this fix alone.

## R4 boundary (triangle ring, 0 mm)

- Source loop vertices (HATCH header + LWPOLYLINE 4B1, clean pre-78 read):
  (90000.14, 5935.0), (90000.14, 0.0), (105300.25, 0.0).
- Blind ring (A-HATCH closed PL 8429): (90000.1, 5935.0), (90000.1, 0.0),
  (105300.3, 0.0). Deviation <= 0.05 mm -> 0 mm. R4 boundary: PASS.
- Blind hatch 842A: ANSI37, scale 317.5, angle 0, 1 loop. Present: yes.

Files: src.png (source render), before.png (rectangle), after.png (triangle),
trip-before.png, trip-after.png.
