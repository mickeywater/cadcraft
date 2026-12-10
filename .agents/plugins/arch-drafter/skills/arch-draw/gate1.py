#!/usr/bin/env python3
"""arch-draw 存盘前门禁一自查器（Step 5 存盘关口），随 skill 进版本。

用法：python3 .agents/plugins/arch-drafter/skills/arch-draw/gate1.py <drawing.dxf>
G1 零杂层：全量实体图层 ⊆ mapping-schema.json 图层全集（杂层 FAIL 列名+计数）。
G2 零跳过：info skipped.count==0 且 readNotes==[]。
G3 标注样式：含 _TCH_ARCH&&150。
G4 图层属性：26 个标准图层 color+linetype 与 mapping 逐项一致（缺层/漂移 FAIL）。
定位：画方自查（轻量无库依赖），与审方的 review_drawing.py 同源（同读
mapping-schema.json），规则重叠是刻意的双人复核：自查过后再交审计。
输出：GATE1: PASS/FAIL + 逐项证据行。退出码：0=PASS，1=FAIL，2=用法错。
依赖：cadcraft-cli 在 PATH 上。
"""
import json
import subprocess
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent
MAPPING_PATH = SKILL_DIR / "../../assets/mapping-schema.json"

ACI_NAMES = {1: "Red", 2: "Yellow", 3: "Green", 4: "Cyan",
             5: "Blue", 6: "Magenta", 7: "White"}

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
        if ln.strip().startswith("{"):
            return json.loads(ln)
    raise RuntimeError(f"{cmd} 无 JSON 输出：{p.stdout.strip()[:200]}")


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if len(args) != 1:
        print(f"未知参数：{args[1:]}")
        return 2
    dxf = Path(args[0])
    mapping = json.load(open(MAPPING_PATH))
    std_layers = mapping["layers"]

    # ---- G2 零跳过（info 最轻，先跑）----
    info = cli_info(dxf)
    skipped = info.get("skipped", {})
    sk_n = skipped.get("count", 0) if isinstance(skipped, dict) else 0
    notes = info.get("readNotes", []) or []
    if sk_n == 0 and not notes:
        rec("G2", "PASS", "skipped=0, readNotes=[]")
    else:
        rec("G2", "FAIL", f"skipped={sk_n}, readNotes={notes}")

    # ---- G1 零杂层 ----
    layers_seen = {}
    offset, total = 0, None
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
        rec("G1", "FAIL", f"杂层实体{sum(stray.values())}个：{stray}")
    else:
        rec("G1", "PASS", f"{total}实体全在标准图层（{len(layers_seen)}层）")

    # ---- G3 标注样式 ----
    ds = cli_cmd(dxf, "dimstyle.list {}")
    names = set(ds if isinstance(ds, list) else ds.get("styles", []))
    if "_TCH_ARCH&&150" in names:
        rec("G3", "PASS", "含 _TCH_ARCH&&150")
    else:
        rec("G3", "FAIL", f"缺_TCH_ARCH&&150，实有{sorted(names)}")

    # ---- G4 图层属性 ----
    lay = cli_cmd(dxf, "layer {}")
    got = {l["name"]: l for l in lay.get("layers", [])}
    missing = [n for n in std_layers if n not in got]
    extra = [n for n in got if n not in std_layers]
    drift = []
    for n, want in std_layers.items():
        if n not in got:
            continue
        exp_color = ACI_NAMES.get(want["color"], f"Color {want['color']}")
        if got[n].get("color") != exp_color:
            drift.append(f"{n}色{got[n].get('color')}≠{exp_color}")
        if got[n].get("linetype") != want["linetype"]:
            drift.append(f"{n}线型{got[n].get('linetype')}≠{want['linetype']}")
    if missing or extra or drift:
        rec("G4", "FAIL",
            f"缺层{missing} 多层{extra} 漂移{drift}")
    else:
        rec("G4", "PASS", f"{len(std_layers)}层属性与mapping一致")

    for cid, verdict, detail in results:
        print(f"[{verdict}] {cid}: {detail}")
    if fails:
        print(f"GATE1: FAIL — {fails}项拦截")
        return 1
    print("GATE1: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
