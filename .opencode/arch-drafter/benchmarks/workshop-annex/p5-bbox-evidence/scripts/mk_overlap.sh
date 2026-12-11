#!/usr/bin/env bash
# P5 故意压线夹具再生（5 文本：2 对重叠 + 3 压轴 + 1 压墙；轴 Y=0，墙 X=8000）
set -euo pipefail
TEMPLATE=".agents/plugins/arch-drafter/assets/template.dxf"
cadcraft-cli run "$TEMPLATE" \
  --cmd 'layer.current {"name": "A-AXIS"}' \
  --cmd 'line {"points": [[0,0],[10000,0]]}' \
  --cmd 'layer.current {"name": "A-ANNO-TEXT"}' \
  --cmd 'text {"at": [1000,0], "text": "出屋面", "height": 525}' \
  --cmd 'text {"at": [1200,100], "text": "变形缝", "height": 525}' \
  --cmd 'text {"at": [5000,-200], "text": "15.000", "height": 525}' \
  --cmd 'text {"at": [5100,-100], "text": "翻边H=700", "height": 525}' \
  --cmd 'layer.current {"name": "A-WALL"}' \
  --cmd 'line {"points": [[8000,-1000],[8000,1000]]}' \
  --cmd 'layer.current {"name": "A-ANNO-TEXT"}' \
  --cmd 'text {"at": [7500,0], "text": "压墙文字", "height": 525}' \
  --save "$1"
# Clean 夹具：2 文本远离轴线，零碰撞
