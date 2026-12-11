---
name: arch-review
description: Review building-spec.yaml before drawing (Tier B base checks + Tier C code checks against library/) and review DXF during/after drawing (layer/geometry checks + render checklist). Blocks on FAIL, degrades gracefully on empty library.
---

# arch-review — 规范与图面审查技能

两道防线：画前审参数（`building-spec.yaml`），画中画后审图面（DXF + 渲染图）。
只做审查层：不画图（arch-draw 的活，Phase 4），不编国标条文（阈值只从 `library/` 投放文件读）。

输入 A（画前）：`building-spec.yaml`（须先通过 arch-grill 结构校验见 P0）。
输入 B（图面）：待审 `.dxf`（`template.dxf` 上经 CADCraft MCP/CLI 绘制的产物）+ 可选 `--spec` 联审。
输出：逐项 verdict + 总 verdict（`PASS` / `BLOCKED`）+ 运行记录（含证据行）。

约束文件（执行前必读）：
- `assets/prompt-schema.yaml` + `assets/prompt-schema.md`（被校对对象的契约，§5 R1–R6+R9/R10 口径）
- `assets/mapping-schema.json`（标准英文图层全集：D1 杂层判定依据）+ `mapping-schema.md`（画法引用）
- `library/index.yaml` + `library/README.md`（Tier C 槽位、检索规则 L1–L4、投放约定）
- `skills/arch-grill/validate_spec.py`（P0 前置结构校验器，复用不复制）
- 实战经验 Memory：`../memory/drafting-experience.md`（GB 50016 交叉核查表 3.1.1/3.3.1、双背景渲染目检）

## 1 流程 A：画前参数校对（review_spec.py）

### P0 前置结构校验（fail-fast）

1. 先跑 `validate_spec.py <spec>`；其 `RESULT: FAIL` → 本审查直接 `BLOCKED(P0)`，不跑 Tier B/C。
2. 其 `RESULT: PASS`（含 R5c warning）→ 进入 Tier B；warning 原样抄入运行记录。
3. P0 证据：校验输出全文粘入运行记录 `§P0` 节。

### Tier B：内置基础制图校核（常跑，不依赖 library/）

逐项执行 B1–B15 + PENDING（定义见 §3 表一）。任一 `FAIL` → 总 verdict `BLOCKED`，
并在运行记录写明拦截项 ID + 实测值 + 通过标准。`WARN` 不拦截，但须逐条入运行记录。

### Tier C-spec：国标校核（library/ 门控，C1/C2/C4/C5/C6 定义见 §3 表二）

每项按以下状态机执行（按序判定，命中即停）：

1. 槽位 `status: missing`（或 `file: null`）→ `SKIP-待规范` + §5 标准提示语。
2. `status: present` 但文件不存在 → `SKIP-索引损坏`，要求先修索引（不静默降级）。
3. 文件含 `X-TEST-FIXTURE` 标记且位于 `library/` 内 → 污染，Tier C 拒检（`BLOCKED-污染`）；
   标记文件只许在 `.tmp/` 经 `--library-root` 指向时用于管线测试。
4. 输入字段缺失（如 C6 缺窗高）→ `SKIP-待扩展`（缺件写明字段名）。
5. `md`/`txt` 文件 → 按 L1–L3 检索 keywords，输出命中行 → `NEEDS-REVIEW`，
   执行 agent 按 §3 表二"人工比对清单"逐项比对并引用条款号，结论记 `PASS(人工)`/`FAIL(人工)`。
6. `pdf` 文件 → 只验存在 → `NEEDS-REVIEW`，agent 人工查阅（页码/条款号入记录）。
7. `.tmp/` fixture（`X-TEST-FIXTURE: true` + `thresholds:` 前置块）→ 脚本自动比对阈值 →
   `PASS`/`FAIL`（仅管线测试用，不代表国标结论）。

## 2 流程 B：画中画后图面校对（review_drawing.py + 人工看图）

每画完一个阶段性图层组（arch-draw 分层顺序）跑一次；终图跑一次全量。

### Tier D：图面几何检查（常跑，不依赖 library/）

- D1 零杂层、D2 零跳过、D4 标注样式存在、D5 文本碰撞预检：无条件执行（定义见 §3 表三；D5 WARN 须 render 前清零，见下）。
- D3 轴号覆盖：带 `--spec --sheet <英文图名>` 时执行；不带 `--spec` → `SKIP-待输入`（写明缺 `--spec`）。
- D5 先行：CP 联动时先跑 `review_drawing.py` 看 D5，WARN 即停修（按句柄 `erase` 重放，见 Memory §3.5），复验 D5 PASS 后再 `render` 目检（R3 终判）。
- 任一 `FAIL` → 总 verdict `BLOCKED`。

### Tier C-plot：制图国标抽检（library/ 门控，C3 定义见 §3 表二）

状态机与 Tier C-spec 同（§1 的 1–7 步，把"输入字段"换成"图面实体"）。
`NEEDS-REVIEW` 时 agent 用 `entities`/`texts`/`dimstyle.list` 取实测值再比对条文。

### Render 视觉自检（人工看图，不进脚本）

`--export` 导出 PNG（与基准同视口/分辨率）→ 审查人看图逐项填表：

| # | 自检项 | 通过标准 | 不通过动作 |
|---|---|---|---|
| R1 | 轮廓完整 | 建筑外轮廓闭合，无缺边 | FAIL，记缺边位置 |
| R2 | 轴网轴号 | 轴线通长不断线，轴号与 spec 数量一致 | FAIL，记缺号 |
| R3 | 文字 | 无方框/问号乱码，无文字压线、重叠 | FAIL，截图记位置 |
| R4 | 填充 | ①待审最大填充区包络与原图同区包络四边偏差全 0mm（机查，见 R4 细则）②1000 框线数差 ≤2 条（机查定位＋人工数线） | FAIL，记偏差边/线数差 |
| R5 | 构件 | 齐全且 0mm：块类 insert 点任一维 ≠spec `at` 即错位；线类两端各与 spec from/to 任一维 ≠ 即错位（形状与清单见 R5 细则）。机查优先，目视只筛有无，争议以机查为准 | FAIL，记漏项/偏差值 |
| R6 | 图框图签 | 图框、图题、比例注记齐全 | FAIL，记缺项 |

自检表（含 PNG 路径 + 审查人 + 日期）粘入运行记录 `§Render` 节；任一不通过 → `BLOCKED`。

R4 细则（取区/中心/容差/源对照，两人同判）：
- 源（仓库相对路径全写，根不同）：原图 `inputs/功能辅房/<中文名>.dxf`（仓库根下，只读机查）；
  基准 `.agents/plugins/arch-drafter/benchmarks/workshop-annex/reference-renders/<英文名>.png`
  （插件目录下，目视对照）。中英名按 TASK.md §2 映射对应（抄表如下，禁止称"同名"）：
  山墙2.dxf→gable-elevation-2.png、山墙1.dxf→gable-elevation-1.png、
  功能车间-屋面.dxf→roof-plan.png、功能车间-后立面图.dxf→rear-elevation.png、
  功能车间-正立面图.dxf→front-elevation.png、功能车间-地面.dxf→ground-floor-plan.png。
- 取区：待审 DXF 内包络面积最大的 Hatch 区（`entities {"layer": "A-INSL"}` 与
  `{"layer": "A-HATCH"}` 取 loops 顶点算包络面积，跨层比，最大者胜；并列取 handle 字典序最小）。
  原图侧对同规则下该图的最大 Hatch 区（按 mapping-schema `legacy_layers` 溯源旧层）。
- 中心：该区包络矩形几何中心（(xmin+xmax)/2, (ymin+ymax)/2），机查计算值为准，人工不得估读。
- 容差：①包络四边（xmin/xmax/ymin/ymax）待审 vs 原图偏差全 0mm，任一边 ≠0 即 FAIL；
  ②以机查中心为框心取 1000×1000mm 框（待审 PNG 与基准 PNG 同框），相交填充线数差 ≤2 条，
  >2 即 FAIL。无填充构件时记 PASS 并注明；真图案机查待 Phase 4。

R5 细则（机查形状与构件清单）：
- 块类（`geometry.insert.{x,y}` vs spec `at`）：A-DOOR/A-WIND/A-CURT/A-ROOF-DRAIN/A-EQPM/A-FIXT/S-COLS。
- 线类（两端都要：Line 取 `geometry.a`↔from、`geometry.b`↔to；Polyline 取首顶点↔from、末顶点↔to）：
  beams（S-BEAM）、partition_walls（A-WALL-PART）、hvac_pipes（A-EQPM）。
- gutters：只比沿墙向两端（from_mm/to_mm），横向定位 Phase 4 定，本版不判横向。
- 任一端任一维偏差 ≠0mm 即 FAIL。

## 3 检查定义总表（什么算过：一次写清）

verdict 符号：`PASS` 通过；`FAIL` 拦截（总 verdict 置 `BLOCKED`）；
`WARN` 留痕不拦截；`SKIP-*` 跳过（原因必填）；`NEEDS-REVIEW` 待人工条文比对；
`PENDING-待实点` 转述待补点声明。数值比对容差：spec 层 0mm 精确比对（除非本表另有说明）。

### 表一 Tier B（review_spec.py 常跑项）

| ID | 输入 | 通过标准 | 拦截条件（FAIL） | 降级/例外 |
|---|---|---|---|---|
| B1 | `numbered_axes[].position_mm` | 严格递增（后值 > 前值） | 任一相邻对后值 ≤ 前值 | 无（不依赖 library，空库照跑） |
| B2 | `lettered_axes[].position_mm` | 严格递增 | 任一相邻对后值 ≤ 前值 | 同 B1 |
| B3 | 数字/字母轴 `id` | 各自域内无重复 | 任一域内出现重复 id | 同 B1 |
| B4 | `levels[].key` | 同时含 `indoor_floor` 与 `outdoor_ground` | 缺任一 | 同 B1 |
| B5 | B4 的两标高值 | `indoor_floor` > `outdoor_ground` | ≤（B4 已 FAIL 时本项不再判） | 同 B1 |
| B6 | `levels[].value_m` | 每项 −10 ≤ v ≤ 50（m；超限极可能 mm/m 单位误填） | 任一项超限 | 同 B1 |
| B7 | 相邻数字轴间距 | 每段 ≤ 30000（mm；源极值 10800 × 裕度≈3） | 任一段超限 | 同 B1 |
| B8 | `rooms[].bounds` 四轴号 + `roof_zones[].bounds` | 数字号命中 `numbered_axes[].id`，字母号命中 `lettered_axes[].id` | 任一未命中 | 同 B1 |
| B9 | `slopes[]` | triangle：`value_percent=5` 配 `vertical`、`0.5` 配 `horizontal`（源规律）；leader 跳过配对 | triangle 命中 5/0.5 但朝向错配；triangle 缺 `triangle_orientation`（R10） | leader 只判 B10（10/2/1 常规箭线值不 WARN）；triangle 表外坡度值 → `WARN`（待用户确认，不拦截） |
| B10 | `slopes[].value_percent` | 0 < v ≤ 10（%；超限极可能百分号误填） | v ≤ 0 或 v > 10 | 同 B1 |
| B11 | `doors/windows[].width_mm` | 0 < w ≤ 3000（mm；源极值 2400 + 裕度） | w ≤ 0 或 w > 3000 | 同 B1 |
| B12 | 洞口 `at` + `wall_ref` 外墙段 | 沿墙向坐标 ∈ `[from_mm, to_mm]`（含端点） | 越界 | `INTERIOR`/`FACADE` 哨兵跳过（合法，不判） |
| B13 | 同上 + `base_line_mm` | 法向坐标 == `base_line_mm` | —（本项无 FAIL） | 不符 → `WARN`（偏心安装本版未建模，不拦截） |
| B14 | `plumbing_fixtures[].scale` | 两元素均 ≠ 0 | 任一元素 == 0 | 同 B1 |
| B15 | `facade_axis_lines` 显式值 | 每值命中某 `levels[].value_m`（精确相等） | —（本项无 FAIL） | 不命中 → `WARN`；缺项不报错（按源绘制不补） |
| PENDING | `--pending-fixtures N` | N = 0 时无此行 | —（永不拦截） | N > 0 → `PENDING-待实点`：转述"N 台洁具无实点，跳过其点位检查"，不得编点位 |

### 表二 Tier C（library/ 门控项）

| ID | 输入 | 槽位 | 空库行为 | 有文件行为（人工比对清单） |
|---|---|---|---|---|
| C1 疏散门 | `doors[]`（mark/width/instances）+ `r6_waiver` | GB 50016 | `SKIP-待规范` | `r6_waiver` 非空 → `SKIP-豁免`（P6：0 门窗跳过，提示关联楼层复核）；否则 NEEDS-REVIEW：逐门抄 mark/width_mm/点位数量，在命中行定位净宽/数量/间距条款，逐门判定并按统一格式记录 |
| C2 防火组合 | `building_class` + `fire_rating` | GB 50016 | `SKIP-待规范` | NEEDS-REVIEW 五步：①抄两字段实测值 ②在命中行定位类别×耐火组合条款 ③列实测组合落矩阵哪行 ④允许→PASS(人工)/禁止→FAIL(人工)/无对应条款→记"无条款，转人工裁决"不擅判 ⑤按统一格式记录 |
| C3 制图 | 图面实体 + `drawing_scale`/`label_rule`/`title_rule` | GB/T 50001 + GB/T 50104 | `SKIP-待规范` | NEEDS-REVIEW：用 entities/texts/dimstyle.list 取字高/线型/标注样式实测值，在命中行定位条款，逐项判定并按统一格式记录 |
| C4 保温 | `insulation` + `finish_notes` | GB 51245 | `SKIP-待规范` | NEEDS-REVIEW：①逐墙段抄 id/along/material/hatch_spacing_mm ②抄 applies_to 归属该墙的 finish_notes 原文 ③核对材料允许性与构造要求 ④逐墙段按统一格式记录；厚度/层数 spec 无字段，记细项 SKIP-待扩展（缺字段名写明） |
| C5 屋面排水 | `slopes/drains/overflows`（值+数量） | GB 50345（扩展槽） | `SKIP-待规范` | NEEDS-REVIEW：抄坡度值/斗数/溢流口数实测值，在命中行定位设置要求条款，逐项判定并按统一格式记录 |
| C6 采光 | （需窗高，schema 无此字段） | GB 50033（扩展槽） | `SKIP-待规范` | `SKIP-待扩展`：缺 `windows[]` 高度字段，待 prompt-schema 扩展 |

C1/C2/C4/C5/C6 由 `review_spec.py` 执行状态机；C3 由 `review_drawing.py` 执行。
`SKIP-待规范` 须附 §5 标准提示语；`NEEDS-REVIEW` 结论为 `PASS(人工)`/`FAIL(人工)`，
`FAIL(人工)` 同样置总 verdict `BLOCKED`。
人工比对统一记录格式：`<检查ID> <实测值> vs <CODE> 第 X.X.X 条（<file>:L<n>）→ PASS/FAIL(人工)`；
PDF 投放时条款定位写 `（<file> p.<页码>）`。

### 表三 Tier D（review_drawing.py 常跑项）

| ID | 输入（命令） | 通过标准 | 拦截条件（FAIL） | 降级/例外 |
|---|---|---|---|---|
| D1 | `entities` 全量图层 | 实体图层 ⊆ mapping-schema.json 图层全集 | ≥1 个杂层实体（列杂层名+计数） | 无（空库照跑） |
| D2 | `info` | `skipped.count == 0` 且 `readNotes == []` | 任一不合 | 无 |
| D3 | `_AXISO` 属性（`entities Insert` attribs TAG=A；TEXT 式轴号并入兼容）+ `--spec` 轴表 | 图面轴号值 ⊇ 期望子集（`--sheet` 决定：山墙 {A,C}、正/后立面数字轴全集、屋面/地面 19 全集；缺省全集） | 缺任一期望编号 | 不带 `--spec` → `SKIP-待输入`；`_AXISO` 非 A-AXIS-NUM 层 → `D3-LAYER` WARN（列前 6 个） |
| D4 | `dimstyle.list` | 含族内对应项（P3 动态：`drawing_scale` 1:50/100/150/200 → `_TCH_ARCH&&50/100/150/200`；`--scale` 优先，次取 `--spec`，缺省 1:150） | 缺对应项 | 无 |
| D5 | `texts` + `entities`（P5 预检） | 文本 bbox 零碰撞（text-text/text-axis/text-entity 全无交） | —（本项无 FAIL） | 碰撞 → `WARN`（列前 8 处+冲突句柄，render 前须清零；轴号泡内属性跳过，左基线近似） |

## 4 未覆盖项（诚实缺口，不硬填）

1. 室内净高：prompt-schema v0.5.0 仍无净高/层高字段，无法校核 → 待 schema 扩展（Phase 5 未排入，后票）。
2. 采光窗地比：缺窗高度字段（见 C6），即使投放 GB 50033 也只能 `SKIP-待扩展`。
3. 门洞高度：同上缺字段；本版只核宽度（B11）。
4. 尺寸链闭合：需 DIMENSION 实体几何求值，待 arch-draw 联调后再定义通过标准
   （Phase 4 未排入，本版仍不列检查、不判分）。
5. 洁具点位（已闭环，留历史注记）：Phase 4 已回填 24 台（9 台 `# calc F2` +
   7 台 `# surveyed` + 8 台已有实点），`--pending-fixtures 0`，本版 PENDING 清零。
   历史：Phase 2 F1 教训——反凑点位公式删除后 16 台入未收敛项，
   用户补实测/F2 授权后才收敛；禁止反凑坐标的禁令继续有效（见 rules/AGENTS.md §4）。

## 5 输出契约

1. 总 verdict：任一 `FAIL`/`FAIL(人工)`/`BLOCKED-污染` → `BLOCKED`（退出码 1）；
   否则 `PASS`（退出码 0；`WARN`/`SKIP-*`/`PENDING` 不阻塞，但须入记录）。
2. 空库标准提示语（Tier C 每项 `SKIP-待规范` 后附，原样输出）：
   `library/ 未投放 <CODE>（见 library/README.md §1 投放），本项跳过，基础校核继续。`
3. 豁免通道：Tier B/D 的 `FAIL` 仅可由用户亲口确认豁免，运行记录写明豁免项 ID +
   用户原话 + 日期，转 `WAIVE`（仍退出码 1，需调用方显式放行；脚本永不自转）。
4. 运行记录模板：`§P0` 校验输出全文 → `§TierB/D` 逐项 verdict + 实测值 →
   `§TierC` 状态 + 命中行/条款引用 → `§Render` 自检表 → `§结论` 总 verdict。
5. 自带脚本随 skill 进版本（E1 常例）：`review_spec.py`（画前）+ `review_drawing.py`
   （图面），`--help` 可用；`.tmp/` 只留运行痕迹（log/png），不放脚本。

## 6 回退与边界

- 同一错误连续 3 次即停，见 rules/AGENTS.md §5 红线。
- 超出覆盖面（如多层/曲面）：只审覆盖面内项，超面逐条记运行记录"未覆盖项"，不硬审。
- 规范依据冲突：投放文件条文优先于 Tier B 源规律值；冲突项转 `NEEDS-REVIEW` 由人工裁决，
  不得擅自改 Tier B 阈值（阈值变更走 skill 版本升级）。

## OpenAI/Codex 版接线说明（封装层，非业务内容）

- 资源根 `<root>` = `.opencode/openai-skills/arch-drafter/`（权威副本，canonical：
  本交付的唯一权威落点，与源插件 `.agents/plugins/arch-drafter/` 1:1 镜像，
  见 `<root>/FILEMAP.md`）。本文相对路径两类基准分开解析：
  ① `<root>` 相对：`assets/...`、`library/...`（自 `<root>` 起算）；
  ② SKILL.md 同目录相对：`../memory/drafting-experience.md` 即
  `<root>/skills/memory/drafting-experience.md`（自本文件所在目录起算；
  与本文末条清单一致，勿按 `<root>` 解析 `../`）。
  本技能自带脚本两件（均与本 SKILL.md 同目录）：`review_spec.py` /
  `review_drawing.py`，以同目录路径执行（如
  `python3 <本目录>/review_spec.py <spec>`）；P0 前置校验器
  `validate_spec.py` **不在本目录**，在 `<root>/skills/arch-grill/`，
  复用不复制（与本文 §1 P0 及末条一致），示例不得写 `<本目录>/validate_spec.py`。
- MCP 接线边界：唯一源定义为仓库根 `opencode.json`（`cadcraft-cli mcp`，
  stdio；server 名 `cadcraft`）。Codex 不读 `opencode.json`：Codex 侧注册
  步骤见 `<root>/README.md`「Codex 侧 MCP 注册（未实测）」一节，与同一
  `cadcraft-cli mcp` 命令同源，不另立第二套接线文件；该注册在真实 Codex
  会话中未实测（见 `<root>/RUNLOG.md` §8）。`<root>/mcp_config.json`、
  `plugin.json` 仅作存档出处，在任何环境都不生效。
- 存量复用：经 MCP 调用 `cadcraft_*` 工具时，复用存量 skill
  `.opencode/skills/cadcraft/SKILL.md` 的工具约定（只读引用，不复制第二份；
  该存量 skill 在 Codex 环境的发现/加载未实测，见 `<root>/RUNLOG.md` §8）。复用约定本体不动。
- 发现已实测、加载未测：Codex 发现根为仓库 `.codex/skills/<name>/`、
  `.agents/skills/<name>/`、`$CODEX_HOME/skills/<name>/`；symlink 进发现根
  后 `codex debug prompt-input` 已实测列出本技能（证据见 `<root>/RUNLOG.md`）。
  在真实 Codex 会话中触发 `$<name>` 自动加载本技能未实测，不作断言。
  安装命令见 `<root>/README.md`。

- 本技能在 `<root>` 内的约束文件：`<root>/assets/prompt-schema.yaml`、
  `<root>/assets/prompt-schema.md`、`<root>/assets/mapping-schema.json`、
  `<root>/assets/mapping-schema.md`、`<root>/library/index.yaml`、
  `<root>/library/README.md`、`<root>/skills/memory/drafting-experience.md`；
  自带脚本 `review_spec.py` / `review_drawing.py` 与本文同目录；
  P0 前置校验器复用 `<root>/skills/arch-grill/validate_spec.py`（不复制）。
