# 验证记录 1：故意违规拦截测试（arch-review Phase 3）

- 日期：2026-12-10；执行：Phase 3 子代理；工具：cadcraft-cli 0.21.0。
- 判定口径：SKILL.md §3（B1–B15/D1–D4/C1–C6）；总 verdict `BLOCKED` = 拦截成功。
- 关键证据链：13 个违规 spec 的 P0（validate_spec.py）全部 `PASS`，
  证明拦截者是 arch-review Tier B/C，而非 arch-grill 结构校验。
- 测试夹具（`.tmp/`，gitignored）：`mk_violation_specs.py`、`mk_test_dxf.py`、
  `v-*.yaml`、`stray.dxf`、`review-pass/fail.dxf/png`、`mocklib*/`。

## 1 画前参数违规（13/13 拦截）

| # | 用例 | 注入（单故障） | 实测拦截行 | EXIT |
|---|---|---|---|---|
| V-B1 | 轴倒序 | 3/4 轴坐标对调 | `[B1] FAIL — 数字轴非严格递增：[('3', '4')]` | 1 |
| V-B3 | 轴重号 | 轴 4 改名 "3" | `[B3] FAIL — 重复轴号{'数字': ['3']}`（连带 B8 四处悬空，见注 1） | 1 |
| V-B4 | 缺室外地坪 | 删 `outdoor_ground` | `[B4] FAIL — 缺标高键：['outdoor_ground']` | 1 |
| V-B5 | 室内低于室外 | indoor 改 −0.2 | `[B5] FAIL — 室内-0.2≤室外-0.15` | 1 |
| V-B6 | mm 误作 m | 檐口改 5300 | `[B6] FAIL — 超限（疑似mm/m误填）：{'eaves_front': 5300}` | 1 |
| V-B7 | 轴跨超限 | 18 轴改 200000 | `[B7] FAIL — 轴跨超30000mm：[('16', '18', 102500)]` | 1 |
| V-B8 | 房间引不存在轴 | 包络改 "99" | `[B8] FAIL — 未命中轴表：["rooms[0].to_numbered_axis='99'"]` | 1 |
| V-B9 | 坡度三角错配 | 5% 改横三角 | `[B9] FAIL — slopes[0] 5%配horizontal（应为vertical）` | 1 |
| V-B10 | 坡度 50 | 0.5% 改 50 | `[B10] FAIL — 超(0,10]%：[50]`（另有 B9 表外 WARN，见注 2） | 1 |
| V-B11a | 门宽负数 | M1024 改 −1000 | `[B11] FAIL — 超(0,3000]mm：['doors.M1024=-1000']` | 1 |
| V-B11b | 门宽超限 | M1024 改 5000 | `[B11] FAIL — 超(0,3000]mm：['doors.M1024=5000']` | 1 |
| V-B12 | 洞口越界 | MLC 洞口 x 改 200000 | `[B12] FAIL — doors.MLC2442[0]沿墙向200000越界[0,105600]` | 1 |
| V-B14 | 洁具零缩放 | scale 改 [0,−600] | `[B14] FAIL — 零缩放：['fixtures[0][0, -600]']` | 1 |

注 1：V-B3 连带 B8 FAIL（房间引用的 "4" 悬空）是真实级联，如实记录，主拦截仍为 B3。
注 2：V-B10 同时出 `[B9] WARN — slopes[0] 50%表外值待确认`，符合"表外值 WARN"定义。
注 3：13 例每例另有 `[B13] WARN — …法向9150≠墙中线9000（10 处）`，
源于真品 spec 自身法向偏心（源窗中线 9150 vs 墙中线 9000），属已知源规律，不拦截。
注 4：V-B12 初版误用 `INTERIOR` 哨兵门（合法跳过，按 SKILL 不判），已换外墙门 MLC2442 重测通过。

## 2 图面违规（3/3 拦截）

| # | 对象 | 实测拦截行 | EXIT |
|---|---|---|---|
| D1 | `.tmp/stray.dxf`（JUNK 层 1 线） | `[D1] FAIL — 杂层实体1个：{'JUNK': 1}`（D2/D4 照常 PASS，单故障纯净） | 1 |
| D3a | `.tmp/review-fail.dxf`（缺全部轴号）+ `--spec` | `[D3] FAIL — 缺轴号['1','10',…,'C']（图面[]）` | 1 |
| D3b | `validation-card.dxf`（样式卡非车间图）+ `--spec` | `[D3] FAIL — 缺轴号['1',…]（图面['5']）`，符合预期（卡上仅 5 号轴） | 1 |

## 3 Tier C 管线（fixture/文本/污染）

- C1 fixture PASS：真品 spec + `.tmp/mocklib`（`C1_min_door_width_mm: 900`）
  → `[C1] PASS — 门宽≥900mm：全过（fixture 管线测试，非国标结论）`，总 `PASS`，EXIT 0。
- C1 fixture FAIL：`v-c1.yaml`（门宽 800；B11 照常 PASS）+ mocklib
  → `[C1] FAIL — 门宽≥900mm：违例[800]（…）`，总 `BLOCKED (1 FAIL)`，EXIT 1。
  纯净 Tier C 拦截演示（B11 通过、C1 拦截）。
- 文本 NEEDS-REVIEW：`.tmp/mocklib2`（关键词测试文本，非规范内容）
  → `[C1] NEEDS-REVIEW — GB 50016 命中2行…证据：疏散门@L2… | 安全出口@L3…`，EXIT 0。
- 污染拦截：fixture 暂放 `library/` + index 标 present → `[C1] BLOCKED-污染`，EXIT 1；
  测后即删，`git status` 已验还原（见 §5）。

## 4 Render 自检（人工看图两向）

| PNG（`.tmp/`） | R1 轮廓 | R2 轴网轴号 | R3 文字 | R4 填充 | R5 构件 | R6 图框 | 结论 |
|---|---|---|---|---|---|---|---|
| `review-pass.png` | PASS 闭合 | PASS 19 号齐全 | PASS 中文无乱码 | PASS（无填充构件） | PASS 门在南墙 | PASS 齐全 | PASS |
| `review-fail.png` | PASS | FAIL（缺 19 号） | PASS | PASS（无填充构件） | PASS | PASS | BLOCKED |

审查人：Phase 3 子代理；日期 2026-12-10；PNG 由 `cadcraft-cli run … --export` 生成。

## 5 结论

- 故意违规 13（spec）+ 3（图面）+ 1（Tier C fixture）= 17 项拦截全部命中，无漏网、无误伤正例。
- 真品 spec + 真品 library（空库）总 verdict `PASS`（见记录 2），拦截与放行两向皆有证据。
- 污染测试后 `library/` 已还原：`git status --porcelain` 仅余本票交付物（README.md 修改 + index.yaml 新增）。
