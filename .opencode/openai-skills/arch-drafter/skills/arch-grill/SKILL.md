---
name: arch-grill
description: Interview vague building requests into a validated building-spec.yaml via 3-round Grill (frame/levels, envelope/openings, roof/equipment) against prompt-schema.
---

# arch-grill — 需求访谈技能

把一句口头简略需求收敛为合法 `building-spec.yaml`。只做规格层：不画图（arch-draw 的活，
Phase 4），不引规范条文（library/ Phase 3 才建）。

输入：用户一句话（白话，例"建一栋 105 米长的单层车间，1:150 出全套图"）。
输出：`building-spec.yaml`（顶层 `schema: prompt-schema` + `spec_version` + 7 域齐全，
通过 prompt-schema.md §5 R1–R6 + R5b/R5c + R7/R8 + R9/R10 结构校验）+ 本轮运行记录。

约束文件（执行前必读）：
- `assets/prompt-schema.yaml`（机器约束，v0.5.0）
- `assets/prompt-schema.md`（§2 字段定义、§3 默认建议、§4 分轮话术、§5 校验规则、§7 展开公式）
- `assets/mapping-schema.md`（块名/图层/画法引用：Grill 只报块名四选一/七选一，不展开画法）
- 实战经验 Memory：`../memory/drafting-experience.md`（读图尺寸闭环、0 门窗 `r6_waiver`、空保温键口径等）

## 流程（三轮固定顺序，不可跳轮）

每轮开场复述已确认项（≤5 行），再问本轮问题；用户答"按常规/你定"即用 §3 默认并标记来源；
用户数字与原图规律冲突时复核一遍，不擅自覆盖；用户推翻已确认项时回跳对应轮次重问。

### 第 1 轮：骨架与标高（域 1+2+3）

按 prompt-schema.md §4 第 1 轮 11 问执行，覆盖：
项目名/单体名/层数（无默认，必问；多层追问 `floors[]` 层名与楼面标高，R9）→ 类别/耐火/比例（D1–D3）→ 出图清单 →
数字轴（提醒缺号直说）/字母轴/无号轴（D4）→ 柱（D5）/梁/支撑 →
标高表（3 位小数，±0.000 存 0.000）→ 立面轴线（默认自动生成）。

本轮收敛标志：`project`、`axes_structure`、`elevations` 三域必填齐全，
`numbered_axes` 至少 2 轴，`levels` 至少含室内外地坪。

### 第 2 轮：围护与门窗（域 4+5）

按 §4 第 2 轮 10 问执行：房间（D6，卫生间字高 525）→ 外墙段 → 保温（D7，
告知图案待投放不影响字段）→ 隔墙 → 幕墙（块名四选一，报点位/镜像）→
做法原文（归纳 5~8 条，逐条抄录）→ 门表 → 窗表（含百叶：`kind: louver` + `block: NONE` +
`paint_spec`，见 prompt-schema.md §2.5，不许扔注记）→
告知编号规则固定值（D11，间距默认 390，非问）→ 门窗全无则确认豁免（R6，写入 `openings.r6_waiver` 标准化格式`理由，用户YYYY-MM-DD确认`走 0 门窗设计并记录理由）。

本轮收敛标志：`rooms` ≥1、`exterior_walls` ≥1、`label_rule` 固定值写入，
R6 通过（门窗至少一项非空或有豁免记录）。

### 第 3 轮：屋面细部与设备（域 6+7）

按 §4 第 3 轮 12 问执行：屋面类型（无默认，必问；分区追问 `roof_zones[]` 类型与标高，R9）→ 坡度（triangle 5% 竖三角/0.5% 横三角，
`%%%` 写法；leader 追问箭头尺寸默认 500，R10）→ 雨水斗 → 立管 → 溢流口（D8）→ 排水沟（D10，沟宽默认 500）→ VRF/冷媒管 → 洁具（块名七选一）→ 消防/留洞 →
散水/地坪线（D9）/台阶 → 图题轴号注记/通用说明原文 → 告知图题字高固定值（非问）。

本轮收敛标志：`roof_type` 已定，`title_rule` 固定值写入，其余选填已显式 `[]`/`{}`/`null`。

## 默认建议规则（与 prompt-schema.md §3 同源，执行口径）

1. 十一项默认 D1–D11 及固定值/待定 null 口径，以 prompt-schema.md §3 表为准，
   本 skill 不另设默认值（防两处漂移）。
2. 每次使用默认必须原样告知用户："XX 取 YY（常规工业建筑建议值，建议待规范确认）"；
   用户追问依据时答"workshop-annex 原图规律/源值，非国标条文，library/ Phase 3 建成后可复核"。
3. 严禁编造国标编号与条文号；严禁把默认说成"规范要求"。
4. 待定 null 两项（`reserved_holes[].size_mm`、`site.apron_width_mm`）必须告知"后票定，当前留空"，不得自创数值填充。
5. provenance 二选一（E3）：用户亲口指定的值标 `# user`，不占用默认名额、不挂 D 编号；
   默认使用计数如实报（如 D3/D4 未触发则记 7/9），不许"9/9 全用"与"未触发"同节打架（E2）。
6. calc 可重算（E6）：规律展开值必须引用 prompt-schema.md §7 公式编号（如 `# calc F2(...)`），
   请用户确认公式输入与首末值；用户逐项拍板的值标 `# user`；无公式可套的摆位标待定入未收敛项。

## 输出契约

1. 组装 `building-spec.yaml`：顶层键顺序 `schema`、`spec_version`、域 1→7；
   数字口径按 yaml 文件头（标高 3 位小数等）；comment 标注来源（`# user` / `# Dn` / `# calc 公式编号` 三选一）。
2. 跑结构校验（R1–R6 + R5b/R5c + R7/R8 + R9/R10）：未通过则定位到字段级，返回对应轮次补问，最多补问 2 轮；
   同一字段连续 2 次校验不过即停，向用户展示该字段的 yaml 原文求改。
3. 交付：`building-spec.yaml` + 运行记录（含每轮问答摘要、默认使用清单、校验输出全文）。
4. 校验器 `skills/arch-grill/validate_spec.py` 随 skill 进版本（E1），Phase 3–4 可重跑；
   `.tmp/` 只留运行痕迹（如校验输出 log），不放脚本；
   `assets/scripts/` 常驻验收脚本 Phase 5 才建，本 skill 不写常驻脚本。

## 回退与边界

- 用户中途推翻已确认项：回跳对应轮次，该轮下游已填字段标 `[待复核]` 重问一遍。
- 用户需求超出单栋工业建筑（如多层/曲面幕墙）：明确告知"超 prompt-schema v0.5.0 覆盖面"，
  只收敛覆盖面内字段，超面需求逐条记入运行记录"未覆盖项"，不硬填。
- 同一错误连续 3 次即停，见 rules/AGENTS.md §5 红线。

## OpenAI/Codex 版接线说明（封装层，非业务内容）

- 资源根 `<root>` = `.opencode/openai-skills/arch-drafter/`（权威副本，canonical：
  本交付的唯一权威落点，与源插件 `.agents/plugins/arch-drafter/` 1:1 镜像，
  见 `<root>/FILEMAP.md`）。本文两类相对路径分开解析：
  ① `<root>` 相对：`assets/...`、`rules/...`（自 `<root>` 起算）；
  ② SKILL.md 同目录相对：`../memory/drafting-experience.md` 即
  `<root>/skills/memory/drafting-experience.md`（自本文件所在目录起算，
  不要按 `<root>` 解析）。本技能自带脚本只有一个：`validate_spec.py`，
  与本 SKILL.md 同目录，以同目录路径执行（如
  `python3 <本目录>/validate_spec.py <spec>`）；不写回源插件路径。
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
  `<root>/assets/prompt-schema.md`、`<root>/assets/mapping-schema.md`、
  `<root>/skills/memory/drafting-experience.md`；校验器
  `<root>/skills/arch-grill/validate_spec.py`（与本文同目录，自带脚本）。
