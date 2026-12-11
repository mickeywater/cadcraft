# arch-drafter Plugin 改进与提效任务清单（对照 TASK.md）

> 对比基线：仓库根目录 `TASK.md`（Phase 0–5 目标与四维门禁）vs 真实项目实例（`氧气压缩机厂房 - 屋顶平面图`，232 实体）端到端实测暴露出的瓶颈与缺口。
>
> 交付状态（2026-12-11）：P1–P5、P7 已在分支 `openchamber/cadcraft-p1-p7` 交付（证据见 `benchmarks/workshop-annex/p*-evidence/`）；P6 索引关键词与 C1 豁免已交付，5 规范投放挂卡待哥裁决转用户投放（见 `p6-library-evidence/source-survey.md`）。本清单为问题与任务定义原文，保留备查，不追踪状态。

---

## 一、实测遇到的问题汇总

1. **MCP 单实体往返过多，出图效率低**：绘制 232 个实体（24 `_AXISO` + 36 `_FZH` + 19 `leader` + 24 `dimaligned` + 31 `text` 等）触发了 140+ 次独立 `execute` 调用；`script` 对交互式空行/命令重入（如 `circle` 多空行重入、`line` 少空行挂起、`pline` 默认 `const_width=1.0`）敏感，导致高密度图元未能像 `TASK.md` §4/§6 预期那样一键批量下发。
2. **Schema 对真实工业厂房覆盖面偏窄**：`prompt-schema v0.4.0` 仅面向单层、单 `roof_type`、仅支持 `5%/0.5%` 三角坡度，无法直接建模本次遇到的**地上 2 层高低跨**、**分区上人/不上人/检修屋面**、**`leader` 箭线式坡度（`10%`/`2%`/`1%`）**与**无实测坐标时按图面标注引线定位**。
3. **多比例标注样式与 `gate1`/`review_drawing` 硬编码冲突**：`prompt-schema` 允许 `1:50`/`1:100`/`1:150`/`1:200`，但 `template.dxf`、`gate1.py` G3 与 `review_drawing.py` D4 均写死校验 `_TCH_ARCH&&150`；实际按 `1:100` 出图时缺乏自动匹配的比例标注样式族。
4. **密集轴号气泡缺乏自动避让算法**：`build_anchor.py` 未处理相邻轴距 `< 1200 mm`（本例 `580/510/600 mm` 变形缝双轴）时 `_AXISO`（Ø1200）气泡碰撞问题，需人工手算错位点与折线引出。
5. **文字重叠靠终图目检才发现，返工率高**：本例在 CP3/CP4 `render` 阶段先后发现 `出屋面` 与 `变形缝` 交叉、`15.000` 与 `翻边 H=700` 重叠，需查句柄 `erase` 重画；缺乏画前/存盘前文本包围盒碰撞预检。
6. **`library/` 规范库与检索效率不完整**：除已投放 `GB 50016-2014.md` 外，其余 5 槽位仍为 `missing`；`review_spec.py` 对 `GB 50016` 命中 24+ 行后仍需人工从长文查找表 3.1.1/3.3.1，且在 `r6_waiver` 豁免 0 门窗时 `C1` 仍输出冗长疏散门证据。
7. **`leader` 箭头与图框未模板化**：`leader` 箭头 `500` 需每次手工临时下发 `dimstyle.overrides` 再 `clear`，且 `template.dxf` 缺少通用参数化图框/图签块。

---

## 二、改进与提效任务清单（按优先级排序）

| 编号 | 优先级 | 对应 TASK.md 章节 | 改进任务 | 预期收益 |
|---|---|---|---|---|
| **P1** | P0 | §4 Phase 4 / §6（高密度批量绘图） | **开发 MCP 批量命令编译器（`skills/arch-draw/batch_draw.py`）**：基于 `anchor.json` 生成经验证的无挂起 `.scr` 脚本或调用 `cadcraft-cli run` 批量传入 `--cmd` JSON 行，覆盖轴网、`_AXISO`、`_FZH`、双线墙、批量标注与文字（默认 `pline` `width=0`）。 | 将单图 140+ 次 MCP 调用压缩至 **≤10 次**，消除空行挂起与漏写错位。 |
| **P2** | P0 | §4 Phase 2 / Phase 5（Schema 泛化） | **升级 `prompt-schema` 至 v0.5.0**：①支持 `roof_zones` 分区屋面（每区独立 `elevation_m` 与 `roof_type`）；②`slopes[]` 支持 `style: leader \| triangle` 及 `arrow_size`；③支持多层 `floors[]` 骨架与 `openings.r6_waiver` 标准化写入 `arch-grill/SKILL.md` 与 `prompt-schema.md`。 | 覆盖多跨高低差、检修/上人混合屋面与常规工程箭线坡度图，减少“未覆盖项”退化。 |
| **P3** | P1 | §4 Phase 1 / §5 门禁一（多比例与模板） | **扩展 `template.dxf` 多比例标注族与引线样式**：在模板中预置 `_TCH_ARCH&&100` / `_TCH_ARCH&&150` / `_TCH_ARCH&&200`、专用 `leader` 样式（箭头 500 随比例联动）及标准图框块；同步改造 `gate1.py` G3 与 `review_drawing.py` D4 按 `drawing_scale` 动态校验。 | 真正支持 `1:100`/`1:200` 等比例出图，免去每次手调 `dimstyle.overrides` 与手画图框。 |
| **P4** | P1 | §4 Phase 4 / §5 门禁一（0mm 锚点表） | **增强 `build_anchor.py` 自动排版计算**：①对相邻轴距 `< 1.2 × 1200 mm` 的轴对自动生成错位 `bubble_at` 与折线引出点；②支持基于字高与字符数估算注释/引线落点避让区间。 | 消灭密集变形缝轴号重叠，减少绘图时的坐标人工换算。 |
| **P5** | P1 | §4 Phase 3 / §5 门禁三（边画边校） | **在 `review_drawing.py` 增加“文本 bbox 碰撞预检”（Tier D5）**：读取 `texts` / `entities` 计算文字近似包围盒并检测与文字、轴线、图元框的交叉，在 `render` 前自动告警并标出冲突句柄。 | 把文字压线/重叠拦截提前到毫秒级脚本阶段，大幅减少 `render → 查句柄 → 擦除重画` 返工。 |
| **P6** | P2 | §4 Phase 3 / §6（`library/` 按需检索） | **完善 `library/` 规范库与 `review_spec.py` 联动**：①补齐 `GB/T 50001`、`GB/T 50104`、`GB 51245`、`GB 50345`、`GB 50033` 投放；②在 `index.yaml` 为 `GB 50016` 增加 `表3.1.1`、`表3.3.1`、`助燃气体` 等高频核心表关键词；③当 `openings.r6_waiver` 非空时，`C1` 自动转为 `SKIP-豁免` 并提示关联楼层复核。 | 减少人工翻查长规范文档时间，缩短 `arch-review` 人工比对耗时。 |
| **P7** | P2 | §4 Phase 0 / `plugin.json` | **补齐插件元数据（`assets/logo.svg`）**：消除 `agy plugin validate --strict` 的 `no logo` 提示。 | 插件元数据 100% 完整，无任何提示信息。 |
