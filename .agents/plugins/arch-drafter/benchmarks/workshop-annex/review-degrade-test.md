# 验证记录 2：空 library 优雅降级测试（arch-review Phase 3）

- 日期：2026-12-10；执行：分支 openchamber/phase3-library-review @ 737de11。
- 工具：cadcraft-cli 0.21.0 (8c0f7658a3cadea9c9b303bd1cc80b5108328bc6)、agy 1.5.28。
- 前置：`library/index.yaml` 6 槽位 `status` 全 `missing`、`file` 全 `null`（交付态，未投放）。
- 证据（进版本）：`benchmarks/workshop-annex/review-evidence/logs/`（完整 log）+ `dxf/review-pass.dxf`。
- 判定口径：SKILL.md §3 表二"空库行为"列 + §5 输出契约：
  Tier C 全 `SKIP-待规范` + 标准提示语，Tier B/D 照常跑完，总 verdict `PASS`（EXIT 0）。

## 1 画前降级（review_spec.py + 真品 spec + --pending-fixtures 16）

全文输出（`review-evidence/logs/log-degrade-spec.log` 进版本，此处上录）：

```text
=== §P0 validate_spec.py 输出全文 ===
schema: prompt-schema v0.2.0 | spec: .agents/plugins/arch-drafter/benchmarks/workshop-annex/building-spec.yaml
checked: 1576 fields, 264 lists
RESULT: PASS (R1-R6 + R5b 全过)
=== §P0 结束 ===
[B1] PASS — 数字轴16条严格递增
[B2] PASS — 字母轴3条严格递增
[B3] PASS — 轴号无重复
[B4] PASS — 室内外地坪齐全
[B5] PASS — 室内0.0>室外-0.15
[B6] PASS — 8项标高全在[-10,50]m
[B7] PASS — 最大轴跨10800mm
[B8] PASS — 房间包络轴引用全命中
[B9] PASS — 坡度三角配对全合
[B10] PASS — 坡度全在(0,10]%
[B11] PASS — 门窗宽全在(0,3000]mm
[B12] PASS — 洞口沿墙向全落界（含端点）
[B13] WARN — doors.MLC2442[0]法向9150≠墙中线9000（等10处，源窗中线偏心，已知）
[B14] PASS — 洁具缩放无零值
[B15] PASS — 立面轴线全命中标高表（缺项不报错）
[PENDING] PENDING-待实点 — 16台洁具无实点，跳过其点位检查，不编点位（F1）
[C1] SKIP-待规范 — library/ 未投放 GB 50016（见 library/README.md §1 投放），本项跳过，基础校核继续。
[C2] SKIP-待规范 — library/ 未投放 GB 50016（见 library/README.md §1 投放），本项跳过，基础校核继续。
[C4] SKIP-待规范 — library/ 未投放 GB 51245（见 library/README.md §1 投放），本项跳过，基础校核继续。
[C5] SKIP-待规范 — library/ 未投放 GB 50345（见 library/README.md §1 投放），本项跳过，基础校核继续。
[C6] SKIP-待规范 — library/ 未投放 GB 50033（见 library/README.md §1 投放），本项跳过，基础校核继续。
RESULT: PASS
```

EXIT 0。Tier B 15 项跑完（14 PASS + B13 已知 WARN），PENDING 转述 16 台待实点，
Tier C 5 项全 SKIP-待规范且提示语与 SKILL §5 原样一致。

## 2 图面降级（review_drawing.py + review-pass.dxf，不带 --spec）

全文输出（`review-evidence/logs/log-pass-nospec.log` 进版本，此处上录）：

```text
[D2] PASS — skipped=0, readNotes=[]
[D1] PASS — 27实体全在标准图层（6层）
[D4] PASS — 含 _TCH_ARCH&&150
[D3] SKIP-待输入 — 缺 --spec，不判分
[C3] SKIP-待规范 — library/ 未投放 GB/T 50001（见 library/README.md §1 投放），本项跳过，基础校核继续。
[C3] SKIP-待规范 — library/ 未投放 GB/T 50104（见 library/README.md §1 投放），本项跳过，基础校核继续。
RESULT: PASS
```

EXIT 0。D1/D2/D4 基础校核跑完，C3 两槽位 SKIP-待规范，D3 无 --spec 时明确 SKIP-待输入。

## 3 结论

- 空库降级两线皆通：基础校核（Tier B/D）完整执行，国标校核（Tier C）逐项 SKIP + 提示补充，
  总 verdict `PASS`，退出码 0，无静默跳过、无编造条文。
- 降级是真测（非文档）：两次运行均为交付脚本实跑，完整 log 进版本（见 §1–§2 路径）。

## 4 复跑命令（仓库根运行，可直接粘贴；预期两条 EXIT 全 0）

```bash
SPEC=.agents/plugins/arch-drafter/benchmarks/workshop-annex/building-spec.yaml
EV=.agents/plugins/arch-drafter/benchmarks/workshop-annex/review-evidence
python3 .agents/plugins/arch-drafter/skills/arch-review/review_spec.py $SPEC --pending-fixtures 16
python3 .agents/plugins/arch-drafter/skills/arch-review/review_drawing.py $EV/dxf/review-pass.dxf
```
