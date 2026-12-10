#!/usr/bin/env python3
"""Phase 3 测试 DXF 生成器（中间脚本，放 .tmp/，不进版本）。
stray.dxf：1 条杂层线（D1 拦截演示）；pass.dxf：极简车间图全过版；
fail.dxf：缺轴号版（D3+R2 拦截演示）。"""
import subprocess

TPL = ".agents/plugins/arch-drafter/assets/template.dxf"
NUM_AXES = [("1", 0), ("3", 7500), ("4", 15000), ("5", 22500), ("6", 30000),
            ("7", 37500), ("8", 45000), ("9", 50550), ("10", 52250),
            ("11", 62700), ("12", 73500), ("13", 75600), ("14", 82500),
            ("15", 90000), ("16", 97500), ("18", 105000)]
LET_AXES = [("A", 0), ("B", 2400), ("C", 9000)]


def run(cmds, out):
    args = ["cadcraft-cli", "run", TPL]
    for c in cmds:
        args += ["--cmd", c]
    args += ["--save", out]
    p = subprocess.run(args, capture_output=True, text=True)
    print(out, "rc=", p.returncode, (p.stderr or "").strip()[:200])
    assert p.returncode == 0, p.stderr


def C(cmd_id, params):
    import json
    return f"{cmd_id} {json.dumps(params, ensure_ascii=False)}"


# 1 杂层版
run([C("layer.new", {"name": "JUNK", "current": True}),
     C("line", {"points": [[0, 0], [1000, 1000]]})], ".tmp/stray.dxf")

# 2/3 车间图（fail 版跳过轴号文字）
for name, with_nums in (("pass", True), ("fail", False)):
    cmds = [C("layer.current", {"name": "A-WALL"}),
            C("rectang", {"p1": [0, 0], "p2": [105000, 9000]}),
            C("layer.current", {"name": "A-AXIS"}),
            C("line", {"points": [[0, -2000], [0, 11000]]}),
            C("line", {"points": [[105000, -2000], [105000, 11000]]}),
            C("line", {"points": [[-5000, 0], [110000, 0]]}),
            C("line", {"points": [[-5000, 9000], [110000, 9000]]})]
    if with_nums:
        cmds.append(C("layer.current", {"name": "A-AXIS-NUM"}))
        for tid, x in NUM_AXES:
            cmds.append(C("text", {"at": [x, -1500], "text": tid, "height": 750}))
        for tid, y in LET_AXES:
            cmds.append(C("text", {"at": [-3000, y], "text": tid, "height": 750}))
    cmds += [C("layer.current", {"name": "A-DOOR"}),
             C("insert", {"name": "A-DOR-01", "at": [5000, 0]}),
             C("layer.current", {"name": "A-ANNO-TEXT"}),
             C("text", {"at": [50000, 11000], "text": "测试车间图", "height": 750}),
             C("layer.current", {"name": "A-FRAM"}),
             C("rectang", {"p1": [-8000, -5000], "p2": [113000, 14000]})]
    run(cmds, f".tmp/review-{name}.dxf")
print("done")
