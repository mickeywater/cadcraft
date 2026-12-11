# P2 schema v0.5.0 验证记录（2026-12-11）

- 目标：覆盖分区屋面/箭线坡度/多层骨架，旧 spec 向下兼容。
- 交付：`assets/prompt-schema.yaml/md` v0.5.0 + `validate_spec.py`（R1-compat+R9/R10）+ `review_spec.py`（B8/B9 联动）+ `arch-grill/draw/review` SKILL 同步 + 本证据目录。
- 三项覆盖（`specs/v050-demo.yaml`，`spec_version: 0.5.0`）：
  1. `project.floors[]`：F1 一层 0.000 / F2 二层 6.000（高低跨骨架，R9 唯一+一致性 WARN 口径）。
  2. `roof_drainage.roof_zones[]`：Z1 高区不上人 15.000（1–9×A–C）/ Z2 低区检修 12.000（10–18×A–C，`maintenance` 新枚举，R9 bounds 命中 B8）。
  3. `slopes[] style/arrow_size`：10%/2%/1%×3 leader（arrow 500，无 orientation）+ 5%/0.5% 三角各 1（R10）。
  4. `openings.r6_waiver` 标准化：格式`理由，用户YYYY-MM-DD确认`，文档+校验 WARN 已同步（C1 联动见 P6）。
- 兼容：`building-spec.yaml` v0.4.0 内容零改，`validate_old-v040.log: RESULT: PASS`（1 条 R1-compat WARN，建议升级，不判 FAIL）。
- 新版：`validate-new-v050.log: RESULT: PASS`（0 WARN，1677 fields）。
- 负例：
  - `v050-neg-tri`（triangle 缺 orientation）：validate WARN（R10）+ `review-neg-tri.log: [B9] FAIL → RESULT: BLOCKED`，准确拦截。
  - `v050-neg-lead`（leader 带 orientation）：validate WARN 忽略 + review B9 PASS，符合 R10。
- 联动：
  - `review-new.log`：B8 PASS（房间/分区包络全命中），B9 PASS（三角配对全合，leader 跳过，10/2/1 不 WARN），B10 PASS，`RESULT: PASS`。
  - `anchor-new.log: ANCHOR: PASS`（P0 直通 v0.5.0）。
  - `batch-new.log: RUN: PASS（1 次调用，entityCount=287，leaders=3）` + `gate1-new.log: GATE1: PASS`，`dxf/batch-v050.dxf`（490KB）+ `renders/batch-v050.png`（124KB）为证。
- 复跑（仓库根）：`validate_spec.py` 跑 `specs/v050-demo.yaml`（PASS）与 `benchmarks/.../building-spec.yaml`（PASS+1 WARN）；`review_spec.py` 跑新版（B8/B9 PASS）与 neg-tri（B9 FAIL）。
- 结论：P2 通过（三项覆盖全 + 旧 spec 兼容 + 负例双向准确）。
