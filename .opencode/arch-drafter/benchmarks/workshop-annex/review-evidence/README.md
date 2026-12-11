# review-evidence/ — Phase 3 验证证据（进版本，可复验）

对应记录：`../review-violation-test.md`（记录 1）、`../review-degrade-test.md`（记录 2）。
以下命令一律在仓库根运行。

## 内容

- `specs/v-*.yaml`：14 个违规 spec（13 拦截例 + v-c1 Tier C 例），由真品 spec 单点注入。
- `dxf/`：`stray.dxf`（JUNK 杂层）、`review-pass.dxf`（全过）、`review-fail.dxf`（缺轴号）、`r5-pass.dxf`/`r5-fail.dxf`（R5 端到端 0mm/1mm）。
- `mocklib/`：GB50016 fixture（`C1_min_door_width_mm: 900`，TEST ONLY 非国标）。
- `mocklib2/`：关键词检索文本（TEST ONLY 非规范内容）。
- `logs/`：4 份完整运行 log（降级 spec、图面、杂层、违规全集）。
- `scripts/`：`mk_violation_specs.py`、`mk_test_dxf.py`（再生器，输出写 `.tmp/`）。
- `png/`：`review-pass.png`、`review-fail.png`（Render 自检底图）。

## 复验（最小集，3 条）

```bash
python3 .agents/plugins/arch-drafter/skills/arch-review/review_spec.py .agents/plugins/arch-drafter/benchmarks/workshop-annex/review-evidence/specs/v-b1.yaml
python3 .agents/plugins/arch-drafter/skills/arch-review/review_drawing.py .agents/plugins/arch-drafter/benchmarks/workshop-annex/review-evidence/dxf/stray.dxf
python3 .agents/plugins/arch-drafter/skills/arch-review/review_spec.py .agents/plugins/arch-drafter/benchmarks/workshop-annex/building-spec.yaml --pending-fixtures 16
```

预期：第 1 条 `BLOCKED (1 FAIL)`（B1），第 2 条 `BLOCKED (1 FAIL)`（D1），第 3 条 `PASS`。
全集复跑命令见两份记录末尾"复跑命令"节。
