#!/usr/bin/env python3
"""arch-draw 锚点表生成/校验器（Step 1：先算表再画图），随 skill 进版本。

用法：python3 .agents/plugins/arch-drafter/skills/arch-draw/build_anchor.py <building-spec.yaml> [--out anchor.json]
P0：先跑 arch-grill/validate_spec.py（FAIL 则直接 ANCHOR: FAIL(P0)，不往下走）。
A1 轴网锚点：id->mm 归并（重复 id 则 FAIL；单调性归 review 判）。
A2 标高锚点：m->mm 归并 + 立面 Y 向轴线缺省生成。
A3 F2 复算：`# calc F2(start,step,n)` 逐组重算后续 at 项，0mm 比对（允差 1e-6mm，
    仅吸收浮点误差）；F1/F3/F4 记 SKIP-未实现（WARN，不拦截）。
A4 排水锚点：gutter 中心线归并 + drain 落沟检查（沿墙向越界 FAIL，法向偏心 WARN）。
A5 对齐预检：sheet 名合法 + 单表覆盖声明。
输出：ANCHOR: PASS/FAIL + 逐项证据行；--out 落盘 anchor.json（Step 2 绘图唯一坐标源）。
退出码：0=PASS，1=FAIL，2=用法错。WARN/SKIP 不阻塞，但须入运行记录。
"""
import re
import subprocess
import sys
from pathlib import Path

import yaml

SKILL_DIR = Path(__file__).resolve().parent
GRILL_VALIDATE = SKILL_DIR / "../arch-grill/validate_spec.py"
SCHEMA_PATH = SKILL_DIR / "../../assets/prompt-schema.yaml"

SHEET_NAMES = {"gable-elevation-2", "gable-elevation-1", "roof-plan",
               "rear-elevation", "front-elevation", "ground-floor-plan"}

TRIPLE_RE = re.compile(r"\(\s*([\d.+-]+)\s*,\s*([\d.+-]+)\s*,\s*([\d.]+)\s*\)")
FX_RE = re.compile(r"\b(F[134])\b")


def comment_of(line):
    i = line.find("#")
    return line[i:] if i >= 0 else ""
AT_RE = re.compile(r"at:\s*\[\s*([^,\]]+?)\s*,\s*([^\]]+?)\s*\]")
ITEM_RE = re.compile(r"^(\s*)-\s*\{.*\}\s*$")

results = []  # (id, verdict, detail)
fails = 0


def rec(cid, verdict, detail):
    global fails
    results.append((cid, verdict, detail))
    if verdict == "FAIL":
        fails += 1


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    spec_path = Path(args[0])
    out_path = None
    i = 1
    while i < len(args):
        if args[i] == "--out" and i + 1 < len(args):
            out_path = Path(args[i + 1])
            i += 2
        else:
            print(f"未知参数：{args[i]}")
            return 2

    # ---- P0 前置结构校验（fail-fast，与 review_spec 同源）----
    p0 = subprocess.run([sys.executable, str(GRILL_VALIDATE), str(spec_path)],
                        capture_output=True, text=True)
    print("=== §P0 validate_spec.py 输出全文 ===")
    print((p0.stdout + p0.stderr).strip())
    print("=== §P0 结束 ===")
    if p0.returncode != 0:
        print("ANCHOR: FAIL(P0) — 结构校验未过，不生成锚点表")
        return 1

    spec = yaml.safe_load(open(spec_path))
    raw_lines = open(spec_path).read().splitlines()
    anchor = {"spec": str(spec_path),
              "schema_version": spec.get("spec_version")}

    # ---- A1 轴网锚点 ----
    axes = spec["axes_structure"]
    anchor_axes = {}
    for key in ("numbered_axes", "lettered_axes"):
        seen, dups, table = set(), [], {}
        for a in axes[key]:
            if a["id"] in seen:
                dups.append(a["id"])
            seen.add(a["id"])
            table[a["id"]] = a["position_mm"]
        anchor_axes[key] = table
        if dups:
            rec(f"A1-{key}", "FAIL", f"重复轴号：{sorted(set(dups))}")
        else:
            rec(f"A1-{key}", "PASS", f"{len(table)}条轴归并")
    anchor_axes["unnumbered_axes"] = axes.get("unnumbered_axes", []) or []
    anchor["axes"] = anchor_axes

    # ---- A2 标高锚点 ----
    levels_mm = {}
    prec_bad = {}
    for lv in spec["elevations"]["levels"]:
        mm = round(lv["value_m"] * 1000)
        if abs(mm - lv["value_m"] * 1000) > 1e-6:
            prec_bad[lv["key"]] = lv["value_m"]
        levels_mm[lv["key"]] = mm
    anchor["levels_mm"] = levels_mm
    if prec_bad:
        rec("A2-prec", "FAIL", f"m->mm 非整：{prec_bad}")
    else:
        rec("A2-prec", "PASS", f"{len(levels_mm)}项标高归并为mm")
    explicit = spec["elevations"].get("facade_axis_lines") or {}
    y_lines = {}
    if explicit:
        y_lines = {k: [levels_mm[v] if isinstance(v, str) else round(v * 1000)
                       for v in vs] for k, vs in explicit.items()}
        rec("A2-yline", "PASS", f"显式立面Y线：{sorted(y_lines)}")
    else:
        front = [levels_mm["outdoor_ground"], levels_mm["indoor_floor"]]
        rear = [levels_mm["indoor_floor"]]
        if "eaves_front" in levels_mm:  # 后立面缺-150按源不补（mapping附录A）
            front.append(levels_mm["eaves_front"])
            rear.append(levels_mm["eaves_front"])
        y_lines = {"front": front, "rear": rear}
        rec("A2-yline", "PASS", f"缺省立面Y线 front={front} rear={rear}")
    anchor["y_lines_mm"] = y_lines
    if "eaves_gable" in levels_mm:
        anchor["eaves_gable_mm"] = levels_mm["eaves_gable"]

    # ---- A3 F2 复算（行级注释解析）----
    f2_groups = []  # (lineno, [(start,step,n)], [(x,y)], comment_indent)
    idx = 0
    fx_seen = set()
    while idx < len(raw_lines):
        ln = raw_lines[idx]
        cmt = comment_of(ln)
        if "calc" in cmt:
            for fx in FX_RE.findall(cmt):
                if fx != "F2" and (fx, idx) not in fx_seen:
                    fx_seen.add((fx, idx))
                    rec(f"A3-{fx}", "WARN", f"L{idx + 1} {fx}复算未实现，跳过")
        # 注释同时含 calc 与 F2 即视为 F2 声明；行内所有 (start,step,n) 三元组
        # 即公式组（兼容 # calc F2 / F2(...) calc / F2 排1(...)/排2(...) 笔法；
        # SKILL 统一新写法为 # calc F2(start,step,n)，声明行不写其他三元组）
        f2s = TRIPLE_RE.findall(cmt) if ("calc" in cmt and "F2" in cmt) else []
        if f2s:
            indent = len(ln) - len(ln.lstrip(" "))
            try:
                forms = [(float(s), float(st), int(float(n))) for s, st, n in f2s]
            except ValueError:
                rec("A3-syntax", "FAIL", f"L{idx + 1} F2 参数非数值：{ln.strip()[:80]}")
                idx += 1
                continue
            total_n = sum(n for _, _, n in forms)
            items = []
            j = idx + 1
            # 先收紧邻单行 at 项；不足再向嵌套区（含子块）按序补足至 total_n
            while j < len(raw_lines) and len(items) < total_n:
                m = ITEM_RE.match(raw_lines[j])
                if m:
                    am = AT_RE.search(raw_lines[j])
                    if am:
                        try:
                            items.append((float(am.group(1)), float(am.group(2))))
                        except ValueError:
                            pass
                        j += 1
                        continue
                    rec("A3-multiline", "WARN",
                        f"L{idx + 1} 组遇非at单行项，停止收集：{raw_lines[j].strip()[:60]}")
                    break
                stripped = raw_lines[j].strip()
                if not stripped or stripped.startswith("#"):
                    j += 1
                    continue
                cur_ind = len(raw_lines[j]) - len(raw_lines[j].lstrip(" "))
                if cur_ind <= indent:
                    break  # 回到注释同级或更外：本组范围结束
                j += 1  # 嵌套区非项行（子键/块头）：跳过继续找
            f2_groups.append((idx + 1, forms, items))
        idx += 1
    anchor_f2 = []
    for lineno, forms, items in f2_groups:
        total_n = sum(n for _, _, n in forms)
        tag = f"L{lineno} F2×{len(forms)}"
        if len(items) != total_n:
            rec("A3-count", "FAIL",
                f"{tag} 项数{len(items)}≠n合计{total_n}")
            continue
        pos, ok = 0, True
        for gi, (start, step, n) in enumerate(forms):
            pts = items[pos:pos + n]
            pos += n
            xs = {p[0] for p in pts}
            ys = {p[1] for p in pts}
            if len(xs) == 1:
                axis, fixed, vals = "y", pts[0][0], [p[1] for p in pts]
            elif len(ys) == 1:
                axis, fixed, vals = "x", pts[0][1], [p[0] for p in pts]
            else:
                rec("A3-linear", "FAIL", f"{tag}#{gi} 非轴向均布")
                ok = False
                break
            for k, v in enumerate(vals):
                exp = start + k * step
                if abs(exp - v) > 1e-6:
                    rec("A3-value", "FAIL",
                        f"{tag}#{gi} k={k} 期望{exp} 实测{v} 偏差{exp - v:.3f}mm")
                    ok = False
                    break
            anchor_f2.append({"line": lineno, "formula": [start, step, n],
                              "axis": axis, "fixed": fixed,
                              "items": [list(p) for p in pts]})
        if ok:
            rec("A3", "PASS", f"{tag} {len(items)}项0mm复算通过")
    if not f2_groups:
        rec("A3", "WARN", "全文件无 # calc F2 注释，无复算项")
    anchor["f2"] = anchor_f2

    # ---- A4 排水锚点 ----
    schema = yaml.safe_load(open(SCHEMA_PATH))
    gut_def = schema["domains"]["roof_drainage"]["fields"]["gutters"]
    w_default = gut_def["items"]["fields"]["width_mm"].get("default")
    walls = {w["along"]: w for w in
             spec["zones_envelope"]["exterior_walls"]}
    anchor_gut = []
    for g in spec["roof_drainage"].get("gutters", []) or []:
        w = g.get("width_mm", None)
        if w is None:
            w = w_default
        if w is None:
            rec("A4-width", "FAIL", f"沟{g['id']} 宽无值（schema默认null且spec未填）")
            continue
        wall = walls.get(g["along"])
        if g["along"] == "center":
            if g.get("center_mm") is None:
                rec("A4-center", "FAIL",
                    f"沟{g['id']} along=center 但 center_mm 缺失（R7）")
                continue
            center, sax = g["center_mm"], "x"
            anchor_gut.append({"id": g["id"], "along": g["along"],
                               "from_mm": g["from_mm"], "to_mm": g["to_mm"],
                               "width_mm": w, "center_mm": center,
                               "span_axis": sax})
            continue
        if wall is None:
            rec("A4-wall", "FAIL", f"沟{g['id']} along={g['along']} 无对应外墙")
            continue
        base = wall["base_line_mm"]
        if g["along"] == "south":
            center, sax = base + w / 2, "x"
        elif g["along"] == "north":
            center, sax = base - w / 2, "x"
        elif g["along"] == "west":
            center, sax = base + w / 2, "y"
        else:
            center, sax = base - w / 2, "y"
        anchor_gut.append({"id": g["id"], "along": g["along"],
                           "from_mm": g["from_mm"], "to_mm": g["to_mm"],
                           "width_mm": w, "center_mm": center,
                           "span_axis": sax})
    anchor["gutters"] = anchor_gut
    if anchor_gut or not (spec["roof_drainage"].get("gutters") or []):
        rec("A4-gutter", "PASS", f"{len(anchor_gut)}条沟中心线归并")
    drains = spec["roof_drainage"].get("drains", []) or []
    drain_pts = [(d["id"], d["at"]) for d in drains]
    anchor["drains"] = [{"id": i, "at": a} for i, a in drain_pts]
    for did, (x, y) in drain_pts:
        served, best = False, None
        for g in anchor_gut:
            along = x if g["span_axis"] == "x" else y
            normal = y if g["span_axis"] == "x" else x
            if min(g["from_mm"], g["to_mm"]) <= along <= max(g["from_mm"], g["to_mm"]):
                served = True
                dist = abs(normal - g["center_mm"])
                if best is None or dist < best[0]:
                    best = (dist, g["id"])
        if not served:
            rec("A4-orphan", "FAIL", f"斗{did} 沿墙向落在所有沟段之外")
        elif best[0] > 1e-9:
            rec("A4-offcenter", "WARN",
                f"斗{did} 法向偏离最近沟{best[1]}中心线{best[0]:.2f}mm")
    if drain_pts and not any(r[0] == "A4-orphan" for r in results):
        rec("A4-drain", "PASS", f"{len(drain_pts)}处斗沿墙向皆有沟承接")
    for sp in spec["roof_drainage"].get("downspouts", []) or []:
        if list(sp["at"]) not in [list(a) for _, a in drain_pts]:
            rec("A4-spout", "WARN", f"立管{sp.get('id', sp['at'])} 与雨水斗点位不一致")

    # ---- A5 对齐预检 ----
    sheets = spec["project"]["sheet_set"]
    bad_names = [s["drawing"] for s in sheets
                 if s["drawing"] not in SHEET_NAMES]
    if bad_names:
        rec("A5-name", "FAIL", f"非法图名：{bad_names}")
    else:
        rec("A5-name", "PASS", f"{len(sheets)}张图名合法")
    rec("A5-single", "PASS",
        f"单锚点表覆盖：{len(anchor_axes['numbered_axes'])}数字轴/"
        f"{len(anchor_axes['lettered_axes'])}字母轴/"
        f"{len(levels_mm)}标高/6图共享，无漂移源")

    # ---- 输出 ----
    for cid, verdict, detail in results:
        print(f"[{verdict}] {cid}: {detail}")
    if out_path:
        import json
        out_path.write_text(json.dumps(anchor, ensure_ascii=False, indent=2))
        print(f"anchor.json 已落盘：{out_path}")
    if fails:
        print(f"ANCHOR: FAIL — {fails}项拦截")
        return 1
    print("ANCHOR: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
