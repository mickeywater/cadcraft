# West-band 37 non-render evidence (F1; rear window 10000,5200,13000,5800)

Claim: source HATCH #10 (ANSI37 s25 on 建-幕墙, loop quad
(31285.1,5935.0)/(-300.2,5935.0)/(-300.2,5000.0)/(-235.2,5000.0)) renders
EMPTY in the engine; blind correctly omits any 37 fill in this band
(3D4A stays deleted).

## Files (this dir)

- src.png: source re-render, 46541 bytes. Interior shows vertical ANSI33
  lines only, no 37 crosshatch.
- final.png: blind-final re-render (no 3D4A), 44040 bytes. Same content.
- trip.png (t0): ref-only 7728, gen-only 21989, both 22577, diff-ratio 0.5683.
  No crosshatch on either side; residual = 0.5px line straddle (blue fringe
  beside white core, same mechanism as metrology rearW33) + annotation
  1px effects. File-size parity (46.5K vs 44.0K) corroborates: a rendered
  37 band would add ~280K (cf. pre-delete gen render at 324660 bytes).
- trip-t1.png: t1 red 6737 (ticks/annotations), hatch straddle collapses.
- with37-wrong.png: pre-delete blind render WITH rectangular 3D4A, 324660 bytes
  (7x src size; dense crosshatch over the band) — the defect that justified
  deletion.

## Counter-check (small strips DO render)

Source HATCH #11 (two strips (3765.1,0,4600.2,53.7) + (400.0,0,1235.1,91.2))
renders normally (strip11-src.png / strip11-gen.png in this dir, window
200,-300,1500,500; crosshatch band visible in both); blind counterparts
restored in fix-up-5 (PL 7425/7424 + hatch 7426/8579, 317.5/0). The strips also
read white-equivalent in the versioned rear final triptych (no blue block at
either strip).

Conclusion: west-band 37 = omit (SUP-ELEV-REAR 不画行); strips = draw.
