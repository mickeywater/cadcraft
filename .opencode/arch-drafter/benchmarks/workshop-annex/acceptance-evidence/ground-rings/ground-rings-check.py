#!/usr/bin/env python3
"""E8: ground porous BOUNDARY ring check (blind vs SUP-PUB-LOOPS).

Compares all 19 porous rings as vertex SETS (0.1 mm) between
blind outputs/ground-floor-plan.dxf (A-HATCH closed PLs) and the
SUP-PUB-LOOPS table parsed from acceptance-prompt.md (no transcription).
Also lists the 8 SOLID-zone boundary rings (expected, same layer).

Re-run: python3 ground-rings-check.py   (needs outputs/ + prompt + cadcraft-cli)
"""
import json
import re
import subprocess
from pathlib import Path


def find_root(p):
    for q in [p, *p.parents]:
        if (q / "inputs").is_dir() and (q / ".agents").is_dir():
            return q
    raise RuntimeError("worktree root not found")


ROOT = find_root(Path(__file__).resolve().parent)
PROMPT = ROOT / ".agents/plugins/arch-drafter/benchmarks/workshop-annex/acceptance-prompt.md"


def main():
    out = subprocess.run(
        ["cadcraft-cli", "run", str(ROOT / "outputs/ground-floor-plan.dxf"),
         "--cmd", 'entities {"type":"Polyline","limit":5000}'],
        capture_output=True, text=True, check=True).stdout
    blind = []
    for e in json.loads(out)["entities"]:
        if e.get("layer") == "A-HATCH":
            vs = e["geometry"].get("vertices", [])
            if len(vs) >= 4:
                pts = sorted((round(v["p"]["x"], 1), round(v["p"]["y"], 1)) for v in vs)
                xs = [p[0] for p in pts]
                ys = [p[1] for p in pts]
                blind.append(((round(min(xs), 1), round(min(ys), 1),
                               round(max(xs), 1), round(max(ys), 1)), pts))
    rows = re.findall(r"`PUB_HATCH 多孔材料 s=[\d.]+ n=\d+ \[(.*?)\]`",
                      PROMPT.read_text())
    sup = []
    for r in rows:
        pts = sorted((round(float(x), 1), round(float(y), 1))
                     for x, y in re.findall(r"\(([-\d.]+),\s*([-\d.]+)\)", r))
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        sup.append(((round(min(xs), 1), round(min(ys), 1),
                     round(max(xs), 1), round(max(ys), 1)), pts))
    print(f"SUP porous rows: {len(sup)}; blind A-HATCH PL rings: {len(blind)}")
    sb = {b: p for b, p in sup}
    match = 0
    for b, p in blind:
        if b in sb and sb[b] == p:
            match += 1
        elif b in sb:
            print("VERTEX-DIFF at", b)
    print(f"vertex-identical porous rings: {match}/{len(sup)}")
    bb = {b for b, _ in blind}
    for b, _ in sup:
        if b not in bb:
            print("MISSING in blind:", b)
    extra = sorted(set(bb) - set(sb.keys()))
    print(f"non-porous A-HATCH rings (expect 8 SOLID boundaries): {len(extra)}")
    for b in extra:
        print("  solid-boundary", b)
    ok = match == len(sup) == 19 and len(extra) == 8
    print("GROUND-RINGS:", "PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
