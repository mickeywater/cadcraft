#!/usr/bin/env python3
"""T3 跨图 0mm diff（证据脚本：6 图轴网/标高线 vs 锚点表，双向比对）。

用法：python3 xdiff.py <anchor.json> <sheet=dxf>... [--class plane|front|rear|gable]
  sheet 为 6 标准英文图名时类别自动判定；夹具名须配 --class。
  每图：机查轴线归一集 vs 锚点期望集，双向为空才 PASS；斜线/异形以 OTHER 行参比（必挂）。
  期望集（Phase 5 源实测修正）：标准 6 图按 SUP-AXIS verbatim 子集（屋面/地面数字轴缺 9/10/12/13
  竖线、正/后立面仅 {1,11,18}＋缝轴、后立面 got-X 先镜像 105000-x、山墙查 NUM 层 {A,C}）；
  非标准图名（夹具）走旧通用口径（数字全集＋字母/y 线＋applies_to）。
输出：逐图 PASS/漂移 diff + `XDIFF: PASS/FAIL`。退出码 0/1/2。
依赖：cadcraft-cli 在 PATH 上。
"""
import json
import subprocess
import sys

CLASS_OF = {"ground-floor-plan": "plane", "roof-plan": "plane",
            "front-elevation": "front", "rear-elevation": "rear",
            "gable-elevation-1": "gable", "gable-elevation-2": "gable"}

# 标准 6 图数字轴子集（ID 集合；源 verbatim：平面缺 9/10/12/13 竖线，立面仅 {1,11,18}）。
NUMBERED_SUBSET = {
    "roof-plan": None,  # None = 全集减 {"9","10","12","13"}（下式表达）
    "ground-floor-plan": None,
    "front-elevation": {"1", "11", "18"},
    "rear-elevation": {"1", "11", "18"},
}
PLANE_DROP_IDS = {"9", "10", "12", "13"}
# 后立面镜像：got-X（rear-x）→ plan-x。
REAR_MIRROR_BASE = 105000


def num(v):
    return int(v) if float(v) == int(float(v)) else float(v)


def axes_of(dxf, layer="A-AXIS"):
    p = subprocess.run(["cadcraft-cli", "run", dxf,
                        "--cmd", f'entities {{"type":"Line","layer":"{layer}","limit":5000}}'],
                       capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"entities 失败：{p.stderr.strip()[:200]}")
    got = set()
    for ln in p.stdout.splitlines():
        if ln.strip().startswith("{"):
            d = json.loads(ln)
            for e in d.get("entities", []):
                g = e["geometry"]
                a, b = g["a"], g["b"]
                if a["x"] == b["x"]:
                    got.add(f"X {num(a['x'])}")
                elif a["y"] == b["y"]:
                    got.add(f"Y {num(a['y'])}")
                else:
                    got.add(f"OTHER {a['x']},{a['y']}-{b['x']},{b['y']}")
    return got


def mirror_rear(got):
    out = set()
    for s in got:
        if s.startswith("X "):
            out.add(f"X {num(REAR_MIRROR_BASE - float(s[2:]))}")
        else:
            out.add(s)
    return out


def expected(anchor, sheet, cls):
    ax = anchor["axes"]
    if sheet in CLASS_OF:
        return expected_std(anchor, sheet, cls)
    return expected_generic(anchor, sheet, cls)


def expected_std(anchor, sheet, cls):
    """标准 6 图期望集（SUP-AXIS verbatim 子集，锚点值驱动）。"""
    ax = anchor["axes"]
    numbered = ax["numbered_axes"]
    lettered = ax["lettered_axes"]
    exp = set()
    if cls == "gable":
        for i, v in lettered.items():
            if i != "B":
                exp.add(f"X {num(v)}")
        return exp
    if cls == "plane":
        sub = {i for i in numbered if i not in PLANE_DROP_IDS}
    else:  # front / rear
        sub = set(NUMBERED_SUBSET[sheet])
    for i in sub:
        exp.add(f"X {num(numbered[i])}")
    if cls == "plane":
        for v in lettered.values():
            exp.add(f"Y {num(v)}")
    else:
        for v in anchor["y_lines_mm"][cls]:
            exp.add(f"Y {num(v)}")
    for u in ax.get("unnumbered_axes", []) or []:
        if sheet in (u.get("applies_to") or []):
            exp.add(f"{u['direction']} {num(u['position_mm'])}")
    return exp


def expected_generic(anchor, sheet, cls):
    """旧通用口径（夹具/未知图名）：数字全集＋字母/y 线＋applies_to。"""
    ax = anchor["axes"]
    exp = set()
    if cls in ("plane", "front", "rear"):
        for v in ax["numbered_axes"].values():
            exp.add(f"X {num(v)}")
    if cls == "plane":
        for v in ax["lettered_axes"].values():
            exp.add(f"Y {num(v)}")
    if cls in ("front", "rear"):
        for v in anchor["y_lines_mm"][cls]:
            exp.add(f"Y {num(v)}")
    if cls == "gable":
        for v in ax["lettered_axes"].values():
            exp.add(f"X {num(v)}")
    for u in ax.get("unnumbered_axes", []) or []:
        if sheet in (u.get("applies_to") or []):
            exp.add(f"{u['direction']} {num(u['position_mm'])}")
    return exp


def main():
    args = sys.argv[1:]
    if not args or "-h" in args or "--help" in args:
        print(__doc__)
        return 0
    anchor_p, pairs, force = None, [], None
    i = 0
    while i < len(args):
        if args[i] == "--class" and i + 1 < len(args):
            force = args[i + 1]
            i += 2
        elif "=" in args[i]:
            pairs.append(args[i])
            i += 1
        elif anchor_p is None:
            anchor_p = args[i]
            i += 1
        else:
            print(f"未知参数：{args[i]}")
            return 2
    if anchor_p is None or not pairs:
        print("用法：xdiff.py <anchor.json> <sheet=dxf>... [--class ...]")
        return 2
    anchor = json.load(open(anchor_p))
    fails = 0
    for pr in pairs:
        sheet, dxf = pr.split("=", 1)
        cls = CLASS_OF.get(sheet, force)
        if cls is None:
            print(f"[{sheet}] FAIL：未知图名，须配 --class")
            fails += 1
            continue
        try:
            layer = "A-AXIS-NUM" if cls == "gable" else "A-AXIS"
            got = axes_of(dxf, layer)
        except RuntimeError as e:
            print(f"[{sheet}] FAIL：{e}")
            fails += 1
            continue
        if sheet == "rear-elevation":
            got = mirror_rear(got)
        exp = expected(anchor, sheet, cls)
        if not exp:
            print(f"[{sheet}] FAIL：锚点期望集为空（拒绝空对空通过）")
            fails += 1
            continue
        missing = sorted(exp - got)
        extra = sorted(got - exp)
        if missing or extra:
            print(f"[{sheet}] 漂移：缺{missing} 多{extra}")
            fails += 1
        else:
            print(f"[{sheet}] P-0MM PASS（{len(exp)}轴一致）")
    if fails:
        print(f"XDIFF: FAIL — {fails}图漂移")
        return 1
    print("XDIFF: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
