#!/usr/bin/env python3
"""arch-review 图面校对器（Tier D + Tier C-plot C3），随 skill 进版本（E1）。

用法：python3 skills/arch-review/review_drawing.py <drawing.dxf>
         [--spec building-spec.yaml] [--sheet <英文图名>] [--library-root PATH] [--scale 1:100]
退出码：0=PASS，1=BLOCKED。SKIP-*/NEEDS-REVIEW/WARN 不阻塞，但须入运行记录（D5 WARN 须 render 前清零）。
口径：SKILL.md §3 表二(C3)/表三；依赖 cadcraft-cli 在 PATH 上。
D3（Phase 5 修正）：读 _AXISO 插入属性（entities attributes），不用 TEXT；
--sheet 决定期望子集（山墙 {A,C}、正/后立面数字轴全集、屋面/地面全集 19；缺省全集）。
D4（P3 动态）：按 drawing_scale 取族内对应项（--scale 优先，次取 --spec，缺省 1:150）。
D5（P5 预检）：文本 bbox 碰撞（text-text/text-axis/text-entity），WARN + 冲突句柄，render 前跑。
"""
import json
import subprocess
import sys
from pathlib import Path

import yaml

SKILL_DIR = Path(__file__).resolve().parent
DEFAULT_LIBRARY = SKILL_DIR / "../../library"
MAPPING_PATH = SKILL_DIR / "../../assets/mapping-schema.json"
FIXTURE_MARKER = "X-TEST-FIXTURE"
SCALE_STYLE = {"1:50": "_TCH_ARCH&&50", "1:100": "_TCH_ARCH&&100",
               "1:150": "_TCH_ARCH&&150", "1:200": "_TCH_ARCH&&200"}

results = []
fails = 0


def rec(cid, verdict, detail):
    global fails
    results.append((cid, verdict, detail))
    if verdict == "FAIL":
        fails += 1


def cli_info(dxf):
    p = subprocess.run(["cadcraft-cli", "info", "--compact", str(dxf)],
                       capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"cadcraft-cli info 失败：{p.stderr.strip()}")
    return json.loads(p.stdout)


def cli_cmd(dxf, cmd):
    p = subprocess.run(["cadcraft-cli", "run", str(dxf), "--cmd", cmd],
                       capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"cadcraft-cli run {cmd} 失败：{p.stderr.strip()}")
    for ln in p.stdout.splitlines():
        ln = ln.strip()
        if ln.startswith("{"):
            return json.loads(ln)
    raise RuntimeError(f"{cmd} 无 JSON 输出：{p.stdout.strip()[:200]}")


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    dxf = Path(args[0])
    spec = None
    spec_scale = None
    sheet = None
    scale_arg = None
    lib_root = DEFAULT_LIBRARY
    i = 1
    while i < len(args):
        if args[i] == "--spec" and i + 1 < len(args):
            spec = yaml.safe_load(open(args[i + 1]))
            try:
                spec_scale = spec.get("project", {}).get("drawing_scale")
            except Exception:
                spec_scale = None
            i += 2
        elif args[i] == "--sheet" and i + 1 < len(args):
            sheet = args[i + 1]
            i += 2
        elif args[i] == "--scale" and i + 1 < len(args):
            scale_arg = args[i + 1]
            i += 2
        elif args[i] == "--library-root" and i + 1 < len(args):
            lib_root = Path(args[i + 1])
            i += 2
        else:
            print(f"未知参数：{args[i]}")
            return 2
    want_scale = scale_arg or spec_scale or "1:150"
    want_style = SCALE_STYLE.get(want_scale)
    if not want_style:
        print(f"未知 drawing_scale：{want_scale}（须为 1:50/1:100/1:150/1:200）")
        return 2
    mapping = json.load(open(MAPPING_PATH))
    std_layers = set(mapping["layers"].keys())

    # ---- D2 零跳过（info 最轻，先跑）----
    info = cli_info(dxf)
    skipped = info.get("skipped", {})
    sk_n = skipped.get("count", 0) if isinstance(skipped, dict) else 0
    notes = info.get("readNotes", []) or []
    if sk_n == 0 and not notes:
        rec("D2", "PASS", "skipped=0, readNotes=[]")
    else:
        rec("D2", "FAIL", f"skipped={sk_n}, readNotes={notes}")

    # ---- D1 零杂层（entities 分页取全量图层）----
    layers_seen = {}
    offset = 0
    total = None
    while True:
        r = cli_cmd(dxf, f'entities {{"limit": 5000, "offset": {offset}}}')
        total = r.get("count", 0)
        ents = r.get("entities", [])
        for e in ents:
            ly = e.get("layer", "?")
            layers_seen[ly] = layers_seen.get(ly, 0) + 1
        offset += len(ents)
        if offset >= total or not ents:
            break
    stray = {ly: n for ly, n in layers_seen.items() if ly not in std_layers}
    if stray:
        rec("D1", "FAIL", f"杂层实体{sum(stray.values())}个：{stray}")
    else:
        rec("D1", "PASS", f"{total}实体全在标准图层（{len(layers_seen)}层）")

    # ---- D4 标注样式存在（P3 动态） ----
    ds = cli_cmd(dxf, 'dimstyle.list {}')
    names = set(ds if isinstance(ds, list) else ds.get("styles", ds))
    if isinstance(ds, dict):
        names = set(ds.get("styles", [])) | {k for k in ds if isinstance(k, str)}
    # names 含 current 键等伪项，过滤为样式名（STANDARD/_TCH_*）
    style_names = {n for n in names if n in ("STANDARD",) or n.startswith("_TCH_")}
    if not style_names:
        style_names = set(names)
    if want_style in style_names:
        rec("D4", "PASS", f"含 {want_style}（scale={want_scale}）")
    else:
        rec("D4", "FAIL", f"缺{want_style}（scale={want_scale}），实有{sorted(style_names)}")

    # ---- D3 轴号覆盖（需 --spec；Phase 5 修正：读 _AXISO 属性＋按 --sheet 取子集）----
    if spec is None:
        rec("D3", "SKIP-待输入", "缺 --spec，不判分")
    else:
        numbered = {a["id"] for a in spec["axes_structure"]["numbered_axes"]}
        lettered = {a["id"] for a in spec["axes_structure"]["lettered_axes"]}
        if sheet in ("gable-elevation-1", "gable-elevation-2"):
            want = {"A", "C"}
        elif sheet in ("front-elevation", "rear-elevation"):
            want = set(numbered)
        else:
            want = set(numbered) | set(lettered)
        got = set()
        offlayer = []
        offset = 0
        while True:
            r = cli_cmd(dxf, f'entities {{"type": "Insert", "limit": 500, "offset": {offset}}}')
            total_n = r.get("count", 0)
            ents = r.get("entities", [])
            for e in ents:
                g = e.get("geometry", {})
                if g.get("block") != "_AXISO":
                    continue
                if e.get("layer") != "A-AXIS-NUM":
                    ins = g.get("insert", {})
                    offlayer.append(f'{e.get("layer")}@({ins.get("x")},{ins.get("y")})')
                for a in g.get("attribs", []) or []:
                    if isinstance(a, dict) and a.get("tag") == "A":
                        tx = a.get("text", a.get("value", ""))
                        if isinstance(tx, dict):
                            tx = tx.get("value", "")
                        got.add(str(tx or "").strip())
            offset += len(ents)
            if offset >= total_n or not ents:
                break
        # 兼容：TEXT 式轴号（若有）并入
        offset = 0
        while True:
            r = cli_cmd(dxf, f'texts {{"layer": "A-AXIS-NUM", "limit": 500, "offset": {offset}}}')
            total_t = r.get("count", 0)
            for t in r.get("texts", []):
                got.add((t.get("text") or "").strip())
            offset += r.get("returned", 0)
            if offset >= total_t or not r.get("texts"):
                break
        got.discard("")
        if offlayer:
            rec("D3-LAYER", "WARN", f"_AXISO 非 A-AXIS-NUM 层{len(offlayer)}个：{offlayer[:6]}")
        miss = sorted(want - got)
        if miss:
            rec("D3", "FAIL", f"缺轴号{miss}（图面{sorted(got)}，期望{sorted(want)}，sheet={sheet}）")
        else:
            rec("D3", "PASS", f"轴号覆盖（{len(want)}个期望全命中，图面{len(got)}个，sheet={sheet}）")

    # ---- D5 文本 bbox 碰撞预检（P5，render 前 WARN） ----
    import math
    def _tw(s, h):
        w = 0.0
        for ch in (s or ""):
            o = ord(ch)
            if (0x4E00 <= o <= 0x9FFF) or (0xFF00 <= o <= 0xFFEF) or o > 0x2000:
                w += 1.0 * h
            else:
                w += 0.7 * h
        return w
    def _tbox(at, w, h, rot):
        # 左基线假设，旋转后取 AABB
        x0, y0 = float(at[0]), float(at[1])
        th = math.radians(float(rot or 0))
        cs, sn = math.cos(th), math.sin(th)
        pts = [(0, 0), (w, 0), (w, h), (0, h)]
        xs, ys = [], []
        for px, py in pts:
            xs.append(x0 + px * cs - py * sn)
            ys.append(y0 + px * sn + py * cs)
        return [min(xs), min(ys), max(xs), max(ys)]
    def _overlap(a, b):
        return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
    def _seg_hit_bbox(p, q, bb):
        # 线段与 bbox 相交（含端点在内 + 跨边）
        (x1, y1), (x2, y2) = (float(p[0]), float(p[1])), (float(q[0]), float(q[1]))
        x0, yy0, x1b, y1b = bb
        if x0 <= x1 <= x1b and yy0 <= y1 <= y1b:
            return True
        if x0 <= x2 <= x1b and yy0 <= y2 <= y1b:
            return True
        # 与四边求交（参数法）
        edges = [((x0, yy0), (x1b, yy0)), ((x1b, yy0), (x1b, y1b)),
                 ((x1b, y1b), (x0, y1b)), ((x0, y1b), (x0, yy0))]
        def _x(a, b, c, d):
            r = (b[0] - a[0], b[1] - a[1])
            s = (d[0] - c[0], d[1] - c[1])
            den = r[0] * s[1] - r[1] * s[0]
            if abs(den) < 1e-9:
                return False
            t = ((c[0] - a[0]) * s[1] - (c[1] - a[1]) * s[0]) / den
            u = ((c[0] - a[0]) * r[1] - (c[1] - a[1]) * r[0]) / den
            return 0 <= t <= 1 and 0 <= u <= 1
        return any(_x((x1, y1), (x2, y2), e0, e1) for e0, e1 in edges)
    texts_all = []
    off = 0
    while True:
        r = cli_cmd(dxf, f'texts {{"limit": 1000, "offset": {off}}}')
        tot = r.get("count", 0)
        batch = r.get("texts", [])
        for t in batch:
            # 跳过轴号属性（泡内文字，P4 已避让；泡外 TEXT 式轴号仍判）
            if t.get("type") == "Attribute" and t.get("layer") == "A-AXIS-NUM":
                continue
            tx = t.get("text") or ""
            if not tx.strip():
                continue
            h = float(t.get("height") or 525)
            w = _tw(tx, h)
            bb = _tbox(t.get("at", [0, 0]), w, h, t.get("rotation", 0))
            texts_all.append({"handle": t.get("handle"), "layer": t.get("layer"),
                              "text": tx[:30], "bbox": bb})
        off += r.get("returned", 0)
        if off >= tot or not batch:
            break
    # 轴线段
    axis_segs = []
    off = 0
    while True:
        r = cli_cmd(dxf, f'entities {{"layer": "A-AXIS", "limit": 1000, "offset": {off}}}')
        tot = r.get("count", 0)
        batch = r.get("entities", [])
        for e in batch:
            g = e.get("geometry", {})
            if g.get("type") == "line":
                a, b = g.get("a"), g.get("b")
                if a and b:
                    axis_segs.append({"handle": e.get("handle"),
                                      "a": [a["x"], a["y"]], "b": [b["x"], b["y"]]})
        off += len(batch)
        if off >= tot or not batch:
            break
    # 图元框（墙/柱/沟/设备/洁具/幕墙/门窗：Line/Polyline/Circle/Insert 近似 bbox）
    ent_boxes = []
    for ly in ("A-WALL", "S-COLS", "A-ROOF-DRAIN", "A-CURT", "A-DOOR", "A-WIND",
               "A-EQPM", "A-FIXT", "A-ROOF"):
        off = 0
        while True:
            r = cli_cmd(dxf, f'entities {{"layer": "{ly}", "limit": 1000, "offset": {off}}}')
            tot = r.get("count", 0)
            batch = r.get("entities", [])
            for e in batch:
                g = e.get("geometry", {})
                t = g.get("type")
                bb = None
                try:
                    if t == "line":
                        a, b = g["a"], g["b"]
                        bb = [min(a["x"], b["x"]), min(a["y"], b["y"]),
                              max(a["x"], b["x"]), max(a["y"], b["y"])]
                    elif t in ("lwPolyline", "polyline"):
                        xs = [v["p"]["x"] for v in g.get("vertices", [])]
                        ys = [v["p"]["y"] for v in g.get("vertices", [])]
                        if xs and ys:
                            bb = [min(xs), min(ys), max(xs), max(ys)]
                    elif t == "circle":
                        c, rr = g.get("center", g.get("c")), float(g.get("radius", g.get("r", 0)))
                        if isinstance(c, dict):
                            cx, cy = float(c["x"]), float(c["y"])
                        else:
                            cx, cy = float(c[0]), float(c[1])
                        bb = [cx - rr, cy - rr, cx + rr, cy + rr]
                    elif t == "insert":
                        ins = g.get("insert", {})
                        sc = g.get("scale", {})
                        sx = abs(float(sc.get("x", 1))); sy = abs(float(sc.get("y", 1)))
                        # 按块 footprint 近似：门窗/洁具等取 max(sx,sy) 为半宽？保守取 1500
                        # 更准：用 scale 推 bbox 半经（门窗 scale=mm 级，设备 scale=1 级）
                        if max(sx, sy) > 100:
                            ex = max(sx, sy) / 2
                        else:
                            ex = 1500.0 * max(sx, sy)
                        cx, cy = float(ins["x"]), float(ins["y"])
                        bb = [cx - ex, cy - ex, cx + ex, cy + ex]
                except Exception:
                    bb = None
                if bb:
                    ent_boxes.append({"handle": e.get("handle"), "layer": ly, "bbox": bb})
            off += len(batch)
            if off >= tot or not batch:
                break
    d5_hits = []
    for i in range(len(texts_all)):
        for j in range(i + 1, len(texts_all)):
            if _overlap(texts_all[i]["bbox"], texts_all[j]["bbox"]):
                d5_hits.append(f"text-text {texts_all[i]['handle']}:{texts_all[i]['text']} × {texts_all[j]['handle']}:{texts_all[j]['text']}")
    for t in texts_all:
        for s in axis_segs:
            if _seg_hit_bbox(s["a"], s["b"], t["bbox"]):
                d5_hits.append(f"text-axis {t['handle']}:{t['text']} × A-AXIS:{s['handle']}")
                break
    for t in texts_all:
        for e in ent_boxes:
            if _overlap(t["bbox"], e["bbox"]):
                d5_hits.append(f"text-entity {t['handle']}:{t['text']} × {e['layer']}:{e['handle']}")
                break
    if d5_hits:
        rec("D5", "WARN",
            f"文本碰撞{len(d5_hits)}处（render 前清零，句柄见下）：{d5_hits[:8]}" +
            (f" …还有{len(d5_hits) - 8}处" if len(d5_hits) > 8 else ""))
    else:
        rec("D5", "PASS", f"{len(texts_all)}文本零碰撞（轴线{len(axis_segs)}段，图元框{len(ent_boxes)}个）")

    # ---- C3 制图国标抽检（门控）----
    index = yaml.safe_load(open(lib_root / "index.yaml"))
    slots = [s for s in index.get("codes", []) if "C3" in (s.get("checks") or [])]
    if not slots:
        rec("C3", "SKIP-待规范", "index 无 C3 槽位")
    else:
        for slot in slots:
            code = slot["code"]
            if slot.get("status") != "present" or not slot.get("file"):
                rec("C3", "SKIP-待规范",
                    f"library/ 未投放 {code}（见 library/README.md §1 投放），本项跳过，基础校核继续。")
                continue
            p = lib_root / slot["file"]
            if not p.exists():
                rec("C3", "SKIP-索引损坏", f"{code} file 缺失，先修索引")
                continue
            head = "".join(p.read_text(encoding="utf-8", errors="replace").splitlines(True)[:5])
            if FIXTURE_MARKER in head:
                rec("C3", "NEEDS-REVIEW",
                    f"{code} 命中测试替身：本脚本不自动判制图项，请人工用 entities/texts/dimstyle.list 取值比对")
                continue
            if p.suffix.lower() == ".pdf":
                rec("C3", "NEEDS-REVIEW", f"{code} 为 PDF（{slot['file']}），人工查阅条款后比对字高/线型/标注样式")
                continue
            lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
            maxhits = int(index.get("retrieval", {}).get("max_hits_per_keyword", 3))
            segs = []
            for kw in slot.get("keywords", []) or []:
                hits = [(n + 1, ln) for n, ln in enumerate(lines) if kw.lower() in ln.lower()]
                for n, ln in hits[:maxhits]:
                    segs.append(f"L{n}:{ln.strip()[:80]}")
                if len(hits) > maxhits:
                    segs.append(f"…{kw}还有{len(hits) - maxhits}行")
            rec("C3", "NEEDS-REVIEW",
                f"{code} 命中{len(segs)}行；人工比对清单：字高/线型/标注样式，引用条款号。证据：{' | '.join(segs[:6]) or '无命中行'}")

    # ---- 报告 ----
    print(f"drawing: {dxf} | entities-layers: {len(layers_seen)}")
    for cid, v, d in results:
        print(f"[{cid}] {v} — {d}")
    if fails:
        print(f"RESULT: BLOCKED ({fails} FAIL)")
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
