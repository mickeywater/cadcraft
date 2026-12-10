# Phase 1 验证卡核验记录（MCP 绘制 + render 目检）

- 卡片：`validation-card.dxf`（93 实体，全经 CADCraft MCP 在 template 副本上绘制，chunks A/B/C 三段落盘）
- 渲染：`validation-card.png`（MCP render 白底全幅）+ C1~C4 窗口细检（.tmp/crop-C*.png）
- 模板零污染：绘制前后 `assets/template.dxf` SHA256 均为 `a423255b…024529`（卡片只画在副本上）
- 卡片自检：`info` 93 实体 / skipped 0 / readNotes 空；图层分布 24/24 标准层全覆盖、0/Defpoints 零实体

##  checklist（对照 TASK Phase 1 退出门禁）

| 项 | 结果 | 证据 |
|---|---|---|
| 24 图层颜色 | 通过 | 全幅渲染 24 色齐现（红/绿/青/黄/C134/C140/C21/144/9/252/40/8 等） |
| 线型 CENTER | 通过 | R01 红轴线通长点划（LTSCALE 100 生效） |
| 线型 TG_Y/DOTE/DASH | 通过 | R12 青色雨水线 / R24 绿点线与虚线可区分（三处实体覆盖，颜色仍 ByLayer） |
| 中文字体 ZYWK | 通过 | C1 标题、C3 做法/图题/坡度清晰无乱码（Noto CJK 回退） |
| 标注斜线 | 通过 | C3 7500 绿标注两端 _ArchTick 斜线 + 白字 525 |
| 轴号 | 通过 | C1 绿圈 + 黑“5”（白字在白底渲染为黑）；属性层 A-ANNO-TEXT、样式 _TCH_AXIS/HD2008 |
| 图块 21/21 | 通过 | 20 插入 + _ArchTick 经标注样式生效；ENTRY-01 百线入口组合色彩正确 |
| %%P / %%% | 通过 | C3 “±0.000”“坡度 5%” |
| 零直接色 | 通过 | 93 实体颜色全 ByLayer（线型覆盖 3 处为 schema 允许） |
| 地坪宽线/遮罩/填充 | 通过 | R13 宽 100 青线；R10/R25 1430 遮罩框；R14/R15 填充 |

## 绘制中发现（已同步回 mapping-schema）

- D1 门窗编号改独立 TEXT：insert attribs 在无 attdef 块上被报 unknownTags（A-DOR/WIN 全系）；源图 AA-WINDOW_TEXT 本就有独立 TEXT 先例 → schema 改为“编号用 h446.25 TEXT 画在 A-ANNO-SYMB”。
- D2 自定义填充需 .pat 加载：多孔材料/碎沙等非内置（hatch 报 unknown pattern）；卡片 A-INSL 暂用 ANSI32 s100 占位，最终保温图案 Phase 4 定。
- D3 轴号字高 840：引擎取 attdef 定义高 0.7×1200（源 TCH 为 fit 压缩 637~683），气泡内仍清晰；样式取定义 HD2008，渲染无差。
- D4 Wipeout 显示边框：遮罩在渲染中现黄框（CAD 默认行为），不影响遮罩功能。
- D5 R20 行标签与“6.000”轻微交叠：卡片排版问题，非模板问题。
