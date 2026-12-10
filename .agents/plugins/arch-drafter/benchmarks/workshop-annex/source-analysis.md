# workshop-annex 原图全量分析报告

- 状态：Phase 0 交付物，Phase 1 输入。
- 日期：2026-12-10。工具：cadcraft-cli 0.21.0，CADCraft MCP（`cadcraft-cli mcp`）。
- 样本：`inputs/功能辅房/` 6 张 DXF（毫米制）。
- 方法（只读）：`cadcraft-cli info` + `run` 引擎命令（`countlist`、`style.list`、`dimstyle.list`、`blocks.list`、`qselect.info`、`drawing.inspect` 全实体）批量 dump，`.tmp/02-analyze.py` 聚合；MCP `open` / `inspect_drawing` / `query_entities` / `find_text` / `render` 抽查验证。一次性脚本全部位于 `.tmp/`，不进入终稿。`inputs/` 原件 SHA256 在验证前后一致（见附录 A.4）。

## 1 总览

| 英文图名 | 原文件 | 实体 | 图层 | 块定义 | TEXT | 标注 | 轴号引用 | 范围（mm） |
|---|---|---:|---:|---:|---:|---:|---:|---|
| gable-elevation-2 | 山墙2.dxf | 78 | 15 | 2 | 23 | 8 | 2（A、C） | X −7707~16346，Y −33450~−14927 |
| gable-elevation-1 | 山墙1.dxf | 100 | 14 | 2 | 27 | 12 | 2（A、C） | X −8742~15810，Y −7489~10086 |
| roof-plan | 功能车间-屋面.dxf | 198 | 20 | 3 | 31 | 0 | 19（1,3~16,18,A,B,C） | X −3924~105600，Y −4690~10305 |
| rear-elevation | 功能车间-后立面图.dxf | 436 | 37 | 6 | 100 | 42 | 18（1~18 全） | X −6827~112756，Y −8605~8909 |
| front-elevation | 功能车间-正立面图.dxf | 460 | 25 | 3 | 18 | 26 | 16（1,3~16,18） | X −6827~112421，Y −8605~12846 |
| ground-floor-plan | 功能车间-地面.dxf | 7020 | 49 | 25 | 36 | 0 | 19（1,3~16,18,A,B,C） | X −3924~106100，Y −4690~10320 |

6 张图合计 8292 实体。全部满足 `skipped.count == 0`、`readNotes == []`。全部无 MTEXT（注释全部为单行 TEXT），全部单布局（`布局1`），当前图层全部为 `CDCC_Frame`，当前空间全部为 Model。

建筑主体约 105.6m（X：0~105600）× 9.6m（Y：−300~9300 墙体，轴线 A~C：0/2400/9000）。

## 2 英文图名映射

| 原文件 | 标准英文图名 | 基准 PNG |
|---|---|---|
| 山墙2.dxf | gable-elevation-2 | reference-renders/gable-elevation-2.png |
| 山墙1.dxf | gable-elevation-1 | reference-renders/gable-elevation-1.png |
| 功能车间-屋面.dxf | roof-plan | reference-renders/roof-plan.png |
| 功能车间-后立面图.dxf | rear-elevation | reference-renders/rear-elevation.png |
| 功能车间-正立面图.dxf | front-elevation | reference-renders/front-elevation.png |
| 功能车间-地面.dxf | ground-floor-plan | reference-renders/ground-floor-plan.png |

## 3 图层（全集 76 个，实体合计 8292）

`| 图层 | 颜色 | 线型 | 实体总数 | 出现图数 |`（颜色为 CAD 名称或索引；实体总数为 6 图之和）

| 图层 | 颜色 | 线型 | 实体总数 | 出现图数 |
|---|---|---|---:|---:|
| 0 | White | Continuous | 64 | 6 |
| A-CURTWALL-竖挺 | Color 13 | Continuous | 3 | 1 |
| A-DIM_ELEV | Red | Continuous | 1 | 1 |
| A-LINE | Color 171 | Continuous | 2 | 2 |
| A-WINDOW | Yellow | Continuous | 23 | 1 |
| A-百叶 | Color 253 | Continuous | 1 | 1 |
| A-辅助线 | Red | Continuous | 1 | 1 |
| A134-地面 | Magenta | Continuous | 1 | 1 |
| AA-AXIS | Green | Continuous | 168 | 6 |
| AA-AXIS_TEXT | White | Continuous | 0 | 6 |
| AA-COLUMN | Cyan | Continuous | 8 | 1 |
| AA-DIM_IDEN | Magenta | Continuous | 0 | 1 |
| AA-DIM_LEAD | Green | Continuous | 361 | 5 |
| AA-DIM_SYMB | Green | Continuous | 190 | 6 |
| AA-DOTE | Color 215 | DOTE | 1 | 1 |
| AA-PUB_DIM | Green | Continuous | 88 | 5 |
| AA-WALL | Cyan | Continuous | 124 | 1 |
| AA-WINDOW | Yellow | Continuous | 76 | 3 |
| AA-WINDOW_TEXT | Color 150 | Continuous | 3 | 1 |
| AA-散水 | Yellow | Continuous | 12 | 1 |
| AA-文字 | White | Continuous | 132 | 6 |
| AA-洁具及厨具 | Color 8 | Continuous | 68 | 1 |
| AD-AXIS-AXIS | Red | CENTER | 61 | 4 |
| CDCC_Frame | White | Continuous | 26 | 6 |
| COLUMN | Yellow | Continuous | 38 | 1 |
| DIM_LEAD | Green | Continuous | 2 | 1 |
| Defpoints | White | Continuous | 0 | 6 |
| EQUIP_灭火器 | White | Continuous | 0 | 1 |
| EQUIP_雨水斗 | White | Continuous | 6 | 1 |
| JC-01-02-1F$0$A-CURTWALL | Cyan | Continuous | 1 | 1 |
| JC-01-02-1F$0$A-CURTWALL-竖挺 | Color 13 | Continuous | 12 | 1 |
| JC-01-02-1F$0$A-PUB_HATCH | Color 252 | Continuous | 3715 | 1 |
| JC-01-02-1F$0$A-WALL | Color 41 | Continuous | 2576 | 1 |
| JC-01-02-1F$0$JC-01-02-1F$0$A-CURTWALL-竖挺 | Color 13 | Continuous | 3 | 1 |
| JC-01-02-1F$0$_TCH_BOUNDARY | White | Continuous | 0 | 1 |
| JC-01-02-RF$0$A-WATER | Green | Continuous | 1 | 1 |
| JC-02-02-1F$0$A-暖留洞 | Color 33 | Continuous | 6 | 1 |
| L-细线 | White | Continuous | 2 | 1 |
| N-提建筑 | Red | Continuous | 0 | 3 |
| PIPE-雨水 | Cyan | TG_Y | 3 | 1 |
| PUB_HATCH | Color 8 | Continuous | 19 | 1 |
| S-钢_柱间支撑 | Color 134 | Continuous | 0 | 1 |
| S-钢_钢柱 | Cyan | Continuous | 38 | 1 |
| SE_ROOF_RIDG | Color 251 | Continuous | 5 | 1 |
| STAIR | Yellow | Continuous | 1 | 1 |
| VPIPE-消防 | Red | Continuous | 0 | 3 |
| VPIPE-雨水 | Cyan | Continuous | 20 | 2 |
| VRV-PIPE | Red | Continuous | 19 | 1 |
| WINDOW_TEXT | White | Continuous | 0 | 1 |
| ZDHJ | White | Continuous | 2 | 1 |
| 图层 1 | White | Continuous | 25 | 1 |
| 建-填充 | Color 9 | Continuous | 60 | 6 |
| 建-墙 | White | Continuous | 48 | 5 |
| 建-墙-轻质墙 | Yellow | Continuous | 51 | 1 |
| 建-屋面 | Color 21 | Continuous | 10 | 2 |
| 建-屋面-排水沟落水口 | Color 175 | Continuous | 0 | 1 |
| 建-幕墙 | Color 140 | Continuous | 52 | 5 |
| 建-平-墙 | Color 30 | Continuous | 2 | 1 |
| 建-平-看线 | Color 144 | Continuous | 44 | 4 |
| 建-文字 | Color 31 | Continuous | 0 | 6 |
| 建-柱-平面-混凝土柱 | White | Continuous | 3 | 1 |
| 建-梁-剖立面-钢梁 | Color 10 | Continuous | 0 | 1 |
| 建-梁-平面-钢梁 | Yellow | Continuous | 0 | 1 |
| 建-洁具 | Color 55 | Continuous | 20 | 1 |
| 建-洞口 | Yellow | Continuous | 47 | 2 |
| 建-窗 | Color 135 | Continuous | 7 | 3 |
| 建-符号 | Color 13 | Continuous | 1 | 1 |
| 建-符号-门编号 | Color 13 | Continuous | 0 | 1 |
| 建-节点-1号笔 | Red | Continuous | 0 | 1 |
| 建-节点-3号笔 | Green | Continuous | 6 | 4 |
| 建-节点-9号笔 | Color 9 | Continuous | 3 | 1 |
| 建-设备 | Color 55 | Continuous | 0 | 1 |
| 建-轴线 | Red | CENTER | 8 | 2 |
| 建-门扇 | Color 32 | Continuous | 3 | 2 |
| 暖-VRF室外机 | White | Continuous | 19 | 1 |
| 洁具 | White | Continuous | 0 | 1 |

零实体图层共 17 个：`AA-AXIS_TEXT`、`AA-DIM_IDEN`、`Defpoints`、`EQUIP_灭火器`、`JC-01-02-1F$0$_TCH_BOUNDARY`、`N-提建筑`、`S-钢_柱间支撑`、`VPIPE-消防`、`WINDOW_TEXT`、`建-屋面-排水沟落水口`、`建-文字`、`建-梁-剖立面-钢梁`、`建-梁-平面-钢梁`、`建-符号-门编号`、`建-节点-1号笔`、`建-设备`、`洁具`。其中 `建-文字`（6 图全有）、`AA-AXIS_TEXT`（6 图全有）、`N-提建筑`、`VPIPE-消防` 为跨图空壳，Phase 1 可直接丢弃。

逐图 图层×类型 明细（`类型 | 图层 | 数量`，只列非零）：

- gable-elevation-2：BlockRef AA-AXIS 2；Circle AA-DIM_LEAD 4、AA-文字 2；Dimension AA-PUB_DIM 8；Hatch 建-填充 4；Line AA-AXIS 2、AA-DIM_LEAD 7、AA-DIM_SYMB 16、AA-DOTE 1；Polyline 0/AA-DIM_SYMB/建-墙/建-幕墙×5/建-节点-3号笔；Text AA-DIM_LEAD 14、AA-文字 9。
- gable-elevation-1：同上结构，Line AA-DIM_SYMB 32（多 16 条标高符号线），Dimension 12，Text 27。
- roof-plan：BlockRef AA-AXIS 19、EQUIP_雨水斗 6；Arc/Circle VPIPE-雨水 1/8；Hatch AA-DIM_SYMB 19、SE_ROOF_RIDG 5、建-填充 2；Line AA-AXIS 23、AD-AXIS-AXIS 19、建-平-看线 18、AA-DIM_SYMB 9 等；Polyline 33（屋面/看线/轴号圆）；Text AA-文字 31。
- rear-elevation：BlockRef 0×2、A-WINDOW×3、AA-AXIS×18、CDCC_Frame×4、建-幕墙×2；Circle 建-洞口 22（溢流口洞）、AA-DIM_LEAD 14；Dimension 42；Hatch 建-填充 19、建-幕墙 3 等；Line 111（AA-DIM_LEAD 37、AA-DIM_SYMB 35、AA-AXIS 22）；Polyline 83（建-墙 21、A-WINDOW 20、建-幕墙 16）；Text 100；Wipeout 建-轴线 7。
- front-elevation：BlockRef AA-AXIS 16、CDCC_Frame 2；Circle AA-DIM_LEAD 30；Dimension 26；Hatch 建-填充 23；Line 140；Polyline 83；Spline 图层1 15；Text 123。
- ground-floor-plan：BlockRef JC-01-02-1F$0$A-PUB_HATCH 3715、JC-01-02-1F$0$A-WALL 2576、AA-AXIS 19、AA-WINDOW 18、CDCC_Frame 17 等（见 §8）；Line 381（AA-WALL 124、AA-洁具及厨具 61、建-墙-轻质墙 51 等）；Polyline 124（0层 52、S-钢_钢柱 38 等）；Hatch 29；Circle 13；Text 36。

## 4 颜色与线型

- 颜色：实体全部 `ByLayer`，除 ground-floor-plan 有 11 个 Circle 用直接色 Color 222（VPIPE-雨水层雨水口，白色直接色在深色画布可读，Phase 1 应改回 ByLayer）。图层色以 White/Green/Yellow/Cyan/Red 为主，点缀 Color 9（填充灰）、30、31、32、33、41、55、135、140、144、150、171、175、215、251、252、253。
- 线型：`Continuous`（默认）、`CENTER`（仅 AD-AXIS-AXIS、建-轴线两轴线层）、`DOTE`（AA-DOTE 1 实体 + roof/后立面前立面定义但未用）、`DASH`（仅地面定义，未使用）、`TG_Y`（仅 PIPE-雨水 3 实体，天正雨水管线型）。山墙1 只定义 3 种（无 DOTE/CENTER/DASH）。

## 5 文字样式

| 样式 | font | bigFont | 宽比 | 用途（实测） |
|---|---|---|---|---|
| Standard | gbenor.shx | gbcbig.shx | 1.0 | 缺省（文本未实际使用） |
| ZYWK | tssdeng.shx（地面为 tssdchn.shx） | ZYWK-CHN（地面为 tssdchn.shx） | 0.7 | 当前样式；承载几乎全部中文 TEXT（字高 525/750/1050 三档） |
| ZYWK_T3 | ZYWK-ENG | ZYWK-CHN | 0.7 | 标注样式 _TCH_ARCH&&150 的文字样式 |
| HD2008 | XD-HZS | XD-HZTXT | 0.7 | 仅 1 处（地面 建-窗 属性空值） |
| _TCH_AXIS | COMPLEX | GBCBIG | 1.0 | 全部 _AXISO 轴号属性 |
| _TCH_LABEL | COMPLEX | GBCBIG | 1.0 | 后立面独有定义，未使用 |
| _TCH_WINDOW | SIMPLEX | GBCBIG | 1.0 | 门窗编号属性 + AA-WINDOW_TEXT（字高 446.25） |
| 宋体 | Microsoft YaHei |（空）| 1.0 | 屋面当前样式，但屋面 TEXT 实际全部用 ZYWK；属残留设置 |
| TG_LINETYPE | @ISOCP | @HZTXT | 0.75 | 地面独有定义，未使用 |

字高三档：525（做法/标高/说明正文）、750（图名/房间名/门廊）、1050（图名主标题/轴立面图）。门窗编号 446.25~559.29，轴号属性 637~683（随 _AXISO scale 1200 块内字高换算）。

Linux 无头渲染结论：6 张基准 PNG 中文全部清晰，无乱码、无错位、无需设置 `CADCRAFT_FONTFALLBACK`（机内 Noto Sans/Serif CJK 被默认回退链命中；SHX 字体名全部经回退解析）。`%%P` 正确渲染为 ±，`%%%` 正确渲染为 %（
...[truncated 21150 chars]