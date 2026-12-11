#!/usr/bin/env python3
"""Hatch pixel metrology (E5/E6 evidence). Clean sources only.

Reads source DXFs for HATCH *header* codes (2 pattern, 41 scale, 52 angle,
8 layer) and STOPS before code 78 (embedded vendor pattern data, never read).
Reads blind-final DXFs (CADCraft-native data) for builtin pattern bases.
Everything else is pixel measurement on re-renders (0.8 px/mm windows).

For each of 7 hatch grids:
  pitch_src   = line spacing measured on source render
  pitch_bltin = builtin base (blind DXF patternLines delta) * nominal scale
  factor      = pitch_src / pitch_bltin   (-> 12.7 ANSI, 7.6 LINE)
  origin      = src peak phase - blind(origin0) peak phase (family-corrected)
  R4          = line counts in central 1000 mm, src vs blind-final (diff<=2)
  hires       = triptych src vs blind-final for the window + stats

Outputs (all under acceptance-evidence/metrology/):
  METROLOGY.md, metrology.log, metro-<zone>-{src,origin0,final,trip}.png

Re-run (coordinator machine, needs inputs/ + outputs/ + cadcraft-cli + PIL):
  python3 metrology.py
"""
import json
import statistics as st
import subprocess
import sys
from pathlib import Path

def find_root(p):
    for q in [p, *p.parents]:
        if (q / "inputs").is_dir() and (q / ".agents").is_dir():
            return q
    raise RuntimeError("worktree root not found (need inputs/ + .agents/)")


ROOT = find_root(Path(__file__).resolve().parent)
EV = ROOT / ".agents/plugins/arch-drafter/benchmarks/workshop-annex/acceptance-evidence/metrology"
TMP = ROOT / ".tmp/metro"
TRIP = ROOT / ".agents/plugins/arch-drafter/assets/scripts/triptych.py"
SRC = ROOT / "inputs/功能辅房"

ZONES = [
    # key, src dxf, blind dxf, window, pattern, nominal, corrected, angle, handles
    ("g2-main33", "山墙2.dxf", "outputs/gable-elevation-2.dxf",
     (3000, -24000, 6000, -22000), "ANSI33", 120.0, 1524, 45, ["3CE1"], None),
    ("g1-main33", "山墙1.dxf", "outputs/gable-elevation-1.dxf",
     (3000, 800, 6000, 2800), "ANSI33", 120.0, 1524, 45, ["3CE0"], None),
    ("roofWE32", "功能车间-屋面.dxf", "outputs/roof-plan.dxf",
     (16000, 5000, 19000, 7000), "ANSI32", 100.0, 1270, 45, ["3D31"], None),
    ("roofMID32", "功能车间-屋面.dxf", "outputs/roof-plan.dxf",
     (60000, 1500, 63000, 3500), "ANSI32", 100.0, 1270, 45, ["3D2D"], None),
    ("rearW33", "功能车间-后立面图.dxf", "outputs/rear-elevation.dxf",
     (5000, 1000, 8000, 3000), "ANSI33", 200.0, 2540, 45, ["3DA6"], None),
    ("frontW33", "功能车间-正立面图.dxf", "outputs/front-elevation.dxf",
     (15000, 1000, 18000, 3000), "ANSI33", 200.0, 2540, 45, ["3D7B"], None),
    ("porch33", "功能车间-正立面图.dxf", "outputs/front-elevation.dxf",
     (60000, 3500, 63000, 5500), "ANSI33", 120.0, 1524, 45, ["3D85"], (3550, 4650)),
]
FIX_ORIGINS = {
    "g2-main33": (-43.0, 20.0), "g1-main33": (-25.5, -23.0),
    "roofWE32": (50.7, 0.0), "roofMID32": (260.7, 0.0),
    "rearW33": (-45.0, -34.0), "frontW33": (-45.0, 25.0),
    "porch33": (-173.7, -70.0),
}

# Count-only zones (FIX origin is default; verify pitch/factor/counts, no origin).
# scan: ("row", y_mm, band_half_mm) | ("vprof", x_mm, y0_mm, y1_mm)
COUNT_ZONES = [
    ("lineFront", "功能车间-正立面图.dxf", "outputs/front-elevation.dxf",
     (-300, 5600, 2700, 7600), "LINE", 20.0, 152, 45, ("row", 5967.0)),
    ("g2trim37", "山墙2.dxf", "outputs/gable-elevation-2.dxf",
     (3000, -26200, 6000, -24200), "ANSI37", 25.0, 317.5, 0, ("row", -25800.0)),
    ("ground33", "功能车间-地面.dxf", "outputs/ground-floor-plan.dxf",
     (58500, 5500, 61500, 7500), "ANSI33", 20.0, 508, 0, ("vprof", 60000.0)),
]


def sh(*a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"cmd failed: {a}\n{r.stderr[:500]}")
    return r.stdout


def src_hatch_headers(dxf_name):
    """Parse HATCH header codes only; stop each entity before code 78."""
    lines = (SRC / dxf_name).read_text(encoding="utf-8", errors="replace").splitlines()
    idxs = [i for i in range(1, len(lines))
            if lines[i].strip() == "HATCH" and lines[i - 1].strip() == "0"]
    out = []
    for idx in idxs:
        pat = scale = angle = layer = "?"
        j = idx + 1
        touched78 = False
        while j < len(lines) - 1:
            code, val = lines[j].strip(), lines[j + 1].strip()
            if code == "0":
                break
            if code == "78":
                touched78 = True
                break  # never read embedded pattern data
            if code == "2":
                pat = val
            elif code == "41":
                scale = val
            elif code == "52":
                angle = val
            elif code == "8":
                layer = val
            j += 2
        out.append((pat, scale, angle, layer, touched78))
    return out


def blind_pattern_base(dxf_rel, pattern, scale):
    """Builtin base delta from a CADCraft-created HATCH (blind data, allowed)."""
    out = sh("cadcraft-cli", "run", str(ROOT / dxf_rel),
             "--cmd", 'entities {"type":"Hatch","limit":100}')
    for e in json.loads(out)["entities"]:
        g = e["geometry"]
        if g["pattern"] == pattern and abs(g["scale"] - scale) < 0.01:
            pls = g.get("patternLines", [])
            if pls:
                return pls[0]["delta"][1], e["handle"]
    raise RuntimeError(f"no {pattern} s={scale} in {dxf_rel}")


def render(dxf, window, out_png):
    x0, y0, x1, y1 = window
    sh("cadcraft-cli", "run", str(dxf), "--export", str(out_png),
       f"--window={x0},{y0},{x1},{y1}")


def peaks(png, window, band=None, frac=(0.1, 0.9)):
    from PIL import Image
    x0, y0, x1, y1 = window
    im = Image.open(png).convert("L")
    W, H = im.size
    ppmx, ppmy = W / (x1 - x0), H / (y1 - y0)
    px = im.load()
    if band:
        ya, yb = int((y1 - band[1]) * ppmy), int((y1 - band[0]) * ppmy)
    else:
        ya, yb = H // 3, 2 * H // 3
    xa, xb = int(W * frac[0]), int(W * frac[1])
    cols = [sum(1 for y in range(ya, yb, 3) if px[x, y] > 60) for x in range(W)]
    mx = max(cols[xa:xb])
    pks = [x for x in range(xa + 5, xb - 5)
           if cols[x] >= mx * 0.4 and cols[x] >= cols[x - 1] and cols[x] >= cols[x + 1]]
    dp = [pks[0]]
    for p in pks[1:]:
        if p - dp[-1] > 4:
            dp.append(p)
    return [round(x0 + p / ppmx, 1) for p in dp], ppmx, ppmy


def vtype(png, window, xmm, band=None):
    from PIL import Image
    x0, y0, x1, y1 = window
    im = Image.open(png).convert("L")
    W, H = im.size
    ppmx, ppmy = W / (x1 - x0), H / (y1 - y0)
    px = im.load()
    cx = int(round((xmm - x0) * ppmx))
    cx = max(1, min(W - 2, cx))
    if band:
        ya, yb = int((y1 - band[1]) * ppmy), int((y1 - band[0]) * ppmy)
    else:
        ya, yb = 0, H
    tot = sum(1 for y in range(ya, yb)
              if max(px[cx - 1, y], px[cx, y], px[cx + 1, y]) > 60)
    hh = yb - ya
    return "SOLID" if tot > hh * 0.8 else ("DASH" if tot > hh * 0.12 else "EMPTY")


def vtops(png, window, xmm, band=None):
    from PIL import Image
    x0, y0, x1, y1 = window
    im = Image.open(png).convert("L")
    W, H = im.size
    ppmx, ppmy = W / (x1 - x0), H / (y1 - y0)
    px = im.load()
    cx = int(round((xmm - x0) * ppmx))
    cx = max(1, min(W - 2, cx))
    runs = []
    inside, stt = False, 0
    for y in range(H):
        v = max(px[cx - 1, y], px[cx, y], px[cx + 1, y]) > 60
        if v and not inside:
            inside, stt = True, y
        elif not v and inside:
            inside = False
            if (y - stt) / ppmy > 20:
                runs.append(round(y1 - stt / ppmy, 0))
    return runs


def row_peaks(png, window, y_mm, frac=(0.1, 0.9)):
    """Fg runs along one horizontal row (for diagonal/cross patterns)."""
    from PIL import Image
    x0, y0, x1, y1 = window
    im = Image.open(png).convert("L")
    W, H = im.size
    ppmx = W / (x1 - x0)
    ppmy = H / (y1 - y0)
    px = im.load()
    py = int(round((y1 - y_mm) * ppmy))
    py = max(0, min(H - 1, py))
    xa, xb = int(W * frac[0]), int(W * frac[1])
    runs = []
    inside, st = False, 0
    for x in range(xa, xb):
        v = px[x, py] > 60
        if v and not inside:
            inside, st = True, x
        elif not v and inside:
            inside = False
            runs.append((st + x) / 2)
    return [round(x0 + c / ppmx, 1) for c in runs]


def vprof_crossings(png, window, x_mm, y0_mm, y1_mm):
    """Fg-run centers along one vertical column (for diagonal lines)."""
    from PIL import Image
    x0, y0, x1, y1 = window
    im = Image.open(png).convert("L")
    W, H = im.size
    ppmx = W / (x1 - x0)
    ppmy = H / (y1 - y0)
    px = im.load()
    cx = int(round((x_mm - x0) * ppmx))
    cx = max(1, min(W - 2, cx))
    ya, yb = int(round((y1 - y1_mm) * ppmy)), int(round((y1 - y0_mm) * ppmy))
    runs = []
    inside, st = False, 0
    for y in range(ya, yb):
        v = max(px[cx - 1, y], px[cx, y], px[cx + 1, y]) > 60
        if v and not inside:
            inside, st = True, y
        elif not v and inside:
            inside = False
            runs.append(y1 - (st + y) / 2 / ppmy)
    # top-down scan yields descending y; return ascending for sane spacings
    return sorted(round(c, 1) for c in runs)


def main():
    TMP.mkdir(parents=True, exist_ok=True)
    EV.mkdir(parents=True, exist_ok=True)
    log = []
    L = log.append

    L("# metrology.log (E5/E6) -- pixel metrology, clean sources only")
    L("## 1 source HATCH headers (codes 2/41/52/8, stopped before 78)")
    seen = {}
    for _, dxf, _, _, _, _, _, _, _, _ in ZONES:
        if dxf in seen:
            continue
        seen[dxf] = True
        L(f"== {dxf} ==")
        agg = {}
        for pat, sc, an, la, t78 in src_hatch_headers(dxf):
            agg[(pat, sc, an, la)] = agg.get((pat, sc, an, la), 0) + 1
            assert t78 or pat == "SOLID", "parser must stop at 78"
        for (pat, sc, an, la), n in sorted(agg.items()):
            try:
                deg = round(float(an), 1)
            except ValueError:
                deg = an
            L(f"  {pat} s={sc} angle={deg}deg layer={la} x{n}")
    L("note: code-78 pattern bodies never read (parser breaks at first 78).")

    L("## 2 builtin bases (blind-final DXFs, CADCraft-native, allowed)")
    bases = {}
    for key, _, bdxf, _, pat, nom, corr, _, _, _ in ZONES:
        if (pat, nom) in bases:
            continue
        d, h = blind_pattern_base(bdxf, pat, corr)
        bases[(pat, nom)] = d
        L(f"  {pat}: base delta={d} (from {bdxf} handle {h} at corrected scale)")

    md = ["# Hatch metrology (E5/E6 evidence)", "",
          "Windows render at 0.8 px/mm (3000x2000 mm -> 2400x1600 px).",
          "Factor = src_pitch / (builtin_base x nominal_scale).",
          "Origin = src_phase - origin0_phase (family-corrected for ANSI33).", ""]
    r4 = []
    for key, dxf, bdxf, win, pat, nom, corr, ang, handles, band in ZONES:
        L(f"## zone {key}: {pat} nominal s={nom} -> corrected s={corr}, angle {ang}")
        src_png = TMP / f"metro-{key}-src.png"
        o0_png = TMP / f"metro-{key}-origin0.png"
        fin_png = TMP / f"metro-{key}-final.png"
        render(SRC / dxf, win, src_png)
        o0_dxf = TMP / f"metro-{key}-o0.dxf"
        sh("cadcraft-cli", "run", str(ROOT / bdxf),
           "--cmd", "hatchedit " + json.dumps({"handles": handles, "origin": [0, 0]}),
           "--save", str(o0_dxf))
        render(o0_dxf, win, o0_png)
        render(ROOT / bdxf, win, fin_png)

        sp, _, _ = peaks(src_png, win, band)
        bp, _, _ = peaks(o0_png, win, band)
        sdiffs = [round(sp[i + 1] - sp[i], 1) for i in range(len(sp) - 1)]
        adj = round(st.median(sdiffs), 1)
        base = bases[(pat, nom)]
        # same-family pitch: ANSI33 = 2x adjacent (SOLID/DASH alternate);
        # ANSI32 = peak[i+2]-peak[i] (pairs with 158.75/317.5 gaps).
        if pat == "ANSI33":
            samefam = round(adj * 2, 1)
        else:
            samefam = round(st.median([sp[i + 2] - sp[i] for i in range(len(sp) - 2)]), 1)
        bltin_samefam = round(base * nom, 2)
        factor = round(samefam / bltin_samefam, 3)
        L(f"  src peaks[:6]={sp[:6]} median adjacent={adj} same-family={samefam}")
        L(f"  builtin base={base} -> nominal same-family={bltin_samefam}; "
          f"FACTOR={samefam}/{bltin_samefam}={factor}")
        md.append(f"### {key} ({pat} s{nom:g} -> s{corr:g}, angle {ang})")
        md.append(f"- window {win[0]},{win[1]},{win[2]},{win[3]}"
                  + (f" band y{band[0]}..{band[1]}" if band else ""))
        md.append(f"- src adjacent {adj} / same-family {samefam} mm; "
                  f"builtin nominal same-family {bltin_samefam} mm; factor {factor}.")

        # origin X: pair-aware for ANSI32 (match pair-first peaks), nearest for ANSI33
        def pair_firsts(peaks):
            out = [peaks[0]]
            for i in range(1, len(peaks)):
                if peaks[i] - peaks[i - 1] > samefam * 0.4:
                    out.append(peaks[i])
            return out

        s_use = pair_firsts(sp) if pat == "ANSI32" else sp[:8]
        b_use = pair_firsts(bp) if pat == "ANSI32" else bp
        offs = []
        for s in s_use:
            near = min(b_use, key=lambda b: abs(b - s))
            if abs(near - s) < samefam * 0.5:
                offs.append(round(s - near, 1))
        ox = round(st.median(offs), 1) if offs else 0.0
        if pat == "ANSI33":
            sf = vtype(src_png, win, sp[0], band)
            bf = vtype(o0_png, win, min(bp, key=lambda b: abs(b - sp[0])), band)
            L(f"  family: src {sp[0]}={sf}, origin0={bf}; raw ox={ox}")
            if sf != bf:
                ox = round(ox + adj, 1)
                L(f"  family mismatch -> ox += adjacent -> {ox}")
        # origin Y (dash phase for ANSI33; 0 for solid-pair ANSI32)
        if pat == "ANSI33":
            sd = next((s for s in sp[:6] if vtype(src_png, win, s, band) == "DASH"), sp[0])
            bd = next((b for b in bp[:8] if vtype(o0_png, win, b, band) == "DASH"), bp[0])
            st_t, bt_t = vtops(src_png, win, sd, band)[1:4], vtops(o0_png, win, bd, band)[1:4]
            oys = [round(a - b, 0) for a, b in zip(st_t, bt_t)]
            oy = round(st.median(oys), 0) if oys else 0
            L(f"  dash tops src={st_t} origin0={bt_t} -> oy={oy}")
        else:
            oy = 0
            L("  solid-pair pattern -> oy=0 (no dash phase)")
        fx, fy = FIX_ORIGINS[key]
        # equivalence modulo same-family pitch (pattern repeats every samefam)
        dx = (ox - fx) % samefam
        dx = min(dx, samefam - dx)
        equiv = "EQUIV" if dx <= 20.0 and abs(oy - fy) <= 20.0 else "CHECK"
        L(f"  DERIVED origin=[{ox}, {oy}] vs FIX table [{fx}, {fy}] "
          f"(dx mod {samefam}={round(dx,1)}, dy={round(abs(oy-fy),1)}) -> {equiv}")
        md.append(f"- derived origin [{ox}, {oy}] vs FIX table [{fx}, {fy}] -> {equiv} "
                  f"(mod {samefam}, tolerance +-20 mm).")

        # R4: central 1000 mm counts, src vs blind-final
        fp, _, _ = peaks(fin_png, win, band)
        x0, _, x1, _ = win
        mid = (x0 + x1) / 2
        ns = sum(1 for p in sp if abs(p - mid) <= 500)
        nf = sum(1 for p in fp if abs(p - mid) <= 500)
        ok = "PASS" if abs(ns - nf) <= 2 else "FAIL"
        L(f"  R4 central-1000mm: src={ns} final={nf} diff={abs(ns-nf)} {ok}")
        r4.append((key, ns, nf, ok))
        md.append(f"- R4 central 1000 mm: src {ns} / final {nf} -> {ok}.")
        md.append("")

        # hires triptychs src vs final (t0 strict + t1 phase-forgiving)
        trip = EV / f"metro-{key}-trip.png"
        out = sh(sys.executable, str(TRIP), str(src_png), str(fin_png), str(trip))
        L("  t0 " + " ".join(out.strip().splitlines()[-2:]))
        trip1 = EV / f"metro-{key}-trip-t1.png"
        out1 = sh(sys.executable, str(TRIP), str(src_png), str(fin_png), str(trip1),
                  "--tolerance", "1")
        L("  t1 " + " ".join(out1.strip().splitlines()[-2:]))
        md.append(f"- hires trip t0/t1 (t1 collapses 0.5px straddle) -> see PNGs.")
        for name, p in (("src", src_png), ("origin0", o0_png), ("final", fin_png)):
            (EV / f"metro-{key}-{name}.png").write_bytes(p.read_bytes())

    md.append("## Count-only zones (FIX origin is default; pitch/factor/counts only)")
    import math
    for key, dxf, bdxf, win, pat, nom, corr, ang, scan in COUNT_ZONES:
        L(f"## zone {key}: {pat} nominal s={nom} -> corrected s={corr}, angle {ang} (count-only)")
        src_png = TMP / f"metro-{key}-src.png"
        fin_png = TMP / f"metro-{key}-final.png"
        render(SRC / dxf, win, src_png)
        render(ROOT / bdxf, win, fin_png)
        x0, y0, x1, y1 = win
        if scan[0] == "row":
            sp = row_peaks(src_png, win, scan[1])
            fp = row_peaks(fin_png, win, scan[1])
            mid = (x0 + x1) / 2
            ns = sum(1 for p in sp if abs(p - mid) <= 500)
            nf = sum(1 for p in fp if abs(p - mid) <= 500)
            sdiff = round(st.median([sp[i + 1] - sp[i] for i in range(len(sp) - 1)]), 1)
        else:
            sp = vprof_crossings(src_png, win, scan[1], y0, y1)
            fp = vprof_crossings(fin_png, win, scan[1], y0, y1)
            mid = (y0 + y1) / 2
            ns = sum(1 for p in sp if abs(p - mid) <= 500)
            nf = sum(1 for p in fp if abs(p - mid) <= 500)
            sdiff = round(st.median([sp[i + 1] - sp[i] for i in range(len(sp) - 1)]), 1)
        d, _h = blind_pattern_base(bdxf, pat, corr)
        # src same-family perpendicular pitch: LINE single 45° fam: d*sin45;
        # 37 two directions interleave on a row: d*2*sin45;
        # 33 diagonal solid/dash interleave on a column: d*2*sin45.
        k = 2 if pat in ("ANSI37", "ANSI33") else 1
        per = round(sdiff * k * math.sin(math.pi / 4), 2)
        bltin = round(d * nom, 3)  # builtin same-family base x nominal
        factor = round(per / bltin, 3)
        L(f"  measured spacing={sdiff} -> perp pitch={per}; builtin base={d} "
          f"-> nominal={bltin}; FACTOR={factor}")
        ok = "PASS" if abs(ns - nf) <= 2 else "FAIL"
        L(f"  R4 central-1000mm: src={ns} final={nf} diff={abs(ns-nf)} {ok}")
        r4.append((key, ns, nf, ok))
        md.append(f"### {key} ({pat} s{nom:g} -> s{corr:g}, angle {ang}, count-only)")
        md.append(f"- window {x0},{y0},{x1},{y1} scan {scan[0]}; src perp {per} mm; "
                  f"builtin nominal {bltin} mm; factor {factor}.")
        md.append(f"- R4 central 1000 mm: src {ns} / final {nf} -> {ok}.")
        md.append("")
        trip = EV / f"metro-{key}-trip.png"
        out = sh(sys.executable, str(TRIP), str(src_png), str(fin_png), str(trip))
        L("  t0 " + " ".join(out.strip().splitlines()[-2:]))
        for name, p in (("src", src_png), ("final", fin_png)):
            (EV / f"metro-{key}-{name}.png").write_bytes(p.read_bytes())

    md.append("## R4 summary")
    for key, ns, nf, ok in r4:
        md.append(f"- {key}: src {ns} / final {nf} -> {ok}")
    (EV / "METROLOGY.md").write_text("\n".join(md) + "\n")
    (EV / "metrology.log").write_text("\n".join(log) + "\n")
    print("\n".join(log[-8:]))
    print(f"wrote {EV/'METROLOGY.md'} {EV/'metrology.log'} + PNGs")


if __name__ == "__main__":
    main()
