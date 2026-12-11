#!/usr/bin/env bash
set -euo pipefail
TEMPLATE="${1:-.agents/plugins/arch-drafter/assets/template.dxf}"
SAVE="${2:-.tmp/batch-out.dxf}"
ARGS=()
while IFS= read -r ln; do [ -n "$ln" ] && ARGS+=(--cmd "$ln"); done < "batch.cmds.jsonl"
cadcraft-cli run "$TEMPLATE" "${ARGS[@]}" --save "$SAVE"
echo "SAVE: $SAVE (1 次调用，294 条 --cmd)"
