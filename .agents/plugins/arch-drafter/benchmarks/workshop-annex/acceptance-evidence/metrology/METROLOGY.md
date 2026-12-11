# Hatch metrology (E5/E6 evidence)

Windows render at 0.8 px/mm (3000x2000 mm -> 2400x1600 px).
Factor = src_pitch / (builtin_base x nominal_scale).
Origin = src_phase - origin0_phase (family-corrected for ANSI33).

### g2-main33 (ANSI33 s120 -> s1524, angle 45)
- window 3000,-24000,6000,-22000
- src adjacent 190.0 / same-family 380.0 mm; builtin nominal same-family 30.0 mm; factor 12.667.
- derived origin [-42.5, 20.0] vs FIX table [-43.0, 20.0] -> EQUIV (mod 380.0, tolerance +-20 mm).
- R4 central 1000 mm: src 6 / final 6 -> PASS.

- hires trip t0/t1 (t1 collapses 0.5px straddle) -> see PNGs.
### g1-main33 (ANSI33 s120 -> s1524, angle 45)
- window 3000,800,6000,2800
- src adjacent 190.0 / same-family 380.0 mm; builtin nominal same-family 30.0 mm; factor 12.667.
- derived origin [-25.0, -23.0] vs FIX table [-25.5, -23.0] -> EQUIV (mod 380.0, tolerance +-20 mm).
- R4 central 1000 mm: src 5 / final 5 -> PASS.

- hires trip t0/t1 (t1 collapses 0.5px straddle) -> see PNGs.
### roofWE32 (ANSI32 s100 -> s1270, angle 45)
- window 16000,5000,19000,7000
- src adjacent 317.4 / same-family 476.2 mm; builtin nominal same-family 37.5 mm; factor 12.699.
- derived origin [51.2, 0] vs FIX table [50.7, 0.0] -> EQUIV (mod 476.2, tolerance +-20 mm).
- R4 central 1000 mm: src 4 / final 4 -> PASS.

- hires trip t0/t1 (t1 collapses 0.5px straddle) -> see PNGs.
### roofMID32 (ANSI32 s100 -> s1270, angle 45)
- window 60000,1500,63000,3500
- src adjacent 317.4 / same-family 476.2 mm; builtin nominal same-family 37.5 mm; factor 12.699.
- derived origin [-215.0, 0] vs FIX table [260.7, 0.0] -> EQUIV (mod 476.2, tolerance +-20 mm).
- R4 central 1000 mm: src 4 / final 4 -> PASS.

- hires trip t0/t1 (t1 collapses 0.5px straddle) -> see PNGs.
### rearW33 (ANSI33 s200 -> s2540, angle 45)
- window 5000,1000,8000,3000
- src adjacent 317.6 / same-family 635.2 mm; builtin nominal same-family 50.0 mm; factor 12.704.
- derived origin [-45.0, -34.0] vs FIX table [-45.0, -34.0] -> EQUIV (mod 635.2, tolerance +-20 mm).
- R4 central 1000 mm: src 3 / final 3 -> PASS.

- hires trip t0/t1 (t1 collapses 0.5px straddle) -> see PNGs.
### frontW33 (ANSI33 s200 -> s2540, angle 45)
- window 15000,1000,18000,3000
- src adjacent 317.5 / same-family 635.0 mm; builtin nominal same-family 50.0 mm; factor 12.7.
- derived origin [-45.0, 25.0] vs FIX table [-45.0, 25.0] -> EQUIV (mod 635.0, tolerance +-20 mm).
- R4 central 1000 mm: src 3 / final 3 -> PASS.

- hires trip t0/t1 (t1 collapses 0.5px straddle) -> see PNGs.
### porch33 (ANSI33 s120 -> s1524, angle 45)
- window 60000,3500,63000,5500 band y3550..4650
- src adjacent 190.0 / same-family 380.0 mm; builtin nominal same-family 30.0 mm; factor 12.667.
- derived origin [207.5, -71.0] vs FIX table [-173.7, -70.0] -> EQUIV (mod 380.0, tolerance +-20 mm).
- R4 central 1000 mm: src 5 / final 5 -> PASS.

- hires trip t0/t1 (t1 collapses 0.5px straddle) -> see PNGs.
## Count-only zones (FIX origin is default; pitch/factor/counts only)
### lineFront (LINE s20 -> s152, angle 45, count-only)
- window -300,5600,2700,7600 scan row; src perp 19.02 mm; builtin nominal 2.5 mm; factor 7.608.
- R4 central 1000 mm: src 38 / final 39 -> PASS.

### g2trim37 (ANSI37 s25 -> s317.5, angle 0, count-only)
- window 3000,-26200,6000,-24200 scan row; src perp 39.74 mm; builtin nominal 3.125 mm; factor 12.717.
- R4 central 1000 mm: src 36 / final 36 -> PASS.

### ground33 (ANSI33 s20 -> s508, angle 0, count-only)
- window 58500,5500,61500,7500 scan vprof; src perp 127.28 mm; builtin nominal 5.0 mm; factor 25.456.
- R4 central 1000 mm: src 9 / final 9 -> PASS.

## R4 summary
- g2-main33: src 6 / final 6 -> PASS
- g1-main33: src 5 / final 5 -> PASS
- roofWE32: src 4 / final 4 -> PASS
- roofMID32: src 4 / final 4 -> PASS
- rearW33: src 3 / final 3 -> PASS
- frontW33: src 3 / final 3 -> PASS
- porch33: src 5 / final 5 -> PASS
- lineFront: src 38 / final 39 -> PASS
- g2trim37: src 36 / final 36 -> PASS
- ground33: src 9 / final 9 -> PASS

## Hires t0/t1 red table (F3; red-only = source pixels with no gen match)

| zone | t0 red | t1 red | reading |
|---|---|---|---|
| g2-main33 | 14 | 0 | 1px straddle collapse |
| g1-main33 | 4279 | 0 | 1px straddle collapse |
| roofWE32 | 0 | 0 | pixel-identical |
| roofMID32 | 18 | 0 | 1px straddle collapse |
| rearW33 (window 5000..8000) | 1563 | 1545 | flat: left-edge non-hatch content (MUDST L1 ticks x5000..5300 + one r30 leader circle at (4999,2350)); hatch itself collapses, see clean re-measure below |
| rearW33clean (window 5500..8500) | 0 | 0 | clean re-measure excludes x<5300: red 0 at t0 (metro-rearW33clean-*.png) |
| frontW33 | 16 | 0 | 1px straddle collapse (final lines 2px-straddle src 1px; WCS identical) |
| porch33 full window | 21563 | 13618 | persists: top-half L1 swamp interior (spans >>2px, by design) |
| porch33 hatch band y3550..4650 | 7469 | 0 | band-only re-measure collapses (metro-porch33-band-trip[-t1].png) |
| lineFront | 8509 | (n/a, t0 only) | count zone; R4 38/39 PASS; residual = 1px straddle + strip-edge annotations |
| g2trim37 | 14639 | (n/a, t0 only) | count zone; R4 36/36 PASS; t0 diff-ratio 0.1017 |
| ground33 | 1329 | (n/a, t0 only) | count zone post-fix-up-6; R4 9/9 PASS |

No blanket claim is made: every residual above is itemized. No multi-px hatch
misalignment remains in any zone; the two flat residuals (rearW orig window,
porch full window) are non-hatch window content, each re-measured clean.
