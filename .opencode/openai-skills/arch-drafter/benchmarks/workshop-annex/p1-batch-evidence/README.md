# P1 批量编译器验证记录（2026-12-11）

- 目标：单图 140+ 次 MCP 调用压缩至 ≤10 次，消除空行挂起与漏写错位。
- 交付：`skills/arch-draw/batch_draw.py`（随 skill 进版本）+ 本证据目录。
- 输入：`benchmarks/workshop-annex/building-spec.yaml`（v0.4.0）+ `build_anchor.py --out anchor.json`（`logs/anchor.json`）。
- 方法：`batch_draw.py --out cmds/batch.cmds.jsonl --sheet roof-plan --template assets/template.dxf --save dxf/batch-out.dxf --run`（单次 `cadcraft-cli run`，含 N 条 `--cmd` 计 1 次调用）。
- 结果：
  - `cmds/batch.cmds.jsonl`：294 条 `--cmd`（轴网/_AXISO/_FZH/双线墙/门窗/编号/沟斗/VRF/洁具/标注/房名/坡度三角/地坪宽线），`pline` 显式 `width`（隔墙 0×3，地坪 100×1）。
  - `RUN: PASS（1 次调用，entityCount=278）`（见 `logs/batch-run.log` 尾行），旧法 140+ 次 → 新法 1 次，≤10 通过。
  - `GATE1: PASS`（G1 278 实体零杂层 15 层，G2 零跳过，G3 含 `_TCH_ARCH&&150`，G4 26 层一致；见 `logs/gate1.log`）。
  - `review_drawing.py --sheet roof-plan: RESULT: PASS`（D1/D2/D4 PASS，D3 19 轴全命中，C3 双 SKIP-待规范；见 `logs/review.log`）。
  - `renders/batch-out.png`（125KB，白底外扩渲染，真跑产出）+ `dxf/batch-out.dxf`（489KB，可复跑 `info`/`gate1`）。
  - `--format scr` 另测：75 条 LINE 落 `.scr`（每 LINE 空行退出、末尾无多余空行），`RUN: PASS（1 次调用，entityCount=75）`，无挂起。
- 复跑（仓库根）：
  ```bash
  python3 .agents/plugins/arch-drafter/skills/arch-draw/batch_draw.py \
    .agents/plugins/arch-drafter/benchmarks/workshop-annex/building-spec.yaml \
    --anchor .agents/plugins/arch-drafter/benchmarks/workshop-annex/p1-batch-evidence/logs/anchor.json \
    --out /tmp/p1-re.cmds.jsonl --sheet roof-plan \
    --template .agents/plugins/arch-drafter/assets/template.dxf --save /tmp/p1-re.dxf --run
  python3 .agents/plugins/arch-drafter/skills/arch-draw/gate1.py /tmp/p1-re.dxf
  ```
- 结论：P1 通过（1 次 ≤10，GATE1/review 双 PASS，真跑 DXF+PNG 为证）。
