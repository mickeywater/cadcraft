#!/usr/bin/env bash
set -euo pipefail
TEMPLATE=".agents/plugins/arch-drafter/assets/template.dxf"
cp "$TEMPLATE" /tmp/template-p3-backup.dxf
echo "backup -> /tmp/template-p3-backup.dxf"
# Arch styles 50/100/200 (150 exists): scale factor = denom/150
# 50: arrow 50, text 175, extExtend 125, extOffset 150, gap 50
# 100: arrow 100, text 350, extExtend 250, extOffset 300, gap 100
# 200: arrow 200, text 700, extExtend 500, extOffset 600, gap 200
# Leader styles 50/100/150/200: arrow 167/333/500/667 (500*scale/150 rounded), others same as arch?
# For leaders, textHeight same as arch? Or 525? Use arch textHeight per scale for consistency.
cadcraft-cli run "$TEMPLATE" \
  --cmd 'dimstyle {"name": "_TCH_ARCH&&50", "arrowSize": 50, "textHeight": 175, "extExtend": 125, "extOffset": 150, "textGap": 50}' \
  --cmd 'dimstyle {"name": "_TCH_ARCH&&100", "arrowSize": 100, "textHeight": 350, "extExtend": 250, "extOffset": 300, "textGap": 100}' \
  --cmd 'dimstyle {"name": "_TCH_ARCH&&200", "arrowSize": 200, "textHeight": 700, "extExtend": 500, "extOffset": 600, "textGap": 200}' \
  --cmd 'dimstyle {"name": "_TCH_LEADER&&50", "arrowSize": 167, "textHeight": 175, "extExtend": 125, "extOffset": 150, "textGap": 50}' \
  --cmd 'dimstyle {"name": "_TCH_LEADER&&100", "arrowSize": 333, "textHeight": 350, "extExtend": 250, "extOffset": 300, "textGap": 100}' \
  --cmd 'dimstyle {"name": "_TCH_LEADER&&150", "arrowSize": 500, "textHeight": 525, "extExtend": 375, "extOffset": 450, "textGap": 150}' \
  --cmd 'dimstyle {"name": "_TCH_LEADER&&200", "arrowSize": 667, "textHeight": 700, "extExtend": 500, "extOffset": 600, "textGap": 200}' \
  --cmd 'dimstyle.current {"name": "_TCH_ARCH&&150"}' \
  --cmd 'layer.current {"name": "A-FRAM"}' \
  --cmd 'rectang {"p1": [0,0], "p2": [126150,89100]}' \
  --cmd 'rectang {"p1": [1500,1500], "p2": [124650,87600]}' \
  --cmd 'attdef {"tag": "PROJECT", "at": [100000,3000], "text": "项目", "height": 750}' \
  --cmd 'attdef {"tag": "TITLE", "at": [100000,2000], "text": "图题", "height": 1050}' \
  --cmd 'attdef {"tag": "SCALE", "at": [100000,1000], "text": "1:150", "height": 750}' \
  --cmd 'selectall {}' \
  --cmd 'block {"name": "A-FRAM-STD", "base": [0,0], "keep": "delete", "description": "Standard frame A1 with PROJECT/TITLE/SCALE attdefs (P3)"}' \
  --cmd 'dimstyle.list {}' \
  --cmd 'blocks.list {}' \
  --save "$TEMPLATE" --in-place 2>&1 | tail -n 20
echo "===verify==="
cadcraft-cli info "$TEMPLATE" --compact | python3 -c "import json,sys; d=json.load(sys.stdin); print('entities',d['entityCount'],'dimStyles',d['dimStyles'],'blocks',len(d['blocks']),'hasFram',('A-FRAM-STD' in d['blocks']))"
