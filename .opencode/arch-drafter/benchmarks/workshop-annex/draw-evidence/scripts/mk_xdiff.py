#!/usr/bin/env python3
"""T3 跨图 diff 夹具生成器（证据脚本，输出进 draw-evidence/dxf/）。

xdiff-a.dxf：数字轴 16 竖线 + 字母轴 3 横线 + 无号轴 2 条（X51150/Y4500），A-AXIS。
xdiff-b.dxf：同上，无号轴仅 X51150（applies_to 差异演示）。
xdiff-c-neg.dxf：= a，但 x7500 改为 7501（+1mm 篡改，负向）。
配套锚点：draw-evidence/anchor-xdiff.json（手工夹具锚点，非 build_anchor 产物）。
100% 经 cadcraft-cli 在 template.dxf 上绘制（--save 到目标路径，不碰模板）。
"""
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
EV = HERE.parent
TPL = "assets/template.dxf"  # 相对于插件根运行

NUM_X = [0, 7500, 15000, 22500, 30000, 37500, 45000, 50550, 52250, 62700,
         73500, 75600, 82500, 90000, 97500, 105000]
LET_Y = [0, 2400, 9000]


def C(cmd_id, params):
    return f"{cmd_id} {json.dumps(params, ensure_ascii=False)}"


def run(cmds, out):
    import os
    root = HERE.parent.parent.parent.parent  # 插件根
    args = ["cadcraft-cli", "run", str(root / TPL)]
    for c in cmds:
        args += ["--cmd", c]
    args += ["--save", str(out)]
    p = subprocess.run(args, capture_output=True, text=True, cwd=os.getcwd())
    print(out.name, "rc=", p.returncode, (p.stderr or "").strip()[:160])
    assert p.returncode == 0, p.stderr


def cmds_for(extra_v=(), extra_h=(), tamper=None):
    cmds = [C("layer.current", {"name": "A-AXIS"})]
    for x in NUM_X:
        if tamper is not None and x == tamper[0]:
            x = tamper[1]
        cmds.append(C("line", {"points": [[x, -2000], [x, 11000]]}))
    for y in LET_Y:
        cmds.append(C("line", {"points": [[-5000, y], [110000, y]]}))
    for x in extra_v:
        cmds.append(C("line", {"points": [[x, -2000], [x, 11000]]}))
    for y in extra_h:
        cmds.append(C("line", {"points": [[-5000, y], [110000, y]]}))
    return cmds


dxf = EV / "dxf"
dxf.mkdir(exist_ok=True)
run(cmds_for(extra_v=[51150], extra_h=[4500]), dxf / "xdiff-a.dxf")
run(cmds_for(extra_v=[51150]), dxf / "xdiff-b.dxf")
run(cmds_for(extra_v=[51150], extra_h=[4500], tamper=(7500, 7501)),
    dxf / "xdiff-c-neg.dxf")
print("done")
