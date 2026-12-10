# 验证记录 1：故意违规拦截测试（arch-review Phase 3）

- 日期：2026-12-10；执行：分支 openchamber/phase3-library-review @ ad0fe3c。
- 工具：cadcraft-cli 0.21.0 (8c0f7658a3cadea9c9b303bd1cc80b5108328bc6)、agy 1.5.28。
- 判定口径：SKILL.md §3（B1–B15/D1–D4/C1–C6）；总 verdict `BLOCKED` = 拦截成功。
- 关键证据链：13 个违规 spec 的 P0（validate_spec.py）全部 `PASS`，
  证明拦截者是 arch-review Tier B/C，而非 arch-grill 结构校验。
- 证据（进版本）：`benchmarks/workshop-annex/review-evidence/`（specs/dxf/mocklib/logs/scripts/png，
  见其 README.md 复验最小集）；`.tmp/` 仅留可再生的中间物。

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
注 3：13 例每例另有 `[B13] WARN`（10 处法向偏心，首项 `doors.MLC2442[0]法向9150≠墙中线9000`，
全文见 `review-evidence/logs/violation-final.log`），源于真品 spec 自身法向偏心（源窗中线 9150 vs 墙中线 9000），属已知源规律，不拦截。
注 4：V-B12 初版误用 `INTERIOR` 哨兵门（合法跳过，按 SKILL 不判），已换外墙门 MLC2442 重测通过。

## 2 图面违规（3/3 拦截）

| # | 对象 | 实测拦截行 | EXIT |
|---|---|---|---|
| D1 | `review-evidence/dxf/stray.dxf`（JUNK 层 1 线） | `[D1] FAIL — 杂层实体1个：{'JUNK': 1}`（D2/D4 照常 PASS，单故障纯净；全文见 `review-evidence/logs/log-stray-full.log`） | 1 |
| D3a | `review-evidence/dxf/review-fail.dxf`（缺全部轴号）+ `--spec` | `[D3] FAIL — 缺轴号['1', '10', '11', '12', '13', '14', '15', '16', '18', '3', '4', '5', '6', '7', '8', '9', 'A', 'B', 'C']（图面[]）` | 1 |
| D3b | `validation-card.dxf`（样式卡非车间图）+ `--spec` | `[D3] FAIL — 缺轴号['1', '10', '11', '12', '13', '14', '15', '16', '18', '3', '4', '6', '7', '8', '9', 'A', 'B', 'C']（图面['5']）`，符合预期（卡上仅 5 号轴） | 1 |

## 3 Tier C 管线（fixture/文本/污染，夹具见 `review-evidence/mocklib*/`）

- C1 fixture PASS：真品 spec + `review-evidence/mocklib`（`C1_min_door_width_mm: 900`）
  → `[C1] PASS — 门宽≥900mm：全过（fixture 管线测试，非国标结论）`，总 `PASS`，EXIT 0。
- C1 fixture FAIL：`review-evidence/specs/v-c1.yaml`（门宽 800；B11 照常 PASS）+ mocklib
  → `[C1] FAIL — 门宽≥900mm：违例[800]（fixture 管线测试，非国标结论）`，总 `BLOCKED (1 FAIL)`，EXIT 1。
  纯净 Tier C 拦截演示（B11 通过、C1 拦截）。
- 文本 NEEDS-REVIEW：`review-evidence/mocklib2`（关键词测试文本，非规范内容）
  → `[C1] NEEDS-REVIEW — GB 50016 命中2行，人工比对后引用条款号。证据：疏散门@L2:疏散门 测试命中行一 | 安全出口@L3:安全出口 测试命中行二`，EXIT 0。
- 污染拦截：fixture 暂放 `library/` + index 标 present → `[C1] BLOCKED-污染`，EXIT 1；
  测后即删，`git status` 已验还原（见 §5）。

## 4 Render 自检（人工看图两向）

| PNG（`review-evidence/png/`） | R1 轮廓 | R2 轴网轴号 | R3 文字 | R4 填充 | R5 构件 | R6 图框 | 结论 |
|---|---|---|---|---|---|---|---|
| `review-pass.png` | PASS 闭合 | PASS 19 号齐全 | PASS 中文无乱码 | PASS（无填充构件） | PASS（门存在，机查 insert [5000, 0] 落南墙段内；测试图非 spec 生成，不判 spec 相等） | PASS 齐全 | PASS |
| `review-fail.png` | PASS | FAIL（缺 19 号） | PASS | PASS（无填充构件） | PASS | PASS | BLOCKED |

审查人：分支 openchamber/phase3-library-review @ ad0fe3c；日期 2026-12-10；
PNG 由 §6 导出命令生成（`review-evidence/png/` 进版本，可直接对照）。

### 4b R5 端到端 0mm 比对真测（Q2②）

spec 真值（真品 `building-spec.yaml`）：`doors.MLC2442.instances[0].at = [2500, 9150]`。

| DXF（`review-evidence/dxf/`） | 机查 insert（`entities {"layer": "A-DOOR"}`） | 与 spec 偏差 | R5 结论 |
|---|---|---|---|
| `r5-pass.dxf` | [2500.0, 9150.0]（A-DOR-01） | dx=0, dy=0 | PASS |
| `r5-fail.dxf` | [2501.0, 9150.0]（A-DOR-01） | dx=1mm | FAIL（错位，记偏差值） |

两向皆实测：0mm 放行、1mm 拦截，R5 细则"任一维 ≠0 即 FAIL"成立。命令见 §6。

## 5 结论

- 故意违规 13（spec）+ 3（图面）+ 1（Tier C fixture）= 17 项拦截全部命中，无漏网、无误伤正例。
- 真品 spec + 真品 library（空库）总 verdict `PASS`（见记录 2），拦截与放行两向皆有证据。
- 污染测试后 `library/` 已还原：`git status --porcelain` 仅余本票交付物。

## 6 复跑命令（仓库根运行，可直接粘贴；预期见 §1–§4）

```bash
EV=.agents/plugins/arch-drafter/benchmarks/workshop-annex/review-evidence
SPEC=.agents/plugins/arch-drafter/benchmarks/workshop-annex/building-spec.yaml
RSPEC=.agents/plugins/arch-drafter/skills/arch-review/review_spec.py
RDRAW=.agents/plugins/arch-drafter/skills/arch-review/review_drawing.py
# §1 spec 13 例（预期 EXIT 全 1）
for f in b1 b3 b4 b5 b6 b7 b8 b9 b10 b11a b11b b12 b14; do python3 $RSPEC $EV/specs/v-$f.yaml > .tmp/re-v-$f.log 2>&1; echo "v-$f EXIT=$? $(grep -E '^RESULT: (PASS|BLOCKED)' .tmp/re-v-$f.log | tail -1)"; done
# §2 图面 3 例（预期 EXIT 1/1/1）
python3 $RDRAW $EV/dxf/stray.dxf
python3 $RDRAW $EV/dxf/review-fail.dxf --spec $SPEC
python3 $RDRAW .agents/plugins/arch-drafter/benchmarks/workshop-annex/validation-card.dxf --spec $SPEC
# §3 Tier C（预期 EXIT 0/1/0）
python3 $RSPEC $SPEC --library-root $EV/mocklib
python3 $RSPEC $EV/specs/v-c1.yaml --library-root $EV/mocklib
python3 $RSPEC $SPEC --library-root $EV/mocklib2
# §3 污染（预期 BLOCKED-污染 EXIT 1，跑完自还原；单命令勿拆）
LIB=.agents/plugins/arch-drafter/library; mkdir -p $LIB/GB50016 && cp $EV/mocklib/GB50016/fixture.md $LIB/GB50016/fixture.md && cp $LIB/index.yaml /tmp/opencode/idx.bak && python3 -c "import yaml; p='$LIB/index.yaml'; d=yaml.safe_load(open(p)); [c.update(status='present', file='GB50016/fixture.md') for c in d['codes'] if c['code']=='GB 50016']; yaml.safe_dump(d, open(p,'w'), allow_unicode=True, sort_keys=False)" && python3 $RSPEC $SPEC 2>&1 | grep -E '污染|RESULT'; echo "EXIT=${PIPESTATUS[0]}"; cp /tmp/opencode/idx.bak $LIB/index.yaml && rm -rf $LIB/GB50016 /tmp/opencode/idx.bak && git status --porcelain -- $LIB
# §4 导出（预期 wrote 两行；审查人看图填 R1–R6）
cadcraft-cli run $EV/dxf/review-pass.dxf --export .tmp/review-pass.png
cadcraft-cli run $EV/dxf/review-fail.dxf --export .tmp/review-fail.png
# R5 机查示例（取门插入点；预期 insert x=5000.0 y=0.0）
cadcraft-cli run $EV/dxf/review-pass.dxf --cmd 'entities {"layer": "A-DOOR"}'
# §4b R5 端到端（spec 真值 + 两向 insert；预期 dx=0 PASS / dx=1 FAIL）
python3 -c "import yaml; d=yaml.safe_load(open('$SPEC')); print([it['instances'][0]['at'] for it in d['openings']['doors'] if it['mark']=='MLC2442'])"
cadcraft-cli run $EV/dxf/r5-pass.dxf --cmd 'entities {"layer": "A-DOOR"}'
cadcraft-cli run $EV/dxf/r5-fail.dxf --cmd 'entities {"layer": "A-DOOR"}'
# 夹具再生（输出写 .tmp/，内容应与 evidence/ 一致）
python3 $EV/scripts/mk_violation_specs.py
python3 $EV/scripts/mk_test_dxf.py
```
