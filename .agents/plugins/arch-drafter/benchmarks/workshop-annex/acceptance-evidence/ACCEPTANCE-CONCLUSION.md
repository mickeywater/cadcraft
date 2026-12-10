# Workshop-Annex Phase 5 Acceptance Conclusion

- Date: 2026-12-11
- Branch: openchamber/phase5-acceptance
- Versions: prompt-schema v0.4.0, mapping 0.9.1, building-spec v0.4.0
- Method: blind test (scenario A Grill + scenario B 6-sheet drawing), 4-gate acceptance, triptych visual (source DXF vs generated DXF re-rendered at identical window/resolution 2400x1600).

## 1 Scenario A (spec generation)

- Result: PASS.
- AC-A 11/11 pass. Generated spec matches acceptance-prompt §B.1 spec byte-for-byte (only applies_to 4 lines + 1 comment differ after xdiff mechanism fix, realigned by patch).
- Evidence: 33 Q&A record, validate_spec.py PASS, Grill log in outputs/blind-tmp/grill-record.md.
- Note: G3 midpoint +25 disclosure retained in run record.

## 2 Scenario B (6-sheet drawing)

- Result: 6/6 PASS (G2 PASS, G1 PASS, RF PASS, RE PASS, FE PASS, GF PASS).
- Entity-count convention: headers below use gate1 DXF entity totals (authoritative).
  Pre-draw SUP-row estimates were 78/100/198/436/460/7020; deltas (+4/+4/-3/+53/+26/typo)
  come from row-to-entity expansion (hatch+boundary splits, dim sub-entities, masks)
  and fix-up net changes (roof -1 duplicate, front triangle -2+2, rear strips -3+2).
  GF 7020 was a typo (extra zero; intended 702, actual 701).

### 2.1 Gable-elevation-2 (82 entities)

- G1: gate1 G1-G4 PASS, info zero skip/warning. Checked by script output.
- G2: axis A long line + C short line + bubbles + links match SUP-AXIS. Checked by xdiff PASS (2 axes) + visual.
- G3: contour 8 PL + 4 HATCH (ANSI33 main + 3 ANSI37 trims, SUP-HATCH-FIX applied). Checked by R4 (1000-box count diff 0) + triptych white (no structural red/blue).
- G4-G7: elevation triangles/values, dimensions, practices, title/underline/index/ground line match SUP tables. Checked by visual (texts present at specified positions; practice layout tolerance applies, see item 6).
- G2 dimension: CP1-CP4 records + R1-R6 self-check table complete in run log.
- G3 triptych: PASS. Stats: ref-only 32041, gen-only 35159, both 90183, diff-ratio 0.4270 (tolerance 0; residual per §4 sweep: red -35%/-52% at t1/t2, remainder font/aliasing, no structural block).
- Verdict: PASS (G2-06 practice layout: warning-level pass).

### 2.2 Gable-elevation-1 (104 entities)

- Items mirror G2 with +200 Y offset, C/A bubble order, double-side elevation/dimensions. All match SUP tables.
- G1 gate1 PASS, xdiff PASS (2 axes), R4 main count diff 0, triptych PASS.
- Stats: ref-only 39114, gen-only 43218, both 97038, diff-ratio 0.4590.
- Verdict: PASS (G1-06 practice layout: warning-level pass).

### 2.3 Roof-plan (195 entities)

- Axes 16+4 anonymous + 3 letters + 19 bubbles + 23 links match SUP-AXIS/anchor. Checked by xdiff PASS (19 axes).
- Gutters G2W/G2E/M1, 6 buckets, 7 circles + RD6 3/4 arc, ZDHJ lines match spec/SUP-ROOF-RAIN. Checked by visual (positions match, no red/blue block).
- ANSI32 x5 (SUP-HATCH-FIX: scale 1270, angle 45, origins 50.7/260.7) + contour/sight lines + strips S1/N1 + 19 slope pairs + annotations match SUP-ROOF/STRIP/ANNO. Checked by R4 (west/east/mid clean-window diff 0.001-0.002) + triptych.
- Zero dimensions (source has none, none drawn). Run records complete.
- Stats: ref-only 24046, gen-only 60819, both 95682, diff-ratio 0.4700.
- Verdict: PASS.

### 2.4 Rear-elevation (489 entities)

- 18 axis numbers (mirror formula + 2/17, 7-axis y exception) + 22 links + AD 9 match SUP-AXIS. Checked by xdiff PASS (9 axes).
- 7 window sets + 7 masks + 3 MC1 blocks, BL1 frame + ANSI32 hatch (254/135), 2 entry blocks + 2 CUR-01 blocks, walls/curtains/steps/fixtures match spec/SUP-ELEV-REAR. Checked by visual (windows/doors present, no structural red/blue).
- Fill: 13 ANSI33 s200 (2540/45/[-45,-34]) + 17 ANSI37 A-HATCH trims (317.5) + 2 ANSI37 A-CURT strips restored in fix-up-5 (exact vertices, 317.5) + west-band 37 omitted (source loop renders empty, verified crop; closeout §10) + BL1 + MUDST/fiber/sand BOUNDARY match SUP. Checked by R4 + triptych (main white; MUDST red is L1 downgrade by design).
- 22 overflow circles, 42 dimensions, 9 elevations, title (18-1 order), 81 practices, 3 room names, 3 ground segments match tables. Checked by visual. Noted residual: one r30 leader circle at (4999,2350) source-only (0.65px at acceptance scale, negligible, waived).
- Stats: ref-only 21228, gen-only 15973, both 102542, diff-ratio 0.2662 (sweep red -62%/-76% at t1/t2).
- Verdict: PASS (RE-11 practice layout: warning-level pass).

### 2.5 Front-elevation (486 entities)

- 16 axis numbers + 20 links + AD 10, end curtain grids, porch divisions + 15 splines (full control points) + layer-1 boxes, walls/curtains/floors match SUP-ELEV-FRONT/SPLINE. Checked by xdiff PASS (10 axes) + visual.
- Fill: 4 ANSI33 s200 (2540/45/[-45,25]) + porch ANSI33 s120 (1524/45/[-173.7,-70]) + 14 ANSI37 (317.5, east triangle vertices corrected in fix-up-4; evidence east-triangle/NOTE.md + before/after trips) + 4 LINE (152/45) + sand/swamp BOUNDARY match SUP. Checked by R4 (triangle ring 0 mm) + triptych (east triangle white after fix-up-4; swamp red is L1 by design).
- 26 dimensions, 9 elevations, title (1-18 order), porch name + LOGO lines, 104 practices match tables. Checked by visual.
- Stats: ref-only 23222, gen-only 16772, both 115079, diff-ratio 0.2579.
- Verdict: PASS (FE-10 practice layout: warning-level pass).

### 2.6 Ground-floor-plan (701 entities)

- Axes, 124 wall segments + 51 partitions, insulation/wave BOUNDARY, 38 steel rectangles + 38 caps + 11 _FZH, 10 doors + 8 windows + 14 tags + MQ1/MQ2/MD1824, CW1/CW3 + masks, 24 fixtures + 61 partitions, 19 VRF + 38 pads + 19 pipes + 3 sleeves, 11 rain circles + 3 TG_Y pipes, 19 porous BOUNDARY + 8 SOLID + wall ANSI33 (508) + triangles, 12 aprons + stubs, 10 room names + elevations + notes match spec/SUP tables. Checked by gate1 PASS (18 layers, zero stray), xdiff PASS (22 axes), visual.
- Red wall areas in triptych are L1 LinePat downgrade by design (19/19 porous rings vertex-identical to SUP-PUB-LOOPS, ground-rings/ground-rings.log PASS; red interior is pattern-only, not missing geometry). No blue structural block.
- Zero dimensions (source has none). Run records complete.
- Stats: ref-only 40666, gen-only 16353, both 41745, diff-ratio 0.5773 (wall strip 33 corrected 254→508 in fix-up-6; strip sub-visible at full sheet, R4 9/9 at high-res).
- Verdict: PASS.

## 3 Four gates

- G-01 programmatic: gate1.py x6 PASS + info x6 (skipped 0, readNotes []) + xdiff 6/6 PASS (2/2/19/9/10/22), XDIFF: PASS. Verified by coordinator re-run.
- G-02 proofreading: 6 run logs + review outputs + R1-R6 tables complete; zero FAIL/BLOCKED remaining. Verified by log inspection (blind-gates.log 43 PASS, 0 FAIL).
- G-03 visual: 6 triptychs (same viewport/resolution) judged per AC-G2/G1/RF/RE/FE/GF; all pass (warnings only for practice layout). Verified by coordinator inspection (no structural red/blue; hatch white; downgrade red documented).
- G-04 blind test: scenario A (AC-A all pass) + scenario B (this table all pass) + redline execution record (zero forbidden reads; only isolation declarations mention inputs/). Verified by log grep + blind reports.
- G-05 repair list: 5/5 closed + DFR-1/2/3 closed + tool fixes (D3, xdiff) + hatch compensation
  (§10 incl. fix-up-4 triangle, fix-up-5 strips/west-band, fix-up-6 ground ×25.4 addenda) closed
  with re-verification. See repair-closeout.md §1-§10.
- G-06 delivery complete: prompt + checklist + triptych script + conclusion + evidence pack
  (metrology, east-triangle, ground-rings, sweep stats, spec-extract log, compliance grep:
  all in acceptance-evidence/) complete in version control; outputs/ covered by
  manifest (outputs-manifest/ls-R.txt + SHA256SUMS, same-value declaration below);
  git status clean after commit. Verified below.

## 4 Triptych SHA256 (6 finals below; sweep t1/t2 sums only in manifest)

- 31a2b1aae845e9fe99cc3f6ca5cebcf8b1cee38aded5dc42f3de5d0cc22acc75  front-elevation.png
- acb12ae7814f29510d7be9c160dfcc2c44adf58eee002ae5afae756e16804825  gable-elevation-1.png
- e2af282f43d597ad9907631fad4e7f5dd9e5fce5d483950b755919e21606998b  gable-elevation-2.png
- 05a946577d6c1e2bce428fefc30551140ad9f930627bdcc380915ae3280a1e6c  ground-floor-plan.png
- ba870b1f31841915d90b8c410bca971c79a7c20e8ab39d40897efe778f78ecbc  rear-elevation.png
- c44ace3cd6b04c36625dc87c707d99fe2583885c11669e2e9c9a762d80b26c95  roof-plan.png

Same-value declaration: the 6 finals above are byte-identical in
outputs/acceptance/triptych/ and acceptance-evidence/triptych/
(SHA256SUMS in both dirs match for these 6 files).
Sweep t1/t2 PNGs (12 files) live only in outputs/ (hashes only in
outputs-manifest/SHA256SUMS): they are diagnostic intermediates, not
acceptance deliverables, kept out of version control to keep the evidence
pack lean; re-verify by re-running versioned triptych.py --tolerance 1/2 over
the manifest-pinned src/gen render pairs (command lines in stats.log).
Sweep t1 SHAs (conclusion-level record; full t1/t2 sums only in
outputs-manifest/SHA256SUMS):

- 295bf951ee67ac1adb4ff1822b7862b78fd1738dfff76cccfcf3a588abc7ce8a  front-elevation-t1.png
- 73cbec069e1834fa698c753473d25e91f117ce2f088edbe1f06b8c8bb5878cd2  gable-elevation-1-t1.png
- 81f49e9f53004851c07264fea85860ae26a68d56b51cb25f9597d9e285e5557f  gable-elevation-2-t1.png
- f8ec9db2e12cdbcc8d25c6f0ee0c5c04d44d9ee4f1966a19a33797c1f58ed30c  ground-floor-plan-t1.png
- f9652a60547fb287be354d8436d703aaff14f3e3ae9ba1ad330d61ae7f3a69a4  rear-elevation-t1.png
- b2c4e3bbf695e05124d08cafed75ed94bcff970dfaecae453290826e783660c3  roof-plan-t1.png

Stats log: outputs/acceptance/triptych/stats.log (6 finals above + tolerance sweep t1/t2 sections).
Sweep (ref-only red: t0 -> t1 -> t2): g2 32041 -> 20834 -> 15319 (-35%/-52%);
g1 39114 -> 26032 -> 19215 (-33%/-51%); roof 24046 -> 16100 -> 13318 (-33%/-45%);
rear 21228 -> 7973 -> 5045 (-62%/-76%); front 23222 -> 6944 -> 4415 (-70%/-81%);
ground 40666 -> 26126 -> 15176 (-36%/-63%).
Hires hatch windows (metrology/; red t0 -> t1): g2 14 -> 0, g1 4279 -> 0,
roofWE 0 -> 0, roofMID 18 -> 0, rearW-clean 0 -> 0 (orig window 1563 -> 1545 flat
= left-edge MUDST L1 ticks + one waived r30 leader circle at (4999,2350),
non-hatch window content; clean re-measure red 0), frontW 16 -> 0, porch band
7469 -> 0 (full window 21563 -> 13618 persists = L1 swamp interior, by design);
R4 10/10 PASS (7 origin zones + LINE/37/ground count zones). No multi-px hatch
misalignment remains; every residual is itemized above.
Note: diff-ratio uses tolerance 0 strict binary; it is informative only. Residual
composition follows the two tables above (sweep drops + hires red t0->t1 with
per-zone attribution) and metrology/ R4 10/10: multi-px font glyph strokes +
L1 downgrade interiors (span >>2px, by design) + sub-pixel hatch aliasing +
one waived r30 leader circle (rear). G3 judgment uses human structural
inspection, not a ratio threshold.

## 5 Legacy and tolerances (non-blocking)

- L1 .pat 7 true patterns pending user drop (boundary downgrade, triptych judges boundaries only).
- L2 practice leader layout tolerance (content verbatim complete, circle count match, no overlap; waypoints may deviate reasonably).
- L3 steel columns as bounding rectangles (15-30mm web detail sub-pixel).
- L4 VRF pad net-sign rule (exact rule used; uniform simplification not used).
- L5 G3 midpoint +25 (disclosed, triptych-judged).
- L6 rear content x verbatim coexists with mirrored axis system (source looseness, replicated as-is).
- L7 ground stray lines verbatim.
- L8 front y0 double line (both drawn, overlap invisible).

## 6 Final verdict

- Scenario A: PASS. Scenario B: 6/6 PASS (G2 PASS, G1 PASS, RF PASS, RE PASS, FE PASS, GF PASS).
- Gates: G1 PASS, G2 PASS, G3 PASS, G4 PASS. Repair list: 5/5 closed.
- Conclusion: 6/6 PASS. Phase 5 acceptance complete.
- Outstanding: .pat drop (L1). No other open item.
- Acceptor/date: coordinator / 2026-12-11.
