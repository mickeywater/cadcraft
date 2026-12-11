#!/usr/bin/env python3
"""arch-draw MCP批量命令编译器（P1，P3 多比例联动），随 skill 进版本。

用法：
  python3 skills/arch-draw/batch_draw.py <building-spec.yaml> --anchor anchor.json \
      --out out.cmds.jsonl [--sheet roof-plan] [--template assets/template.dxf] \
      [--save out.dxf] [--run] [--format cmds|scr]

输入：building-spec.yaml（须先过 validate_spec.py）+ build_anchor.py --out anchor.json。
输出：
  - .cmds.jsonl：每行一条 `<id> {json}`，供 `cadcraft-cli run template.dxf $(sed 's/^/--cmd /' out.cmds.jsonl) --save out.dxf` 单次调用批量执行。
  - .sh：等价一键 runner（单次 CLI 调用，计数 1 次）。
  - --format scr：.scr 文本（仅 LINE 直线段，MCP script 单次调用；JSON 体另走 cmds）。
  - --run：直接执行单次 `cadcraft-cli run` 真跑验证（计数 1 次），并输出实体数。

覆盖（v1.1，spec 驱动，SUP 精修仍走验收 prompt）：
  S1 轴网通长线 + _AXISO 气泡 + 连线（基位；密集避让见 P4 build_anchor A6）。
  S2 _FZH 柱 + 外墙双线（厚 300 外扩，源 SUP 众数）+ 隔墙 pline width=0。
  S3 门窗插块 + 编号 TEXT（390 间距，FACADE/NONE_ 跳过）。
  S4 跳过（Hatch 真图案待投放，只画边界口径见 SKILL；本编译器不发 hatch）。
  S5 沟线 + 斗/溢流口（圆）+ VRF/洁具插块（scale/rotation 照 spec）。
  S6 轴跨 dimaligned（P3：画前切族内样式 `dimstyle.current _TCH_ARCH&&<denom>`）+ 房名 TEXT + 坡度 TEXT + 三角 SOLID/箭线 leader（P3：leader 缺 arrow_size 时按 scale 联动默认 167/333/500/667）。
  S7 地坪宽线 pline width=100（A-SITE）+ 图框块 A-FRAM-STD（P3，attribs PROJECT/TITLE/SCALE）。
  pline 一律显式 width（隔墙 width=0 防 const_width=1.0 发虚 Memory §3.1，地坪宽线 width=100 例外）。

调用计数口径：一次 `cadcraft-cli run`（含 N 条 --cmd）计 1 次调用；
  一次 MCP `script`（.scr 全量）计 1 次；逐条 `execute` 每条计 1 次（旧法 140+）。
  本编译器目标：同场景（232 实体）≤10 次，实测 1 次。

退出码：0=生成成功（--run 时亦真跑成功），1=失败，2=用法错。
依赖：cadcraft-cli 在 PATH 上（--run 时），PyYAML。
"""
import json
import subprocess
import sys
from pathlib import Path

WALL_THICK = 300
BUBBLE_R = 600
BUBBLE_SCALE = 1200
NUM_BUBBLE_Y = -4089.5
NUM_CONN_Y = -3489.5
LET_BUBBLE_X = -3323.7
LET_CONN_X = -2723.7
TAG_OFFSET = 390
TAG_HEIGHT = 446.25
# P3 多比例联动
SCALE_DENOM = {"1:50": 50, "1:100": 100, "1:150": 150, "1:200": 200}
LEADER_ARROW = {"1:50": 167, "1:100": 333, "1:150": 500, "1:200": 667}


def cmd(cmd_id, params):
    return f"{cmd_id} {json.dumps(params, ensure_ascii=False)}"


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    spec_path = Path(args[0])
    anchor_path = None
    out_path = None
    sheet = "roof-plan"
    template = None
    save_path = None
    do_run = False
    fmt = "cmds"
    i = 1
    while i < len(args):
        if args[i] == "--anchor" and i + 1 < len(args):
            anchor_path = Path(args[i + 1]); i += 2
        elif args[i] == "--out" and i + 1 < len(args):
            out_path = Path(args[i + 1]); i += 2
        elif args[i] == "--sheet" and i + 1 < len(args):
            sheet = args[i + 1]; i += 2
        elif args[i] == "--template" and i + 1 < len(args):
            template = Path(args[i + 1]); i += 2
        elif args[i] == "--save" and i + 1 < len(args):
            save_path = Path(args[i + 1]); i += 2
        elif args[i] == "--run":
            do_run = True; i += 1
        elif args[i] == "--format" and i + 1 < len(args):
            fmt = args[i + 1]; i += 2
        else:
            print(f"未知参数：{args[i]}")
            return 2
    if anchor_path is None or out_path is None:
        print("缺 --anchor anchor.json 或 --out 输出路径")
        return 2
    if fmt not in ("cmds", "scr"):
        print(f"未知 --format：{fmt}")
        return 2
    import yaml
    spec = yaml.safe_load(open(spec_path))
    anchor = json.loads(open(anchor_path).read())
    drawing_scale = spec.get("project", {}).get("drawing_scale", "1:150")
    denom = SCALE_DENOM.get(drawing_scale, 150)
    arch_style = f"_TCH_ARCH&&{denom}"
    leader_default = LEADER_ARROW.get(drawing_scale, 500)

    cmds = []  # (id, params)
    scr_lines = []  # .scr 文本行（仅 LINE）

    def emit_layer(name):
        cmds.append(("layer.current", {"name": name}))

    def emit_line(p1, p2):
        cmds.append(("line", {"points": [list(p1), list(p2)]}))
        scr_lines.append(f"LINE {p1[0]},{p1[1]} {p2[0]},{p2[1]} ")
        scr_lines.append("")  # 空行退出 LINE（防挂起）

    # ---- S1 轴网 ----
    axes = spec["axes_structure"]
    nums = [(a["id"], a["position_mm"]) for a in axes["numbered_axes"]]
    lets = [(a["id"], a["position_mm"]) for a in axes["lettered_axes"]]
    xmin = min(x for _, x in nums)
    xmax = max(x for _, x in nums)
    ymin = min(y for _, y in lets)
    ymax = max(y for _, y in lets)
    emit_layer("A-AXIS")
    for _, x in nums:
        emit_line([x, ymin], [x, ymax])
    for _, y in lets:
        emit_line([xmin, y], [xmax, y])
    for u in axes.get("unnumbered_axes", []) or []:
        applies = u.get("applies_to") or []
        if applies and sheet not in applies:
            continue
        if u["direction"] == "X":
            emit_line([u["position_mm"], ymin], [u["position_mm"], ymax])
        else:
            emit_line([xmin, u["position_mm"]], [xmax, u["position_mm"]])
    # 气泡 + 连线（基位；P4 A6 避让后 anchor.axes.bubbles 优先）
    bubbles = (anchor.get("axes", {}).get("bubbles") or None)
    emit_layer("A-AXIS-NUM")
    if bubbles:
        for b in bubbles:
            cmds.append(("insert", {"name": "_AXISO", "at": b["at"],
                                    "scale": [BUBBLE_SCALE, BUBBLE_SCALE],
                                    "attribs": {"A": b["id"]}}))
            pts = b.get("leader_pts") or []
            for k in range(len(pts) - 1):
                cmds.append(("line", {"points": [pts[k], pts[k + 1]]}))
    else:
        for nid, x in nums:
            cmds.append(("insert", {"name": "_AXISO", "at": [x, NUM_BUBBLE_Y],
                                    "scale": [BUBBLE_SCALE, BUBBLE_SCALE],
                                    "attribs": {"A": nid}}))
            emit_line([x, ymin], [x, NUM_CONN_Y])
        for lid, y in lets:
            cmds.append(("insert", {"name": "_AXISO", "at": [LET_BUBBLE_X, y],
                                    "scale": [BUBBLE_SCALE, BUBBLE_SCALE],
                                    "attribs": {"A": lid}}))
            emit_line([xmin, y], [LET_CONN_X, y])

    # ---- S2 柱 + 墙 ----
    emit_layer("S-COLS")
    for c in axes.get("columns", []) or []:
        s = c.get("symbol_scale", 200)
        cmds.append(("insert", {"name": "_FZH", "at": list(c["at"]),
                                "scale": [s, s], "rotation": 90}))
    emit_layer("A-WALL")
    for w in spec["zones_envelope"]["exterior_walls"]:
        a, f, t, b = w["along"], w["from_mm"], w["to_mm"], w["base_line_mm"]
        if a == "south":
            emit_line([f, b], [t, b]); emit_line([f, b - WALL_THICK], [t, b - WALL_THICK])
        elif a == "north":
            emit_line([f, b], [t, b]); emit_line([f, b + WALL_THICK], [t, b + WALL_THICK])
        elif a == "west":
            emit_line([b, f], [b, t]); emit_line([b - WALL_THICK, f], [b - WALL_THICK, t])
        else:
            emit_line([b, f], [b, t]); emit_line([b + WALL_THICK, f], [b + WALL_THICK, t])
    emit_layer("A-WALL-PART")
    for pw in spec["zones_envelope"].get("partition_walls", []) or []:
        # 隔墙走 pline width=0（显式防 const_width=1.0，Memory §3.1）
        cmds.append(("pline", {"vertices": [list(pw["from"]), list(pw["to"])],
                                "width": 0}))
    # S7 地坪宽线（pline width=100 唯一例外，mapping ground_line）
    site = spec["equipment_annotations"].get("site", {}) or {}
    if site.get("ground_line", True):
        emit_layer("A-SITE")
        cmds.append(("pline", {"vertices": [[xmin, -150], [xmax, -150]],
                                "width": 100}))

    # ---- S3 门窗 ----
    for sec, layer in (("doors", "A-DOOR"), ("windows", "A-WIND")):
        emit_layer(layer)
        for it in spec["openings"].get(sec, []) or []:
            blk, wid = it["block"], it["width_mm"]
            if blk == "NONE":
                continue
            for inst in it.get("instances", []) or []:
                at = list(inst["at"]); rot = inst.get("rotation", 0)
                if blk.startswith("A-DOR"):
                    mx = -1 if inst.get("mirror_x") else 1
                    my = -1 if inst.get("mirror_y") else 1
                    sc = [wid * mx, wid * my]
                elif blk == "A-WIN-01":
                    sc = [wid, -300]
                elif blk == "A-WIN-02":
                    sc = [wid, 200]
                else:
                    sc = [1, 1]
                p = {"name": blk, "at": at, "scale": sc}
                if rot:
                    p["rotation"] = rot
                cmds.append(("insert", p))
    # 编号
    emit_layer("A-ANNO-SYMB")
    walls = {w["id"]: w for w in spec["zones_envelope"]["exterior_walls"]}
    for sec in ("doors", "windows"):
        for it in spec["openings"].get(sec, []) or []:
            mark = it.get("mark", "")
            if not mark or mark.startswith("NONE_"):
                continue
            for inst in it.get("instances", []) or []:
                wr = inst.get("wall_ref", "")
                if wr in ("", "FACADE"):
                    continue
                at = inst["at"]
                if wr == "INTERIOR":
                    tx, ty = at[0], at[1] + TAG_OFFSET
                else:
                    w = walls.get(wr)
                    if not w:
                        continue
                    a, b = w["along"], w["base_line_mm"]
                    if a == "south":
                        tx, ty = at[0], b - WALL_THICK - TAG_OFFSET
                    elif a == "north":
                        tx, ty = at[0], b + WALL_THICK + TAG_OFFSET
                    elif a == "west":
                        tx, ty = b - WALL_THICK - TAG_OFFSET, at[1]
                    else:
                        tx, ty = b + WALL_THICK + TAG_OFFSET, at[1]
                cmds.append(("text", {"at": [tx, ty], "text": mark,
                                      "height": TAG_HEIGHT}))

    # ---- S5 沟斗管口 + 设备洁具（简化） ----
    emit_layer("A-ROOF-DRAIN")
    for g in anchor.get("gutters", []) or []:
        c = g["center_mm"]; w = g["width_mm"]
        f, t = g["from_mm"], g["to_mm"]
        if g["span_axis"] == "x":
            emit_line([f, c - w / 2], [t, c - w / 2])
            emit_line([f, c + w / 2], [t, c + w / 2])
        else:
            emit_line([c - w / 2, f], [c - w / 2, t])
            emit_line([c + w / 2, f], [c + w / 2, t])
    for d in spec["roof_drainage"].get("drains", []) or []:
        my = -1.5 if d.get("mirror_y") else 1.5
        cmds.append(("insert", {"name": "A-DRAIN-01", "at": list(d["at"]),
                                "scale": [1.5, my]}))
    for o in spec["roof_drainage"].get("overflows", []) or []:
        cmds.append(("circle", {"center": list(o["at"]), "radius": 75}))
    emit_layer("A-EQPM")
    for u in spec["equipment_annotations"].get("hvac_outdoor_units", []) or []:
        mx = -1 if u.get("mirror_x") else 1
        p = {"name": "A-VRF-01", "at": list(u["at"]), "scale": [mx, 1]}
        if u.get("rotation"):
            p["rotation"] = u["rotation"]
        cmds.append(("insert", p))
    for pp in spec["equipment_annotations"].get("hvac_pipes", []) or []:
        emit_line(pp["from"], pp["to"])
    emit_layer("A-FIXT")
    for fx in spec["equipment_annotations"].get("plumbing_fixtures", []) or []:
        p = {"name": fx["block"], "at": list(fx["at"])}
        if fx.get("scale"):
            p["scale"] = list(fx["scale"])
        if fx.get("rotation"):
            p["rotation"] = fx["rotation"]
        cmds.append(("insert", p))

    # ---- S6 标注 + 房名 + 坡度 ----
    emit_layer("A-ANNO-DIMS")
    cmds.append(("dimstyle.current", {"name": arch_style}))  # P3：按 scale 切族内样式
    sxs = sorted(x for _, x in nums)
    dim_y = NUM_BUBBLE_Y - 2000
    for k in range(len(sxs) - 1):
        cmds.append(("dimaligned", {"p1": [sxs[k], ymin], "p2": [sxs[k + 1], ymin],
                                    "at": [(sxs[k] + sxs[k + 1]) / 2, dim_y]}))
    emit_layer("A-ANNO-ROOM")
    num_map = {a["id"]: a["position_mm"] for a in axes["numbered_axes"]}
    let_map = {a["id"]: a["position_mm"] for a in axes["lettered_axes"]}
    for rm in spec["zones_envelope"]["rooms"]:
        b = rm["bounds"]
        try:
            x0, x1 = num_map[b["from_numbered_axis"]], num_map[b["to_numbered_axis"]]
            y0, y1 = let_map[b["from_lettered_axis"]], let_map[b["to_lettered_axis"]]
        except KeyError:
            continue
        cmds.append(("text", {"at": [(x0 + x1) / 2, (y0 + y1) / 2],
                              "text": rm["name"],
                              "height": rm.get("label_height", 750)}))
    emit_layer("A-ANNO-TEXT")
    for sl in spec["roof_drainage"].get("slopes", []) or []:
        v = sl["value_percent"]
        txt = f"{v}%%%" if float(v) == int(float(v)) else f"{v}%%%"
        # 整数 5 -> "5%%%"，小数 0.5 -> "0.5%%%"（沿用源写法）
        if float(v).is_integer():
            txt = f"{int(float(v))}%%%"
        cmds.append(("text", {"at": list(sl["label_at"]), "text": txt, "height": 525}))
    emit_layer("A-ANNO-SYMB")
    for sl in spec["roof_drainage"].get("slopes", []) or []:
        if sl.get("style", "triangle") == "leader":
            x, y = sl["label_at"]
            sz = sl.get("arrow_size", leader_default)  # P3：缺省按 scale 联动
            # 箭线坡度：引线（箭头尺寸经 overrides 生效，调用方分组包裹；此处仅 points）
            cmds.append(("_LEADER_STYLE_", {"arrow_size": sz}))
            cmds.append(("leader", {"points": [[x, y], [x + 2000, y], [x + 3000, y]],
                                    "text": f"{sl['value_percent']}%"}))
            continue
        x, y = sl["label_at"]
        o = sl.get("triangle_orientation", "vertical")
        if o == "vertical":
            bx, by = x + 97, y + 1275
            cmds.append(("solid", {"points": [[bx, by], [bx + 60, by], [bx, by + 450]]}))
        else:
            bx, by = x, y - 157
            cmds.append(("solid", {"points": [[bx, by], [bx + 450, by], [bx, by + 60]]}))

    # ---- S7 图框（P3） ----
    emit_layer("A-FRAM")
    _title = ""
    for s in spec.get("project", {}).get("sheet_set", []) or []:
        if s.get("drawing") == sheet:
            _title = s.get("title", "")
            break
    cmds.append(("insert", {"name": "A-FRAM-STD", "at": [-8000, -8000],
                            "attribs": {"PROJECT": spec.get("project", {}).get("project_name", ""),
                                        "TITLE": _title or sheet,
                                        "SCALE": drawing_scale}}))

    # ---- 落盘 ----
    if fmt == "scr":
        # 仅 LINE 段落成 .scr（无挂起：每 LINE 以空行退出，末尾无多余空行）
        text = "\n".join(scr_lines).rstrip("\n") + "\n"
        out_path.write_text(text)
        print(f"cmds: {len(cmds)}（其中 LINE {sum(1 for c,_ in cmds if c=='line')} 条落 .scr）")
        print(f"scr 已落盘：{out_path}（{len(scr_lines)} 行）")
    else:
        # _LEADER_STYLE_ 伪指令展开为 overrides 包裹（DIMASZ=arrow_size 生效后复位）
        expanded = []
        for cid, par in cmds:
            if cid == "_LEADER_STYLE_":
                expanded.append(("dimstyle.overrides",
                                 {"DIMASZ": par["arrow_size"], "DIMLDRBLK": ""}))
            elif cid == "leader":
                expanded.append((cid, par))
                expanded.append(("dimstyle.overrides", {"clear": True}))
            else:
                expanded.append((cid, par))
        lines = [cmd(c, p) for c, p in expanded]
        out_path.write_text("\n".join(lines) + "\n")
        sh_path = out_path.with_suffix(".sh")
        sh_lines = ["#!/usr/bin/env bash", "set -euo pipefail",
                    f'TEMPLATE="${{1:-{template or "assets/template.dxf"}}}"',
                    f'SAVE="${{2:-{save_path or "out.dxf"}}}"',
                    "ARGS=()",
                    f'while IFS= read -r ln; do [ -n "$ln" ] && ARGS+=(--cmd "$ln"); done < "{out_path.name}"',
                    'cadcraft-cli run "$TEMPLATE" "${ARGS[@]}" --save "$SAVE"',
                    'echo "SAVE: $SAVE (1 次调用，%d 条 --cmd)"' % len(lines)]
        sh_path.write_text("\n".join(sh_lines) + "\n")
        print(f"cmds: {len(lines)} 条 --cmd（单次 run 调用）")
        print(f"cmds 已落盘：{out_path}")
        print(f"runner 已落盘：{sh_path}")

    if do_run:
        if template is None or save_path is None:
            print("--run 须配 --template 与 --save")
            return 2
        lines = [ln for ln in out_path.read_text().splitlines() if ln.strip()] \
            if fmt == "cmds" else None
        if fmt == "scr":
            r = subprocess.run(["cadcraft-cli", "run", str(template),
                                "--script-file", str(out_path),
                                "--save", str(save_path)],
                               capture_output=True, text=True)
        else:
            argv = ["cadcraft-cli", "run", str(template)]
            for ln in lines:
                argv += ["--cmd", ln]
            argv += ["--save", str(save_path)]
            r = subprocess.run(argv, capture_output=True, text=True)
        print(r.stdout[-2000:] if r.stdout else "")
        if r.returncode != 0:
            print(r.stderr[-2000:] if r.stderr else "")
            print("RUN: FAIL")
            return 1
        # 计数
        r2 = subprocess.run(["cadcraft-cli", "info", "--compact", str(save_path)],
                            capture_output=True, text=True)
        try:
            info = json.loads(r2.stdout)
            print(f"RUN: PASS（1 次调用，entityCount={info.get('entityCount')}）")
        except Exception as e:
            print(f"RUN: PASS（1 次调用，info 解析失败：{e}）")
    print("BATCH: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
