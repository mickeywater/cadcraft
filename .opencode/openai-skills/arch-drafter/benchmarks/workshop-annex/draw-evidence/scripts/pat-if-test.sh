#!/bin/bash
# T7 .pat 投放机制验证（证据脚本，可直接重跑；只读模板，不落盘 DXF）。
# 在 template.dxf 上画 2000x1000 矩形 → patternText 加载测试图案 TESTDIAG（45° 斜线，
# 间距 100；纯机制测试图案，不进版本、不冒充真图案）→ hatch → export PNG。
# 通过标准：hatch 建成无 unknown pattern 报错 + render 见 45° 斜线。
set -u
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PLUGIN="$SCRIPT_DIR/../../../.."
EV="$PLUGIN/benchmarks/workshop-annex/draw-evidence"
cadcraft-cli run "$PLUGIN/assets/template.dxf" \
  --cmd 'rectang {"p1":[0,0],"p2":[2000,1000]}' \
  --cmd 'hatch {"handles":["{last}"],"pattern":"TESTDIAG","patternText":"*TESTDIAG,interface test 45deg\n45,0,0,0,100\n"}' \
  --export "$EV/renders/pat-if-test.png"
