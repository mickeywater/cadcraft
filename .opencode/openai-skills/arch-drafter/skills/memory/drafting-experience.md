# arch-drafter 实战经验 Memory（氧气压缩机厂房·屋顶平面图复盘）

> 沉淀自 2026-12-11 真实图纸（`氧气压缩机厂房 - 屋顶平面图`，232 实体，`GATE1: PASS`、`review_drawing: PASS`）端到端流程。
> 适用：`arch-grill`、`arch-draw`、`arch-review` 三技能执行时作为避坑与提效参考。

---

## 1 需求访谈与规格建模（arch-grill）

1. **读图闭环核对尺寸链**：拿到参考图片先核对分跨之和与总尺寸是否闭合（如底部 `6000×4 + 580 + 6000×3 + 510 + 12000 = 55090`，顶部 `6580 + 6000×3 = 24580`），主动向用户确认缺号（如缺 `11/12` 轴、`5` 轴）及端头小尺寸（`500`/`300`/`650`）是否属于轴网还是落水管定位。
2. **0 门窗豁免闭环（R6）**：当用户明确提出豁免门窗（如纯屋顶图、纯墙体构筑物）走 0 门窗设计时，必须将用户确认的豁免理由写入 `openings.r6_waiver`（P2 起格式标准化`理由，用户YYYY-MM-DD确认`；P6 起 `review_spec.py` C1 转 `SKIP-豁免`），`validate_spec.py` 会输出 warning 并放行 R6，使 `review_spec.py` 与 `build_anchor.py` 的 P0 阶段不被阻断。
3. **无独立保温层的选填 map 口径**：`exterior_walls[].insulation` 内部 `material` 为必填；当墙体为自保温材料（如蒸压加气混凝土砌块）无单独保温层时，应**省略 `insulation` 键**，不可写 `insulation: {}`（否则触发 R2 缺键报错）。
4. **超覆盖面与未实测点位诚实隔离**：缺乏精确坐标的排水点位以及空库下无法落笔的规范通用文字，一律置 `[]`/`null` 并记入运行记录“未覆盖项/待定项”，严禁脑补坐标与条文。（P2 起多层 `floors[]`、分区 `roof_zones[]`、箭线坡度 `slopes[].style=leader` 已纳入 `prompt-schema v0.5.0`，按新契约建模，不再置空；本条 `[]/null` 仅适用于仍超覆盖面项。）

---

## 2 规范校核与人工比对（arch-review）

1. **国标库交叉物理常识复核**：`library/` 放入 `GB 50016-2014.md` 后，`C1`/`C2` 从 `SKIP-待规范` 变为 `NEEDS-REVIEW`。校核 `C2` 时不仅核对表 3.3.1（类别×耐火×层数/面积矩阵），还应同步反查表 3.1.1 的物质火灾危险性定性（如“氧气”属助燃气体，表 3.1.1 列为乙类；若用户输入丙类，必须在运行记录主动提示用户复核工艺介质）。（P6 起三词已收录 `index.yaml` 高频定位词，直查命中。）
2. **终图双背景渲染目检**：除暗底（CAD 画布）外，必须同时用 `render {plot_style: "monochrome.ctb"}` 渲染白底出图效果，文字压线与重叠在白底高对比度下最容易暴露。

---

## 3 CADCraft MCP 绘图技巧（arch-draw）

1. **`execute` vs `script` 命令选型与防挂起**：
   - `script` 中 `line`/`pline` 需在命令末尾加空行退出，但 `circle`/`rectang` 等单步参数命令结束后加空行会重复触发上一个命令导致报错。纯批量直线可用 `script`（结束前必须检查 `state.running == null`）；多段线、圆、带属性图块、引线、文字、标注优先用 `execute` JSON 调用。
   - `pline` 调用时显式传入 `width: 0`（默认会带 `const_width: 1.0`，在大图缩放下渲染过细发虚）。
2. **密集轴号气泡错位避让**：当相邻轴距 `< 1200 mm`（气泡直径 `1200`）时，`_AXISO` 必须沿外引方向错位（中心距建议 `≥ 1400 mm`）并用折线引出线连接网格端，防止轴号圆重叠。（P4 起 `build_anchor.py` A6 自动执行：`< 1440 mm`（1.2×1200）贪心分层 + 簇走廊折线，本条手工口径仅作原理参考，坐标以 `anchor.json` 为准。）
3. **`leader` 箭头大小 500 的设置与必须复位**（1:150 实例；P3 起按 scale 取族内对应项与箭头 167/333/500/667，`batch_draw.py` 已自动联动）：
   - 画 `leader` 前通过 `dimstyle.overrides {DIMASZ: 500, DIMLDRBLK: ""}` 生效（不直接改动 `_TCH_ARCH&&150` 样式定义，确保 `gate1.py` G3 与 `review_drawing.py` D4 通过）。
   - **关键**：所有 `leader` 画完后，必须立即执行 `dimstyle.overrides {clear: true}` 恢复 `_TCH_ARCH&&150` 的 `_ArchTick`（150）设置，再执行 `dimaligned`/`dimlinear` 尺寸标注。
4. **内置 `LINE` Hatch 比例选择**：对大跨度屋面（如 `55m × 21m`）使用内置 `LINE` 图案画立边/瓦楞线条纹时，`scale: 150` 会过密成实心灰块，调至 `scale: 1500` 才清晰可辨。
5. **精确句柄修改防误删**：发现文本重影或压线需要微调时，先用 `query_entities` 查询对应图层的精确 `handle` 与文本内容再 `erase`，禁止按创建序号推算句柄。
