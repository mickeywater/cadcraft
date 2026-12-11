#!/usr/bin/env bash
set -euo pipefail
TEMPLATE=".agents/plugins/arch-drafter/assets/template.dxf"
cadcraft-cli run "$TEMPLATE" \
  --cmd 'layer.current {"name": "A-AXIS"}' \
  --cmd 'line {"points": [[0,0],[10000,0]]}' \
  --cmd 'layer.current {"name": "A-ANNO-TEXT"}' \
  --cmd 'text {"at": [1000,5000], "text": " clean1", "height": 525}' \
  --cmd 'text {"at": [5000,5000], "text": "clean2", "height": 525}' \
  --save "$1"
