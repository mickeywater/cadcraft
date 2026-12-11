# draw-evidence（Phase 4 arch-draw 自测证据，进版本）

| 证据 | 文件 | 说明 |
|---|---|---|
| T3 跨图 diff 夹具 | `dxf/xdiff-a.dxf`、`dxf/xdiff-b.dxf`、`dxf/xdiff-c-neg.dxf` | a/b 轴网正确（b 无号轴少 Y4500，applies_to 差异）；c-neg x7500→7501 |
| T3 夹具锚点 | `anchor-xdiff.json` | 手工夹具锚点（键结构同 anchor.json，非 build_anchor 产物） |
| T3 diff 记录 | `logs/xdiff.log` | a/b `XDIFF: PASS`，c-neg 准确拦截（缺 X7500/多 X7501） |
| T5 A3 负向 | `specs/neg-a3-tamper.yaml` + `logs/log-anchor-neg.log` | G1 中项 +1mm 篡改 → `[FAIL] A3-value`，其余组仍 PASS |
| T4 WARN 聚合 | `logs/run-*.log`（6 份夹具）+ `logs/warnagg.log` | 三套 grep 口径跑通：A4-offcenter/R5c 计 6 升级，B13(5/6)/PENDING(1/6)不升级 |
| T7 .pat 机制 | `renders/pat-if-test.png` + `logs/pat-if-test.log` | patternText TESTDIAG 45° 一次跑通并渲染正确 |
| 再生脚本 | `scripts/mk_xdiff.py`、`scripts/xdiff.py`、`scripts/pat-if-test.sh` | 夹具生成 / 跨图 diff / 机制验证，仓库根可直接重跑 |

复跑（仓库根）：
```bash
python3 .agents/plugins/arch-drafter/benchmarks/workshop-annex/draw-evidence/scripts/mk_xdiff.py
python3 .agents/plugins/arch-drafter/benchmarks/workshop-annex/draw-evidence/scripts/xdiff.py \
  .agents/plugins/arch-drafter/benchmarks/workshop-annex/draw-evidence/anchor-xdiff.json \
  fx-a=.agents/plugins/arch-drafter/benchmarks/workshop-annex/draw-evidence/dxf/xdiff-a.dxf \
  fx-b=.agents/plugins/arch-drafter/benchmarks/workshop-annex/draw-evidence/dxf/xdiff-b.dxf --class plane
bash .agents/plugins/arch-drafter/benchmarks/workshop-annex/draw-evidence/scripts/pat-if-test.sh
```
