# P4 轴号避让验证记录（2026-12-11）

- 目标：相邻轴距<1440 自动错位 `bubble_at` + 折线引出，注释按字高×字符数估避让区间；580/510/600 变形缝双轴零碰撞。
- 交付：`build_anchor.py` A6（贪心分层+簇走廊折线+注释 bbox）+ `arch-draw SKILL`（S1/A6）+ 本证据目录；`batch_draw.py` P1 已预留 `axes.bubbles` 消费口。
- 用例（`specs/p4-dense.yaml`）：workshop v0.5.0 加 10a/10b/10c/10d（60000/60580/61090/61690， gaps 580/510/600）+ 11（62700， gap 1010），5 轴密集簇。
- 算法：`color_levels`（dx<1440 异层，层距 1400，异层即距≥1400）+ `clusters` 走廊（数字东侧 max+800，4 点折线 `[轴端, 走廊上口, 走廊下口, 泡边]`；字母南侧 min-800 对称）。
- 结果（`logs/anchor.log` + `logs/distances.log`）：
  - `A6-bubble: PASS 23气泡零碰撞（密集错位3个，数字簇1）`；分层 10a0/10b1/10c2/10d0/11(1)（贪心最优，3 层）。
  - 10 对中心距全≥1400（最小 10b-10c 1490.0，`ZERO-COLLISION: PASS`）；level0 直线 2 点，level>0 折线 4 点。
  - `A6-annot: WARN 5对重叠`（房间/编号/坡度 bbox，`annotation_avoidance.conflicts` 逐对给北移/东移量，如 `M1024北移646mm`），区间见 `logs/p4-anchor.json`。
- 真跑（`logs/batch.log` + `dxf/p4-out.dxf` 517KB + `renders/p4-out.png` 118KB）：
  - `RUN: PASS（1 次调用，entityCount=310）`，`gate1.log: GATE1: PASS`，`review.log: D3 PASS 23轴全命中 + RESULT: PASS`。
  - DXF 内 `_AXISO` 23 个，密集 5 泡坐标与 anchor 一致，距离复算全≥1400（见上）。
- 复跑：`build_anchor.py specs/p4-dense.yaml --out`（A6 PASS）+ `distances.log` 机查 + `batch_draw --run`（1 次 310 实体）。
- 结论：P4 通过（双轴零碰撞 + 注释避让区间）。
