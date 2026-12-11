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
A6 自动避让（P4）：相邻轴距<1440mm（1.2×1200）贪心分层（层距 1400）+ 簇走廊折线引出，
    气泡中心距≥1400零碰撞；注释按字高×字符数估 bbox，冲突 WARN 并给避让区间。
输出：ANCHOR: PASS/FAIL + 逐项证据行；--out 落盘 anchor.json（Step 2 绘图唯一坐标源；
  axes.bubbles 为避让后气泡/引出点，batch_draw.py 优先消费）。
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

    # ---- A6 自动避让（P4） ----
    # 常数与 mapping §6.1 同源：气泡 Ø1200，数字基位 Y-4089.5/边-3489.5，字母基位 X-3323.7/边-2723.7
    DENSE_T = 1440.0  # 1.2×1200
    LAYER_D = 1400.0  # 层距（中心距≥1400）
    NUM_Y0, NUM_YE = -4089.5, -3489.5
    LET_X0, LET_XE = -3323.7, -2723.7
    nums_sorted = sorted([(a["id"], float(a["position_mm"])) for a in axes["numbered_axes"]],
                         key=lambda t: t[1])
    lets_sorted = sorted([(a["id"], float(a["position_mm"])) for a in axes["lettered_axes"]],
                         key=lambda t: t[1])
    xmin = min(x for _, x in nums_sorted)
    ymin = min(y for _, y in lets_sorted)

    def color_levels(items):
        """贪心分层：dx<1440 须异层（异层即距≥1400），返回 {id: level}。"""
        levels = {}
        for idx, (aid, pos) in enumerate(items):
            used = set()
            for j in range(idx):
                bid, bpos = items[j]
                if abs(pos - bpos) < DENSE_T:
                    used.add(levels[bid])
            k = 0
            while k in used:
                k += 1
            levels[aid] = k
        return levels

    def clusters(items):
        """密集簇：相邻 gap<1440 连通，返回 [[(id,pos),...],...]。"""
        if not items:
            return []
        cl, cur = [], [items[0]]
        for it in items[1:]:
            if it[1] - cur[-1][1] < DENSE_T:
                cur.append(it)
            else:
                cl.append(cur)
                cur = [it]
        cl.append(cur)
        return [c for c in cl if len(c) > 1]

    num_lv = color_levels(nums_sorted)
    let_lv = color_levels(lets_sorted)
    num_cl = clusters(nums_sorted)
    let_cl = clusters(lets_sorted)
    # 簇走廊：数字东侧 max+800，字母南侧 min-800
    num_corr = {}
    for c in num_cl:
        cx = max(p for _, p in c) + 800.0
        for aid, _ in c:
            num_corr[aid] = cx
    let_corr = {}
    for c in let_cl:
        cy = min(p for _, p in c) - 800.0
        for aid, _ in c:
            let_corr[aid] = cy
    bubbles = []
    for aid, x in nums_sorted:
        k = num_lv[aid]
        by = NUM_Y0 - k * LAYER_D
        if k == 0:
            pts = [[x, ymin], [x, NUM_YE]]
        else:
            cx = num_corr.get(aid, x + 800.0)
            bye = by + 600.0
            pts = [[x, ymin], [cx, NUM_YE], [cx, bye], [x, bye]]
        bubbles.append({"id": aid, "dir": "numbered", "at": [x, by],
                        "level": k, "leader_pts": pts})
    for aid, y in lets_sorted:
        k = let_lv[aid]
        bx = LET_X0 - k * LAYER_D
        if k == 0:
            pts = [[xmin, y], [LET_XE, y]]
        else:
            cy = let_corr.get(aid, y - 800.0)
            bxe = bx + 600.0
            pts = [[xmin, y], [LET_XE, cy], [bxe, cy], [bxe, y]]
        bubbles.append({"id": aid, "dir": "lettered", "at": [bx, y],
                        "level": k, "leader_pts": pts})
    # 零碰撞校验：dx<1440 对中心距须≥1400（异层保证，机查兜底）
    import math
    bad6 = []
    for i in range(len(bubbles)):
        for j in range(i + 1, len(bubbles)):
            bi, bj = bubbles[i], bubbles[j]
            if bi["dir"] != bj["dir"]:
                continue
            dx = abs(bi["at"][0] - bj["at"][0])
            dy = abs(bi["at"][1] - bj["at"][1])
            # 同向轴：沿轴向原始差距<1440 才须判（否则原始已拉开）
            if bi["dir"] == "numbered":
                raw = abs(bi["at"][0] - bj["at"][0])  # X 即轴位（气泡 X=轴位）
            else:
                raw = abs(bi["at"][1] - bj["at"][1])
            if raw < DENSE_T:
                dist = math.hypot(dx, dy)
                if dist < 1400.0 - 1e-6:
                    bad6.append(f"{bi['id']}-{bj['id']} 距{dist:.1f}<1400")
    anchor["axes"]["bubbles"] = bubbles
    n_dense = sum(1 for b in bubbles if b["level"] > 0)
    if bad6:
        rec("A6-bubble", "FAIL", f"气泡碰撞：{bad6[:6]}")
    else:
        rec("A6-bubble", "PASS",
            f"{len(bubbles)}气泡零碰撞（密集错位{n_dense}个，数字簇{len(num_cl)}，字母簇{len(let_cl)}）")
    # 注释避让区间：字高×字符数估 bbox（CJK 1.0×h，ASCII 0.7×h），重叠 WARN + 建议北移
    def text_w(s, h):
        w = 0.0
        for ch in s:
            o = ord(ch)
            # CJK 基本区/全角：1.0h，其余 0.7h（ZYWK 宽比）
            if (0x4E00 <= o <= 0x9FFF) or (0xFF00 <= o <= 0xFFEF) or o > 0x2000:
                w += 1.0 * h
            else:
                w += 0.7 * h
        return w
    annots = []
    num_map = {a["id"]: float(a["position_mm"]) for a in axes["numbered_axes"]}
    let_map = {a["id"]: float(a["position_mm"]) for a in axes["lettered_axes"]}
    for rm in spec["zones_envelope"]["rooms"]:
        b = rm["bounds"]
        try:
            x0, x1 = num_map[b["from_numbered_axis"]], num_map[b["to_numbered_axis"]]
            y0, y1 = let_map[b["from_lettered_axis"]], let_map[b["to_lettered_axis"]]
        except KeyError:
            continue
        h = float(rm.get("label_height", 750))
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        w = text_w(rm["name"], h)
        annots.append({"kind": "room", "text": rm["name"],
                       "at": [cx, cy], "h": h,
                       "bbox": [cx - w / 2, cy, cx + w / 2, cy + h]})
    for sec in ("doors", "windows"):
        for it in spec["openings"].get(sec, []) or []:
            mark = it.get("mark", "")
            if not mark or mark.startswith("NONE_"):
                continue
            for inst in it.get("instances", []) or []:
                if inst.get("wall_ref") in ("", "FACADE"):
                    continue
                # 编号位置与 batch_draw 同口径简化：INTERIOR 上方 390，其余按墙（此处仅 INTERIOR 精确，其余近似）
                at = inst["at"]
                h = 446.25
                w = text_w(mark, h)
                # 近似取 at 上方 390（北墙等精确位由 batch 定，此处避让区间保守放大 2 倍高）
                tx, ty = float(at[0]), float(at[1]) + 390.0
                annots.append({"kind": "tag", "text": mark,
                               "at": [tx, ty], "h": h,
                               "bbox": [tx - w / 2, ty, tx + w / 2, ty + h * 2]})
    for sl in spec["roof_drainage"].get("slopes", []) or []:
        v = sl["value_percent"]
        s = f"{int(float(v))}%" if float(v).is_integer() else f"{v}%"
        h = 525.0
        x, y = float(sl["label_at"][0]), float(sl["label_at"][1])
        w = text_w(s, h)
        annots.append({"kind": "slope", "text": s, "at": [x, y], "h": h,
                       "bbox": [x, y, x + w, y + h]})
    conflicts = []
    for i in range(len(annots)):
        for j in range(i + 1, len(annots)):
            a, b = annots[i], annots[j]
            ax0, ay0, ax1, ay1 = a["bbox"]
            bx0, by0, bx1, by1 = b["bbox"]
            if ax0 < bx1 and bx0 < ax1 and ay0 < by1 and by0 < ay1:
                conflicts.append((i, j))
    anchor["annotation_avoidance"] = {
        "annots": annots,
        "conflicts": [{"a": annots[i]["text"], "b": annots[j]["text"],
                       "suggest": f"{annots[j]['text']}北移{annots[j]['h'] + 200:.0f}mm 或东移{(annots[i]['bbox'][2] - annots[j]['bbox'][0] + 200):.0f}mm"}
                      for i, j in conflicts[:20]],
    }
    if conflicts:
        rec("A6-annot", "WARN",
            f"注释 bbox 重叠{len(conflicts)}对（首对：{anchor['annotation_avoidance']['conflicts'][0] if anchor['annotation_avoidance']['conflicts'] else {}}），避让区间见 anchor.annotation_avoidance")
    else:
        rec("A6-annot", "PASS", f"{len(annots)}注释 bbox 零重叠")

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
