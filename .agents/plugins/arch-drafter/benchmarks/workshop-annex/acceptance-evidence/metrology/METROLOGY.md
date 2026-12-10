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
## R4 summary
- g2-main33: src 6 / final 6 -> PASS
- g1-main33: src 5 / final 5 -> PASS
- roofWE32: src 4 / final 4 -> PASS
- roofMID32: src 4 / final 4 -> PASS
- rearW33: src 3 / final 3 -> PASS
- frontW33: src 3 / final 3 -> PASS
- porch33: src 5 / final 5 -> PASS

## Addendum: porch hatch-band trips (manual, same PNGs cropped to y3550..4650)

Full-window porch trips include the L1 swamp zone (top half, red by design).
Band-only trips (metro-porch33-band-trip.png, t0/t1):

- t0: ref-only 7469, gen-only 8961, both 9824, diff-ratio 0.6258.
- t1: ref-only 0, gen-only 25574, both 17293. Red -> 0: every source hatch
  pixel lies within 1 px of a generated pixel (0.5px straddle collapse).
  t1 diff-ratio stays high by construction (dilated gen inflates blue);
  the 1px-evidence metric is red-only -> 0, not the ratio.
