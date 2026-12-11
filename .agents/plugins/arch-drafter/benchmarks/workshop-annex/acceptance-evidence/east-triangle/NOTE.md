# East-triangle 37 fix evidence (E8/F4, fix-up-4)

Fix: blind rectangle 37 -> triangle 37 (vertices (90000.1,5935.0),
(90000.1,0.0), (105300.3,0.0)), ANSI37 s25 nominal -> engine 317.5.

## Dual-scale reading (do not mix)

- Crop scale (this dir src/before/after PNGs): window 90000,-500,106000,6500
  (16000x7000 mm in 2400px) = 6.7 mm/px. Here 37 pitch 39.7 mm ~= 6 px:
  individual crosshatch lines are visible, so origin phase (intentionally
  default) shows as red+blue pairs. This scale judges SHAPE (triangle vs
  rectangle), not line phase.
- Full-sheet scale (acceptance triptych/front-elevation.png): 46 mm/px.
  Here 37 pitch 39.7 mm < 1 px: both sides render the triangle interior as
  grey fill regardless of phase. This scale judges acceptance parity.
  See fullsheet-east-diff.png (crop of the full-sheet DIFF panel): triangle
  interior white/grey (both), 33 verticals white with 1px fringes.

## Before / after at crop scale (tolerance 0)

- before (rectangle 37): ref-only 346489, gen-only 645731, both 176725,
  diff-ratio 0.8488 (`trip-before.png`).
- after (triangle 37): ref-only 347158, gen-only 324441, both 176056,
  diff-ratio 0.7923 (`trip-after.png`).
- Gen-only halves (645731 -> 324441): the wrong upper-right rectangle fill
  is gone. Residual budget (after): triangle area 45.4M mm2 x 37 line density
  2/39.7/mm = ~2.29M mm of line = ~343k px at 6.7 mm/px per side; unaligned
  phase (origin default by design) renders them as red+blue pairs ~= 2x343k
  = 686k observed 671k (347158+324441). Remainder = 33 1px straddle (proved
  identical WCS in metrology frontW33) + font/leader glyph pixels. No shape
  residual remains.

## R4 boundary (triangle ring, 0 mm)

- Source loop vertices (HATCH header + LWPOLYLINE 4B1, clean pre-78 read):
  (90000.14, 5935.0), (90000.14, 0.0), (105300.25, 0.0).
- Blind ring (A-HATCH closed PL 8429): (90000.1, 5935.0), (90000.1, 0.0),
  (105300.3, 0.0). Deviation <= 0.05 mm -> 0 mm. R4 boundary: PASS.
- Blind hatch 842A: ANSI37, scale 317.5, angle 0, 1 loop. Present: yes.

Files: src.png, before.png, after.png, trip-before.png, trip-after.png,
fullsheet-east-diff.png (acceptance-scale white-triangle proof).
