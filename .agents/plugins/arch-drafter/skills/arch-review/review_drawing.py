#!/usr/bin/env python3
"""arch-review 图面校对器（Tier D + Tier C-plot C3），随 skill 进版本（E1）。

用法：python3 skills/arch-review/review_drawing.py <drawing.dxf>
         [--spec building-spec.yaml] [--sheet <英文图名>] [--library-root PATH] [--scale 1:100]
退出码：0=PASS，1=BLOCKED。SKIP-*/NEEDS-REVIEW 不阻塞，但须入运行记录。
口径：SKILL.md §3 表二(C3)/表三；依赖 cadcraft-cli 在 PATH 上。
D3（Phase 5 修正）：读 _AXISO 插入属性（entities attributes），不用 TEXT；
--sheet 决定期望子集（山墙 {A,C}、正/后立面数字轴全集、屋面/地面全集 19；缺省全集）。
D4（P3 动态）：按 drawing_scale 取族内对应项（--scale 优先，次取 --spec，缺省 1:150）。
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
