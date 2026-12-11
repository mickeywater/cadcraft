# 任务单：本地建筑专业 CAD 绘图 Agent（`arch-drafter`）建设与验收

> **状态**：待确认执行（已定稿）  
> **目标目录**：`.opencode/agents/arch-drafter/`  
> **参考样本**：`inputs/功能辅房/`（6 张同源建筑施工图 DXF）  
> **验收输出**：`outputs/acceptance/`

---

## 1. 总体目标与硬约束

在当前工作区内构建一个**自包含的本地建筑专业绘图 Agent**（包含 `mcp_config.json`、`rules`、`skills`、`assets`、`library` 与 `benchmarks`），使 Agent 能够：

1. 通过 **Grill（交互式追问）** 将用户粗浅的建筑绘图想法，收敛为结构化的整栋建筑规格文件（`building-spec.yaml`）。
2. 基于统一抽取的 **`template.dxf`** 与 **`mapping-schema`**，**100% 通过 CADCraft MCP 工具**直接在 `template.dxf` 上完成专业建筑图纸绘制。
3. 接入用户后续投放至 **`library/`** 的国标建筑设计规范，实现**画前参数校核 + 画中/画后图面校核（边画边校对）**。
4. 最终通过拟定的验收提示词进行端到端盲测出图，在几何合规、规范校对与**三联视觉对比**上，与 `inputs/功能辅房/` 的 6 张基准图纸达成一致。

### 硬约束（不可违背）
- **MCP 一体化绑定**：不解耦 MCP；将原 `.agents/plugins/cadcraft/` 合并进 `.agents/plugins/arch-drafter/`，移除重复插件。绘图全流程必须通过 CADCraft MCP 在 `template.dxf` 上执行（`open` → `script`/`execute`/`command_line` → `inspect_drawing`/`query_entities` → `render` → `save`），严禁绕过 MCP 离线伪造 DXF。
- **单一统一模板**：平面、屋面、正/后立面、山墙 6 张图共用同一套 `template.dxf` 与 `mapping-schema`。
- **全英文专业命名**：所有输出图名、模板图层名、Schema 字段名均采用建筑专业英文标准命名并合理归并；图面内的中文注释、房间名、做法说明与图签保留中文以符合国内建筑制图习惯。
- **工作区整洁**：一次性剖析与验证脚本放 `./.tmp/`，不污染仓库根目录；不引入多余的 build/test/lint 配置。

---

## 2. 样本基线摸底与英文图名映射

经 `cadcraft-cli info` 实测，`inputs/功能辅房/` 下 6 张由同一套施工图手工拆出的 DXF 均满足 `skipped: 0`、`readNotes: []`，毫米制（建筑主体约 `106m × 10m`），标注体系为 `_TCH_ARCH&&150`（1:150，含 `_ArchTick` 与 `_AXISO`）。

| 原始样本文件（`inputs/功能辅房/`） | 标准英文图名 | 实测实体数 | 关键特征 | 验收顺序 |
| :--- | :--- | ---: | :--- | :---: |
| `山墙2.dxf` | `gable-elevation-2.dxf` | 78 | 轮廓、填充、轴号、标高、标注 | 1 |
| `山墙1.dxf` | `gable-elevation-1.dxf` | 100 | 同上，略有增加 | 2 |
| `功能车间-屋面.dxf` | `roof-plan.dxf` | 198 | 完整轴网、屋脊线、排水沟/雨水斗 | 3 |
| `功能车间-后立面图.dxf` | `rear-elevation.dxf` | 436 | 百叶、门窗、钢梁、落水管、7 个 Wipeout | 4 |
| `功能车间-正立面图.dxf` | `front-elevation.dxf` | 460 | 幕墙竖挺、门窗、15 条 Spline、多行文字 | 5 |
| `功能车间-地面.dxf` | `ground-floor-plan.dxf` | 7,020 | 含 6,437 个 Block Reference（保温线型等）、洁具、钢柱、支撑、消防/暖通设备 | 6 |

---

## 3. 目标目录架构

```text
.agents/plugins/arch-drafter/
├── plugin.json                        # 插件清单（自动发现并默认启用，需通过 agy plugin validate --strict）
├── mcp_config.json                    # 内置 CADCraft MCP 配置（cadcraft-cli mcp）
├── rules/
│   └── AGENTS.md                      # 建筑绘图全局铁律（<24KB；毫米单位、MCP 绘图、边画边校核、必渲染自检）
├── skills/
│   ├── arch-grill/SKILL.md            # 需求访谈：粗略口头需求 → building-spec.yaml
│   ├── arch-draw/SKILL.md             # 专业绘图：building-spec.yaml + template.dxf + mapping-schema → CADCraft MCP 出图
│   └── arch-review/SKILL.md           # 规范与视觉审图：library/ 国标校对 + inspect_drawing 校验 + render 审图
├── assets/
│   ├── template.dxf                   # 统一建筑底图模板（标准英文图层、线型、文字/标注样式、通用建筑图块）
│   ├── mapping-schema.json            # 机器可读：建筑图元语义 ↔ 英文图层/颜色/线型/块/样式 + 原图旧图层溯源
│   ├── mapping-schema.md              # AI 绘图规则手册（各构件的 CADCraft MCP 画法与参数约定）
│   ├── prompt-schema.yaml             # 整栋建筑 Single Source of Truth 输入模板
│   ├── prompt-schema.md               # 字段定义、必填项、默认建议值与 Grill 分轮追问话术
│   └── scripts/                       # 只读/验收辅助脚本（Schema 校验、三联视觉对比拼图；不替代 MCP 绘图）
├── library/                           # 【用户投放区】国标建筑设计规范库
│   ├── README.md                      # 投放指引（支持 MD/TXT/PDF 命名约定与索引更新方式）
│   └── index.yaml                     # 规范检索索引（规范编号、建筑场景、强制性条文关键词，按需检索防爆上下文）
└── benchmarks/
    └── workshop-annex/                # 验收基准（对应 inputs/功能辅房）
        ├── reference-renders/         # 6 张原图的标准英文命名高清基准 PNG
        ├── acceptance-prompt.md       # 验收提示词（场景 A：口头 Grill 测试词；场景 B：标准结构化验收词）
        └── acceptance-checklist.md    # 6 张图逐图质量验收清单
```

### 专业英文图层归并框架（Phase 0 剖析后定最终精确表）
彻底剔除原图 Xref 残留前缀（如 `JC-01-02-1F$0$...`）与重复中英文图层，保留原图视觉配色与线型（`CENTER`/`DOTE`/`DASH`）：
- **轴网**：`A-AXIS`（轴线）、`A-AXIS-NUM`（轴号圆与编号）
- **结构**：`S-COLS`（柱）、`S-BEAM`（梁）、`S-BRAC`（柱间支撑）
- **围护与屋面**：`A-WALL`（主墙/外墙）、`A-WALL-PART`（轻质隔墙）、`A-CURT`（幕墙/竖挺）、`A-DOOR`（门及洞口）、`A-WIND`（窗及百叶）、`A-ROOF`（屋面/屋脊）、`A-ROOF-DRAIN`（排水沟/雨水斗/落水管）、`A-SITE`（散水/室外地坪/看线）
- **构造与填充**：`A-HATCH`（填充）、`A-INSL`（保温构造）、`A-DETL`（节点细部）
- **设备与洁具**：`A-EQPM`（消防/暖通设备）、`A-FIXT`（洁具）
- **注释与图框**：`A-ANNO-DIMS`（尺寸标注）、`A-ANNO-ELEV`（标高）、`A-ANNO-TEXT`（文字说明）、`A-ANNO-SYMB`（门窗编号/引线/符号）、`A-FRAM`（图框图签）

---

## 4. 分阶段实施清单（Phase 0 → Phase 5）

### Phase 0：插件骨架整合、原图深度剖析与基准渲染
- [ ] 将 `.agents/plugins/cadcraft/` 合并重构为 `.agents/plugins/arch-drafter/` 完整骨架（含 `plugin.json`、`mcp_config.json`），删除旧的 `.agents/plugins/cadcraft/`，通过 `agy plugin validate .agents/plugins/arch-drafter --strict`。
- [ ] 在 `./.tmp/` 编写一次性分析脚本，全量盘点 6 张原图的图层、颜色、线型、文字样式、标注样式、块定义、轴网坐标、标高数值与文字内容；重点解剖 `功能车间-地面.dxf` 中 6,437 个 `Block Reference` 的构成与等价高效画法。
- [ ] 渲染 6 张原图高清 PNG 至 `.agents/plugins/arch-drafter/benchmarks/workshop-annex/reference-renders/`（英文命名），验证 Linux 无头环境下的中文字体渲染无乱码、无错位（必要时配置 `CADCRAFT_FONTFALLBACK`）。
- **退出门禁**：插件严格校验通过；6 张基准 PNG 清晰无乱码；完成原图全量分析报告。

### Phase 1：抽取统一 `template.dxf` 与 `mapping-schema`
- [ ] 从 6 张原图抽取、清洗并归并生成统一底图 `.agents/plugins/arch-drafter/assets/template.dxf`（清空模型空间，保留归并后的全英文标准图层、线型、文字样式、`_TCH_ARCH&&150` 标注样式及复用图块）。
- [ ] 同步编写 `assets/mapping-schema.json`（含 `legacy_layers` 旧图层溯源）与 `assets/mapping-schema.md`（明确每类建筑图元在 `template.dxf` 上的标准 CADCraft MCP 绘制方式）。
- [ ] 通过 CADCraft MCP 打开 `template.dxf`，绘制一张“全图元样式验证卡”并 `render` 核验。
- **退出门禁**：`cadcraft-cli info template.dxf` 零跳过零警告；验证卡渲染中所有图层颜色、线型、中文字体、标注斜线、轴号与图块均准确生效。

### Phase 2：反向提炼 `prompt-schema` 与构建 `arch-grill` Skill
- [ ] 从 6 张原图反向提炼整栋建筑统一规格模板 `assets/prompt-schema.yaml` 与说明 `assets/prompt-schema.md`，覆盖：项目与图幅、轴网与结构、竖向标高、功能分区与围护墙体/幕墙、门窗洞口表、屋面与排水、设备洁具与图面注记。
- [ ] 编写 `skills/arch-grill/SKILL.md`：规定分轮 Grill 追问流程（骨架与标高 → 围护与门窗 → 屋面/立面细部与设备），对未指定的常规工业建筑参数提供合标默认建议，收敛产出严格符合 `prompt-schema.yaml` 的 `building-spec.yaml`。
- **退出门禁**：用一句口头简略需求模拟运行 Grill 流程，能够完整追问补全并生成通过结构校验的 `building-spec.yaml`。

### Phase 3：建设 `library/` 国标规范库与 `arch-review` Skill
- [ ] 建设 `.agents/plugins/arch-drafter/library/`，编写 `README.md`（投放与使用说明）与 `index.yaml`（预置常用国标目录槽位，如 GB 50016、GB/T 50001、GB/T 50104、GB 51245 等，支持用户随时放入 MD/TXT/PDF 规范文件并按需检索）。
- [ ] 编写 `skills/arch-review/SKILL.md`，落地两道“边画边校对”防线：
  - **画前参数校对**：基于 `building-spec.yaml` 校验国标关键指标（疏散门、坡度、净高、采光/构造等），违例则拦截修正。
  - **画中/画后图面校对**：每画完阶段性图层组，执行规范条文抽检 + `inspect_drawing`/`query_entities` 几何检查 + `render` 视觉自检。
- **退出门禁**：注入故意违规的测试参数能被准确拦截；`library/` 尚无国标文件时能优雅降级执行内置基础制图校核并提示用户补充。

### Phase 4：构建 `arch-draw` Skill 与 `rules/AGENTS.md`
- [ ] 编写 `rules/AGENTS.md`（精简高信噪比，严控体量远低于 24KB 上限）。
- [ ] 编写 `skills/arch-draw/SKILL.md`，固化 **100% 基于 CADCraft MCP 在 `template.dxf` 上分层绘图** 的标准作业流程：
  1. 解析 `building-spec.yaml` + `mapping-schema`，先计算全楼统一坐标表与标高表（确保 6 图严格对齐）；
  2. MCP `open` `template.dxf`，严格按序分层绘制（轴网 → 柱墙幕墙 → 门窗洞口 → 填充保温 → 屋面排水/设备洁具 → 尺寸/标高/轴号/文字 → 图框）；
  3. 对高密度规律图元优先通过 MCP `script` 批量命令执行，杜绝手算坐标漂移；
  4. 每完成核心层级立即联动 `arch-review` 执行 `inspect_drawing` + `render` 边画边校核；
  5. MCP `save` 输出标准英文 DXF 至 `outputs/`。
- **退出门禁**：`agy plugin validate .agents/plugins/arch-drafter --strict` 零错误零警告。

### Phase 5：拟定验收提示词与全套质量验收闭环
- [ ] 编写 `benchmarks/workshop-annex/acceptance-prompt.md`（含场景 A：自然语言 Grill 验收词；场景 B：结构化 Spec 全套出图验收词）与 `acceptance-checklist.md`。
- [ ] 编写 `assets/scripts/` 中的只读三联视觉对比脚本（输入原图 PNG 与生成图 PNG，输出「原图 | 生成图 | 差异叠合图」）。
- [ ] 按由简到繁顺序（`gable-elevation-2` → `gable-elevation-1` → `roof-plan` → `rear-elevation` → `front-elevation` → `ground-floor-plan`）执行四维质量验收。
- [ ] 对验收中发现的任何缺陷，**必须回修 `template.dxf`、`mapping-schema`、`prompt-schema` 或 `skills`** 后重新走 MCP 出图复验，直至 6/6 全部通过。

---

## 5. 四维质量验收标准（Acceptance Criteria）

验收必须同时满足以下 4 项门禁方可宣告完成：

1. **门禁一：几何与图层自动化门禁（Programmatic Gate）**
   - 6 张生成 DXF 均通过 `inspect_drawing` / `query_entities` 验证：`skipped == 0`、`readNotes == []`、100% 实体归属于 `mapping-schema.json` 定义的标准英文图层（零杂层、零未归属实体）。
   - **跨图 0mm 一致性**：6 张图之间的轴网总宽、柱距、檐口标高、屋脊标高与对应门窗洞口位置严格对齐（误差 `0mm`）。
2. **门禁二：规范边画边校对门禁（Compliance Gate）**
   - 每张图均有完整的《边画边校对记录》（画前参数校核 + 画中/画后制图规范校核：三道尺寸链闭合、轴号连续、标高符号方向与数值正确、文字高度合规；用户向 `library/` 投放国标后自动生效强条校核）。
3. **门禁三：三联视觉对比门禁（Visual Parity Gate）**
   - 原图与生成图在**完全一致的视口范围与分辨率**下渲染，生成三联对比图（原图 | 生成图 | 红蓝差异叠合图）存入 `outputs/acceptance/`。
   - 逐项达标：整体轮廓与比例一致、轴网与轴号完整、墙柱/门窗/幕墙/百叶/屋脊/排水/洁具/设备无遗漏错位、图层配色线型与填充风格一致、中文文字清晰无乱码无严重重叠。
4. **门禁四：防作弊端到端盲测门禁（End-to-End Agent Test）**
   - 使用独立上下文/子 Agent 执行验收任务，**严格禁止读取 `inputs/` 原始 DXF**，仅凭 `acceptance-prompt.md` + `.agents/plugins/arch-drafter/` + CADCraft MCP 在 `template.dxf` 上独立画出全部 6 张图。
   - 同时通过 **场景 A（Grill 口头需求访谈收敛 Spec）** 与 **场景 B（Spec 驱动 6 张图 MCP 出图全过视觉验收）**。

---

## 6. 风险与应对摘要

| 风险点 | 应对策略 |
| :--- | :--- |
| Linux 无头渲染中文字体缺失/乱码 | Phase 0 首步实测渲染，按需配置 `fonts-noto-cjk` / `CADCRAFT_FONTFALLBACK` |
| `地面.dxf` 6,437 个块引用导致 MCP 过慢 | Phase 0 解剖真实构成，通过 MCP `script` 批量生成或等价标准 `Hatch`/图块表达 |
| 多图坐标与标高漂移 | 基于统一 `building-spec.yaml` 先算全楼坐标/标高锚点表，再分层调用 MCP 绘制 |
| 国标规范 PDF 体积过大撑爆上下文 | 通过 `library/index.yaml` 索引按场景/条文关键词精准按需检索，绝不全量塞入规则 |
| 规则文件超 24KB 被截断 | `rules/AGENTS.md` 仅放精炼铁律，详细手册与 Schema 放 `assets/` 与 `skills/` 渐进加载 |
