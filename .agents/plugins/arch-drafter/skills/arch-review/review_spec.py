#!/usr/bin/env python3
"""arch-review 画前参数校对器（P0 + Tier B + Tier C-spec），随 skill 进版本（E1）。

用法：python3 skills/arch-review/review_spec.py <building-spec.yaml>
         [--library-root PATH] [--pending-fixtures N]
退出码：0=PASS，1=BLOCKED。WARN/SKIP-*/PENDING 不阻塞，但须入运行记录。
口径：SKILL.md §3 表一/表二；检索规则 L1–L4 见 library/index.yaml retrieval。
"""
import subprocess
import sys
from pathlib import Path

import yaml

SKILL_DIR = Path(__file__).resolve().parent
GRILL_VALIDATE = SKILL_DIR / "../arch-grill/validate_spec.py"
DEFAULT_LIBRARY = SKILL_DIR / "../../library"
INDEX_NAME = "index.yaml"
FIXTURE_MARKER = "X-TEST-FIXTURE"

results = []  # (id, verdict, detail)
fails = 0


def rec(cid, verdict, detail):
    global fails
    results.append((cid, verdict, detail))
    if verdict == "FAIL":
        fails += 1


def main():
    global fails
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    spec_path = Path(args[0])
    lib_root = DEFAULT_LIBRARY
    pending = 0
    i = 1
    explicit_lib = False
    while i < len(args):
        if args[i] == "--library-root" and i + 1 < len(args):
            lib_root = Path(args[i + 1])
            explicit_lib = True
            i += 2
        elif args[i] == "--pending-fixtures" and i + 1 < len(args):
            pending = int(args[i + 1])
            i += 2
        else:
            print(f"未知参数：{args[i]}")
            return 2
    spec = yaml.safe_load(open(spec_path))

    # ---- P0 前置结构校验（fail-fast）----
    p0 = subprocess.run([sys.executable, str(GRILL_VALIDATE), str(spec_path)],
                        capture_output=True, text=True)
    print("=== §P0 validate_spec.py 输出全文 ===")
    print((p0.stdout + p0.stderr).strip())
    print("=== §P0 结束 ===")
    if p0.returncode != 0:
        print("RESULT: BLOCKED(P0) — 结构校验未过，不跑 Tier B/C")
        return 1

    # ---- Tier B ----
    axes = spec["axes_structure"]
    nums = axes["numbered_axes"]
    lets = axes["lettered_axes"]
    # B1/B2 单调
    for cid, arr, nm in (("B1", nums, "数字轴"), ("B2", lets, "字母轴")):
        bad = [(arr[k]["id"], arr[k + 1]["id"]) for k in range(len(arr) - 1)
               if arr[k + 1]["position_mm"] <= arr[k]["position_mm"]]
        if bad:
            rec(cid, "FAIL", f"{nm}非严格递增：{bad}")
        else:
            rec(cid, "PASS", f"{nm}{len(arr)}条严格递增")
    # B3 轴号唯一
    dup_bad = {}
    for nm, arr in (("数字", nums), ("字母", lets)):
        ids = [a["id"] for a in arr]
        dup = sorted({x for x in ids if ids.count(x) > 1})
        if dup:
            dup_bad[nm] = dup
    rec("B3", "FAIL" if dup_bad else "PASS",
        f"重复轴号{dup_bad}" if dup_bad else "轴号无重复")
    # B4/B5/B6 标高
    levels = {lv["key"]: lv["value_m"] for lv in spec["elevations"]["levels"]}
    miss = [k for k in ("indoor_floor", "outdoor_ground") if k not in levels]
    if miss:
        rec("B4", "FAIL", f"缺标高键：{miss}")
    else:
        rec("B4", "PASS", "室内外地坪齐全")
        if levels["indoor_floor"] <= levels["outdoor_ground"]:
            rec("B5", "FAIL", f"室内{levels['indoor_floor']}≤室外{levels['outdoor_ground']}")
        else:
            rec("B5", "PASS", f"室内{levels['indoor_floor']}>室外{levels['outdoor_ground']}")
    out = {k: v for k, v in levels.items() if not (-10 <= v <= 50)}
    rec("B6", "FAIL" if out else "PASS",
        f"超限（疑似mm/m误填）：{out}" if out else f"{len(levels)}项标高全在[-10,50]m")
    # B7 轴跨极值
    spans = [nums[k + 1]["position_mm"] - nums[k]["position_mm"] for k in range(len(nums) - 1)]
    big = [(nums[k]["id"], nums[k + 1]["id"], s) for k, s in enumerate(spans) if s > 30000]
    rec("B7", "FAIL" if big else "PASS",
        f"轴跨超30000mm：{big}" if big else f"最大轴跨{max(spans)}mm")
    # B8 房间包络轴引用 + P2 roof_zones bounds（R9）
    nids = {a["id"] for a in nums}
    lids = {a["id"] for a in lets}
    bad8 = []
    for j, room in enumerate(spec["zones_envelope"]["rooms"]):
        b = room["bounds"]
        for k in ("from_numbered_axis", "to_numbered_axis"):
            if b[k] not in nids:
                bad8.append(f"rooms[{j}].{k}={b[k]!r}")
        for k in ("from_lettered_axis", "to_lettered_axis"):
            if b[k] not in lids:
                bad8.append(f"rooms[{j}].{k}={b[k]!r}")
    for j, z in enumerate(spec["roof_drainage"].get("roof_zones", []) or []):
        b = z.get("bounds") or None
        if not b:
            continue
        for k in ("from_numbered_axis", "to_numbered_axis"):
            if b.get(k) not in nids:
                bad8.append(f"roof_zones[{j}].{k}={b.get(k)!r}")
        for k in ("from_lettered_axis", "to_lettered_axis"):
            if b.get(k) not in lids:
                bad8.append(f"roof_zones[{j}].{k}={b.get(k)!r}")
    rec("B8", "FAIL" if bad8 else "PASS",
        f"未命中轴表：{bad8}" if bad8 else "房间/分区包络轴引用全命中")
    # B9/B10 坡度（P2 R10：triangle 配对，leader 只判范围）
    pair = {5: "vertical", 0.5: "horizontal"}
    bad9, warn9 = [], []
    for j, sl in enumerate(spec["roof_drainage"].get("slopes", []) or []):
        v = sl["value_percent"]
        st = sl.get("style", "triangle")
        if st == "leader":
            continue  # leader 箭线坡度不判三角配对（10/2/1 常规值），只判 B10 范围
        o = sl.get("triangle_orientation")
        if not o:
            bad9.append(f"slopes[{j}] style=triangle 但缺 triangle_orientation（R10）")
            continue
        if v in pair and o != pair[v]:
            bad9.append(f"slopes[{j}] {v}%配{o}（应为{pair[v]}）")
        elif v not in pair:
            warn9.append(f"slopes[{j}] {v}%表外值待确认")
    if bad9:
        rec("B9", "FAIL", "; ".join(bad9))
    else:
        rec("B9", "WARN" if warn9 else "PASS", "; ".join(warn9) if warn9 else "坡度三角配对全合")
    bad10 = [sl["value_percent"] for sl in spec["roof_drainage"].get("slopes", []) or []
             if not (0 < sl["value_percent"] <= 10)]
    rec("B10", "FAIL" if bad10 else "PASS",
        f"超(0,10]%：{bad10}" if bad10 else "坡度全在(0,10]%")
    # B11 门窗宽
    bad11 = []
    for sec in ("doors", "windows"):
        for it in spec["openings"].get(sec, []) or []:
            w = it["width_mm"]
            if not (0 < w <= 3000):
                bad11.append(f"{sec}.{it['mark']}={w}")
    rec("B11", "FAIL" if bad11 else "PASS",
        f"超(0,3000]mm：{bad11}" if bad11 else "门窗宽全在(0,3000]mm")
    # B12/B13 洞口落墙
    walls = {w["id"]: w for w in spec["zones_envelope"]["exterior_walls"]}
    bad12, warn13 = [], []
    for sec in ("doors", "windows"):
        for it in spec["openings"].get(sec, []) or []:
            for k, inst in enumerate(it.get("instances", []) or []):
                wr = inst.get("wall_ref", "")
                if wr in ("INTERIOR", "FACADE") or wr not in walls:
                    continue
                w = walls[wr]
                at = inst["at"]
                along_v = at[0] if w["along"] in ("south", "north") else at[1]
                norm_v = at[1] if w["along"] in ("south", "north") else at[0]
                if not (w["from_mm"] <= along_v <= w["to_mm"]):
                    bad12.append(f"{sec}.{it['mark']}[{k}]沿墙向{along_v}越界[{w['from_mm']},{w['to_mm']}]")
                elif norm_v != w["base_line_mm"]:
                    warn13.append(f"{sec}.{it['mark']}[{k}]法向{norm_v}≠墙中线{w['base_line_mm']}")
    rec("B12", "FAIL" if bad12 else "PASS",
        "; ".join(bad12) if bad12 else "洞口沿墙向全落界（含端点）")
    rec("B13", "WARN" if warn13 else "PASS",
        "; ".join(warn13) if warn13 else "洞口法向全居墙中线")
    # B14 洁具缩放
    bad14 = [f"fixtures[{j}]{fx.get('scale')}" for j, fx in
             enumerate(spec["equipment_annotations"].get("plumbing_fixtures", []) or [])
             if 0 in (fx.get("scale") or [1, 1])]
    rec("B14", "FAIL" if bad14 else "PASS",
        f"零缩放：{bad14}" if bad14 else "洁具缩放无零值")
    # B15 立面轴线
    vals = set(levels.values())
    bad15 = [v for side in spec["elevations"].get("facade_axis_lines", {}).values()
             for v in (side or []) if v not in vals]
    rec("B15", "WARN" if bad15 else "PASS",
        f"未命中标高表：{bad15}" if bad15 else "立面轴线全命中标高表（缺项不报错）")
    # PENDING 待实点转述
    if pending > 0:
        rec("PENDING", "PENDING-待实点",
            f"{pending}台洁具无实点，跳过其点位检查，不编点位（F1）")

    # ---- Tier C-spec ----
    index = yaml.safe_load(open(lib_root / INDEX_NAME))
    ret = index.get("retrieval", {})
    maxhits = int(ret.get("max_hits_per_keyword", 3))
    by_check = {}
    for slot in index.get("codes", []):
        for c in slot.get("checks", []) or []:
            by_check[c] = slot

    def slot_file(slot):
        if slot.get("status") != "present" or not slot.get("file"):
            return None, "missing"
        p = lib_root / slot["file"]
        if not p.exists():
            return None, "broken"
        return p, "ok"

    def search(p, keywords):
        try:
            lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError as e:
            return None, f"读文件失败：{e}"
        if any(FIXTURE_MARKER in ln for ln in lines[:5]):
            return lines, "fixture"
        out_hits = []
        for kw in keywords:
            hits = [(n + 1, ln) for n, ln in enumerate(lines)
                    if kw.lower() in ln.lower()] if kw else []
            out_hits.append((kw, hits[:maxhits], len(hits)))
        return out_hits, "text"

    def fixture_compare(cid, lines):
        """测试替身阈值比对（仅 .tmp/ + --library-root 显式指向时）。"""
        try:
            front = yaml.safe_load("\n".join(lines[:30]))
            th = (front or {}).get("thresholds", {})
        except yaml.YAMLError as e:
            return "NEEDS-REVIEW", f"fixture 前置块解析失败：{e}"
        if cid == "C1":
            key = "C1_min_door_width_mm"
            if key not in th:
                return "NEEDS-REVIEW", "fixture 无 C1 阈值，转人工"
            widths = [it["width_mm"] for it in spec["openings"].get("doors", []) or []]
            bad = [w for w in widths if w < th[key]]
            return ("FAIL" if bad else "PASS",
                    f"门宽≥{th[key]}mm：{'违例' + str(bad) if bad else '全过'}（fixture 管线测试，非国标结论）")
        if cid == "C2":
            if "C2_allowed" not in th:
                return "NEEDS-REVIEW", "fixture 无 C2 阈值，转人工"
            allow = th.get("C2_allowed", {})
            ok = (spec["project"].get("building_class") in allow.get("class", []) and
                  spec["project"].get("fire_rating") in allow.get("rating", []))
            return ("PASS" if ok else "FAIL", f"类别/耐火∈{allow}：{'命中' if ok else '未命中'}（fixture）")
        if cid == "C4":
            mats = th.get("C4_allowed_materials")
            if mats is None:
                return "NEEDS-REVIEW", "fixture 无 C4 阈值，转人工"
            got = [w.get("insulation", {}).get("material")
                   for w in spec["zones_envelope"]["exterior_walls"]]
            bad = [m for m in got if m not in mats]
            return ("FAIL" if bad else "PASS", f"保温材料∈{mats}：{'违例' + str(bad) if bad else '全过'}（fixture）")
        if cid == "C5":
            rg = th.get("C5_slope_range")
            if rg is None:
                return "NEEDS-REVIEW", "fixture 无 C5 阈值，转人工"
            vals = [sl["value_percent"] for sl in spec["roof_drainage"].get("slopes", []) or []]
            bad = [v for v in vals if not (rg[0] <= v <= rg[1])]
            return ("FAIL" if bad else "PASS", f"坡度∈{rg}：{'违例' + str(bad) if bad else '全过'}（fixture）")
        return "NEEDS-REVIEW", "fixture 不支持该项，转人工"

    tierc = ["C1", "C2", "C4", "C5", "C6"]
    waiver = ((spec.get("openings", {}) or {}).get("r6_waiver") or "").strip()
    for cid in tierc:
        # P6：0 门窗豁免时 C1 转 SKIP-豁免（不输冗长疏散门证据），提示关联楼层复核
        if cid == "C1" and waiver:
            rec(cid, "SKIP-豁免",
                f"0 门窗豁免（{waiver}），C1 跳过疏散门校核；请关联楼层复核疏散（见运行记录，P6）。")
            continue
        slot = by_check.get(cid)
        if slot is None:
            rec(cid, "SKIP-待规范", "index 无此槽位")
            continue
        code = slot["code"]
        p, st = slot_file(slot)
        if st == "missing":
            rec(cid, "SKIP-待规范",
                f"library/ 未投放 {code}（见 library/README.md §1 投放），本项跳过，基础校核继续。")
            continue
        if st == "broken":
            rec(cid, "SKIP-索引损坏", f"{code} file 缺失，先修索引")
            continue
        found, kind = search(p, slot.get("keywords", []) or [])
        if found is None:
            rec(cid, "SKIP-索引损坏", f"{code} {kind}")
            continue
        if kind == "fixture":
            if not explicit_lib:
                print(f"[{cid}] BLOCKED-污染 — library/ 内出现 {FIXTURE_MARKER} 文件：{p}")
                print("RESULT: BLOCKED-污染")
                return 1
            v, d = fixture_compare(cid, found)
            rec(cid, v, d)
            continue
        if p.suffix.lower() == ".pdf":
            rec(cid, "NEEDS-REVIEW", f"{code} 为 PDF（{slot['file']}），人工查阅条款后比对")
            continue
        if cid == "C6":
            rec(cid, "SKIP-待扩展", "缺 windows[] 高度字段，待 prompt-schema 扩展")
            continue
        segs = []
        for kw, hits, n in found:
            for ln_no, ln in hits:
                segs.append(f"{kw}@L{ln_no}:{ln.strip()[:60]}")
            if n > maxhits:
                segs.append(f"…{kw}还有{n - maxhits}行")
        rec(cid, "NEEDS-REVIEW",
            f"{code} 命中{len(segs)}行，人工比对后引用条款号。证据：{' | '.join(segs[:6]) or '无命中行'}")

    # ---- 报告 ----
    print(f"spec: {spec_path} | library: {lib_root}")
    for cid, v, d in results:
        print(f"[{cid}] {v} — {d}")
    if fails:
        print(f"RESULT: BLOCKED ({fails} FAIL)")
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())