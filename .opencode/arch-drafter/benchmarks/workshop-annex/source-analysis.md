# workshop-annex 原图全量分析报告

- 状态：Phase 0 交付物，Phase 1 输入。
- 日期：2026-12-10。工具：cadcraft-cli 0.21.0，CADCraft MCP（`cadcraft-cli mcp`）。
- 样本：`inputs/功能辅房/` 6 张 DXF（毫米制）。
- 方法（只读）：`cadcraft-cli info` + `run` 引擎命令（`countlist`、`style.list`、`dimstyle.list`、`blocks.list`、`qselect.info`、`drawing.inspect` 全实体）批量 dump，`.tmp/02-analyze.py` + `.tmp/04-report.py` 聚合；MCP `open` / `inspect_drawing` / `query_entities` / `find_text` / `render` / `execute` 验证链路。一次性脚本与中间 dump 全部位于 `.tmp/`，不进入终稿。`inputs/` 原件 SHA256 在验证前后一致（见附录 A.4）。

## 1 总览

| 英文图名 | 原文件 | 实体 | 图层 | 块定义 | TEXT | 标注 | 轴号引用 | 范围（mm） |
|---|---|---:|---:|---:|---:|---:|---:|---|
| gable-elevation-2 | 山墙2.dxf | 78 | 15 | 2 | 23 | 8 | 2（A、C） | X −7707~16346，Y −33450~−14927 |
| gable-elevation-1 | 山墙1.dxf | 100 | 14 | 2 | 27 | 12 | 2（A、C） | X −8742~15810，Y −7489~10086 |
| roof-plan | 功能车间-屋面.dxf | 198 | 20 | 3 | 31 | 0 | 19（1,3~16,18,A,B,C） | X −3924~105600，Y −4690~10305 |
| rear-elevation | 功能车间-后立面图.dxf | 436 | 37 | 6 | 100 | 42 | 18（1~18 全） | X −6827~112756，Y −8605~8909 |
| front-elevation | 功能车间-正立面图.dxf | 460 | 25 | 3 | 123 | 26 | 16（1,3~16,18） | X −6827~112421，Y −8605~12846 |
| ground-floor-plan | 功能车间-地面.dxf | 7020 | 49 | 25 | 36 | 0 | 19（1,3~16,18,A,B,C） | X −3924~106100，Y −4690~10320 |

6 张图合计 8292 实体。全部满足 `skipped.count == 0`、`readNotes == []`。全部无 MTEXT（注释全部为单行 TEXT）。全部单布局（`布局1`），当前图层全部为 `CDCC_Frame`，当前空间全部为 Model。建筑主体长 105.6m（X：0~105600），深 9.6m（墙体 Y：−300~9300；轴线 A/B/C：0/2400/9000）。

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

| 图层 | 颜色 | 线型 | 实体总数 | 出现图 |
|---|---|---|---:|---|
| 0 | White | Continuous | 64 | gable-elevation-2, gable-elevation-1, roof-plan, rear-elevation, front-elevation, ground-floor-plan |
| A-CURTWALL-竖挺 | Color 13 | Continuous | 3 | front-elevation |
| A-DIM_ELEV | Red | Continuous | 1 | rear-elevation |
| A-LINE | Color 171 | Continuous | 2 | rear-elevation, front-elevation |
| A-WINDOW | Yellow | Continuous | 23 | rear-elevation |
| A-百叶 | Color 253 | Continuous | 1 | rear-elevation |
| A-辅助线 | Red | Continuous | 1 | ground-floor-plan |
| A134-地面 | Magenta | Continuous | 1 | front-elevation |
| AA-AXIS | Green | Continuous | 168 | gable-elevation-2, gable-elevation-1, roof-plan, rear-elevation, front-elevation, ground-floor-plan |
| AA-AXIS_TEXT | White | Continuous | 0 | gable-elevation-2, gable-elevation-1, roof-plan, rear-elevation, front-elevation, ground-floor-plan |
| AA-COLUMN | Cyan | Continuous | 8 | ground-floor-plan |
| AA-DIM_IDEN | Magenta | Continuous | 0 | rear-elevation |
| AA-DIM_LEAD | Green | Continuous | 361 | gable-elevation-2, gable-elevation-1, roof-plan, rear-elevation, front-elevation |
| AA-DIM_SYMB | Green | Continuous | 190 | gable-elevation-2, gable-elevation-1, roof-plan, rear-elevation, front-elevation, ground-floor-plan |
| AA-DOTE | Color 215 | DOTE | 1 | gable-elevation-2 |
| AA-PUB_DIM | Green | Continuous | 88 | gable-elevation-2, gable-elevation-1, roof-plan, rear-elevation, front-elevation |
| AA-WALL | Cyan | Continuous | 124 | ground-floor-plan |
| AA-WINDOW | Yellow | Continuous | 76 | rear-elevation, front-elevation, ground-floor-plan |
| AA-WINDOW_TEXT | Color 150 | Continuous | 3 | ground-floor-plan |
| AA-散水 | Yellow | Continuous | 12 | ground-floor-plan |
| AA-文字 | White | Continuous | 132 | gable-elevation-2, gable-elevation-1, roof-plan, rear-elevation, front-elevation, ground-floor-plan |
| AA-洁具及厨具 | Color 8 | Continuous | 68 | ground-floor-plan |
| AD-AXIS-AXIS | Red | CENTER | 61 | roof-plan, rear-elevation, front-elevation, ground-floor-plan |
| CDCC_Frame | White | Continuous | 26 | gable-elevation-2, gable-elevation-1, roof-plan, rear-elevation, front-elevation, ground-floor-plan |
| COLUMN | Yellow | Continuous | 38 | ground-floor-plan |
| DIM_LEAD | Green | Continuous | 2 | ground-floor-plan |
| Defpoints | White | Continuous | 0 | gable-elevation-2, gable-elevation-1, roof-plan, rear-elevation, front-elevation, ground-floor-plan |
| EQUIP_灭火器 | White | Continuous | 0 | ground-floor-plan |
| EQUIP_雨水斗 | White | Continuous | 6 | roof-plan |
| JC-01-02-1F$0$A-CURTWALL | Cyan | Continuous | 1 | ground-floor-plan |
| JC-01-02-1F$0$A-CURTWALL-竖挺 | Color 13 | Continuous | 12 | ground-floor-plan |
| JC-01-02-1F$0$A-PUB_HATCH | Color 252 | Continuous | 3715 | ground-floor-plan |
| JC-01-02-1F$0$A-WALL | Color 41 | Continuous | 2576 | ground-floor-plan |
| JC-01-02-1F$0$JC-01-02-1F$0$A-CURTWALL-竖挺 | Color 13 | Continuous | 3 | ground-floor-plan |
| JC-01-02-1F$0$_TCH_BOUNDARY | White | Continuous | 0 | ground-floor-plan |
| JC-01-02-RF$0$A-WATER | Green | Continuous | 1 | roof-plan |
| JC-02-02-1F$0$A-暖留洞 | Color 33 | Continuous | 6 | ground-floor-plan |
| L-细线 | White | Continuous | 2 | rear-elevation |
| N-提建筑 | Red | Continuous | 0 | rear-elevation, front-elevation, ground-floor-plan |
| PIPE-雨水 | Cyan | TG_Y | 3 | ground-floor-plan |
| PUB_HATCH | Color 8 | Continuous | 19 | ground-floor-plan |
| S-钢_柱间支撑 | Color 134 | Continuous | 0 | ground-floor-plan |
| S-钢_钢柱 | Cyan | Continuous | 38 | ground-floor-plan |
| SE_ROOF_RIDG | Color 251 | Continuous | 5 | roof-plan |
| STAIR | Yellow | Continuous | 1 | rear-elevation |
| VPIPE-消防 | Red | Continuous | 0 | rear-elevation, front-elevation, ground-floor-plan |
| VPIPE-雨水 | Cyan | Continuous | 20 | roof-plan, ground-floor-plan |
| VRV-PIPE | Red | Continuous | 19 | ground-floor-plan |
| WINDOW_TEXT | White | Continuous | 0 | ground-floor-plan |
| ZDHJ | White | Continuous | 2 | roof-plan |
| 图层 1 | White | Continuous | 25 | front-elevation |
| 建-填充 | Color 9 | Continuous | 60 | gable-elevation-2, gable-elevation-1, roof-plan, rear-elevation, front-elevation, ground-floor-plan |
| 建-墙 | White | Continuous | 48 | gable-elevation-2, gable-elevation-1, rear-elevation, front-elevation, ground-floor-plan |
| 建-墙-轻质墙 | Yellow | Continuous | 51 | ground-floor-plan |
| 建-屋面 | Color 21 | Continuous | 10 | roof-plan, rear-elevation |
| 建-屋面-排水沟落水口 | Color 175 | Continuous | 0 | rear-elevation |
| 建-幕墙 | Color 140 | Continuous | 52 | gable-elevation-2, gable-elevation-1, rear-elevation, front-elevation, ground-floor-plan |
| 建-平-墙 | Color 30 | Continuous | 2 | ground-floor-plan |
| 建-平-看线 | Color 144 | Continuous | 44 | roof-plan, rear-elevation, front-elevation, ground-floor-plan |
| 建-文字 | Color 31 | Continuous | 0 | gable-elevation-2, gable-elevation-1, roof-plan, rear-elevation, front-elevation, ground-floor-plan |
| 建-柱-平面-混凝土柱 | White | Continuous | 3 | ground-floor-plan |
| 建-梁-剖立面-钢梁 | Color 10 | Continuous | 0 | rear-elevation |
| 建-梁-平面-钢梁 | Yellow | Continuous | 0 | rear-elevation |
| 建-洁具 | Color 55 | Continuous | 20 | ground-floor-plan |
| 建-洞口 | Yellow | Continuous | 47 | rear-elevation, ground-floor-plan |
| 建-窗 | Color 135 | Continuous | 7 | rear-elevation, front-elevation, ground-floor-plan |
| 建-符号 | Color 13 | Continuous | 1 | rear-elevation |
| 建-符号-门编号 | Color 13 | Continuous | 0 | ground-floor-plan |
| 建-节点-1号笔 | Red | Continuous | 0 | rear-elevation |
| 建-节点-3号笔 | Green | Continuous | 6 | gable-elevation-2, gable-elevation-1, rear-elevation, front-elevation |
| 建-节点-9号笔 | Color 9 | Continuous | 3 | rear-elevation |
| 建-设备 | Color 55 | Continuous | 0 | roof-plan |
| 建-轴线 | Red | CENTER | 8 | rear-elevation, front-elevation |
| 建-门扇 | Color 32 | Continuous | 3 | rear-elevation, ground-floor-plan |
| 暖-VRF室外机 | White | Continuous | 19 | ground-floor-plan |
| 洁具 | White | Continuous | 0 | ground-floor-plan |

零实体图层共 17 个：`AA-AXIS_TEXT`、`AA-DIM_IDEN`、`Defpoints`、`EQUIP_灭火器`、`JC-01-02-1F$0$_TCH_BOUNDARY`、`N-提建筑`、`S-钢_柱间支撑`、`VPIPE-消防`、`WINDOW_TEXT`、`建-屋面-排水沟落水口`、`建-文字`、`建-梁-剖立面-钢梁`、`建-梁-平面-钢梁`、`建-符号-门编号`、`建-节点-1号笔`、`建-设备`、`洁具`。其中 `建-文字` 与 `AA-AXIS_TEXT` 在 6 图中全为空壳，`N-提建筑` 与 `VPIPE-消防` 在 3 图中为空壳。Phase 1 直接丢弃这 17 个。

原图存在三套图层体系混用：`建-*`（天正默认）、`AA-*`（后处理注释）、`JC-*$0$*`（Xref 绑定残留）。重复对：`A-WINDOW`（后立面 23）与 `AA-WINDOW`（3 图 76）；`WINDOW_TEXT`（空）与 `AA-WINDOW_TEXT`（3）；`建-洁具`（20）与 `AA-洁具及厨具`（68）与 `洁具`（空）；`COLUMN`（38）与 `AA-COLUMN`（8）与 `建-柱-平面-混凝土柱`（3）。Phase 1 按 TASK §3 英文框架归并，保留出现图数多的一侧配色。

## 4 颜色与线型

直接色（非 ByLayer）实体共 357 个，占 8292 的 4.3%。逐图清单：

| 图 | 直接色 | 类型 | 所在图层 | 数量 |
|---|---|---|---|---:|
| gable-elevation-2 | White | Text | AA-DIM_LEAD | 14 |
| gable-elevation-1 | White | Text | AA-DIM_LEAD | 14 |
| roof-plan | Color 222 | Circle | VPIPE-雨水 | 8 |
| roof-plan | Color 222 | Arc | VPIPE-雨水 | 1 |
| roof-plan | Color 40 | Text | AA-文字 | 3 |
| rear-elevation | White | Text | AA-DIM_LEAD | 81 |
| rear-elevation | Green | Circle | 建-洞口 | 19 |
| rear-elevation | Color 8 | Polyline | A-WINDOW | 7 |
| rear-elevation | Color 40 | Text | AA-文字 | 5 |
| rear-elevation | Red | Polyline | 0 | 2 |
| rear-elevation | Cyan | Hatch | L-细线 | 2 |
| front-elevation | White | Text | AA-DIM_LEAD | 104 |
| front-elevation | Color 40 | Text | AA-文字 | 1 |
| ground-floor-plan | Red | Polyline | 0 | 38 |
| ground-floor-plan | Color 40 | Text | AA-文字 | 26 |
| ground-floor-plan | ByBlock | Polyline | 0 | 14 |
| ground-floor-plan | Color 222 | Circle | VPIPE-雨水 | 11 |
| ground-floor-plan | Color 222 | Polyline | PIPE-雨水 | 3 |
| ground-floor-plan | Color 150 | Block Reference | AA-WINDOW | 1 |
| ground-floor-plan | Color 150 | Polyline | AA-WINDOW | 1 |
| ground-floor-plan | Color 8 | Hatch | 建-平-墙 | 1 |
| ground-floor-plan | Cyan | Polyline | 建-平-墙 | 1 |

语义：White 213 个全部是 AA-DIM_LEAD 层做法说明文字（把绿色层色压成白色）；Color 40 共 35 个，值锁定为房间名与图名（车间 6、屋面（不上人） 3、门廊 3、连廊 2、（戊类 4、耐火等级二级） 4、男卫 1、女卫 1、盥洗室 1、-1 1、-2 1、水泥找平层平整度正负差相加小于 1、20mm 1、1 2、2 1、a 1、b 1、c 1）；Color 222 共 23 个，全部是雨水口与雨水管符号；Green 19 个是后立面溢流口洞圆。其余 7935 个实体全部 ByLayer。Phase 1 归并时把直接色收敛回图层色，同时保留白字做法与橙字房名的视觉效果。

线型：`Continuous` 为默认；`CENTER` 只用于 AD-AXIS-AXIS 与 建-轴线两个轴线层；`DOTE` 全库只有 1 个在用实体（山墙2 AA-DOTE），屋面与正后立面只定义未使用；`DASH` 只在地面定义，零使用；`TG_Y` 只用于 PIPE-雨水 3 个实体（天正雨水管线型）。山墙1 五种线型只出现 Continuous 系。

## 5 文字样式

| 样式 | 英文字体 | 中文字体 | 宽比 | 使用位置 |
|---|---|---|---|---|
| Standard | gbenor.shx | gbcbig.shx | 1.0 | 缺省样式，6 图正文零引用 |
| ZYWK | tssdeng.shx（地面为 tssdchn.shx） | ZYWK-CHN（地面为 tssdchn.shx） | 0.7 | 当前样式，承载 340 个 TEXT 中的 337 个 |
| ZYWK_T3 | ZYWK-ENG | ZYWK-CHN | 0.7 | 标注样式 _TCH_ARCH&&150 的文字样式 |
| HD2008 | XD-HZS | XD-HZTXT | 0.7 | 1 处引用（地面建-窗层空属性） |
| _TCH_AXIS | COMPLEX | GBCBIG | 1.0 | 全部 76 个 _AXISO 轴号属性 |
| _TCH_LABEL | COMPLEX | GBCBIG | 1.0 | 后立面独有定义，零引用 |
| _TCH_WINDOW | SIMPLEX | GBCBIG | 1.0 | 门窗编号属性；AA-WINDOW_TEXT 3 个（MQ2、MQ1、MD1824，字高 446.25） |
| 宋体 | Microsoft YaHei | （空） | 1.0 | 屋面当前样式，屋面 31 个 TEXT 实际全部用 ZYWK，属残留设置 |
| TG_LINETYPE | @ISOCP | @HZTXT | 0.75 | 地面独有定义，零引用 |

全库 TEXT 共 340 个（23、27、31、100、123、36 之和）。字高三档：525（做法与标高与说明正文）、750（图名与房间名与门廊）、1050（图题主字）。门窗编号字高 446.25 至 559.29。轴号属性字高 637 至 683。

Linux 无头渲染结论：6 张基准 PNG 中文全部清晰，无乱码，无错位，无需设置 `CADCRAFT_FONTFALLBACK`（机内 Noto Sans/Serif CJK 被默认回退链命中，SHX 字体名全部经回退解析）。`%%P` 渲染为 ±，`%%%` 渲染为 %（屋面 0.5%%% 与 5%%% 在 PNG 中显示为 0.5% 与 5%）。

## 6 标注样式

`_TCH_ARCH&&150`（5 图定义，地面无定义且无标注实体）：箭头块 `_ArchTick`，箭头尺寸 150，文字样式 ZYWK_T3，字高 525，文字颜色索引 7，小数位 0，线性比例 1.0，主单位十进制，尺寸界线延伸 375，偏移 450，文字间隙 150，文字内置，适配 fit 3。88 个标注（8、12、42、26 之和）全部用该样式，类型全部 aligned。

`STANDARD`：6 图有定义，零引用。

## 7 块定义（去重 29 个，引用 6523 个）

| 块定义 | 全图引用总数 |
|---|---:|
| $LinePat$岩棉板 | 3715 |
| $LinePat$波浪线 | 2576 |
| _AXISO | 76 |
| 66D55C | 22 |
| 一拖一外机1 | 19 |
| 11111 | 16 |
| JC-01-02-1F$0$A$C3AC55402 | 13 |
| _FZH | 11 |
| $TwtSys$00000546 | 10 |
| $DorLib2D$00000228 | 7 |
| $WINLIB2D$00000001 | 7 |
| JC-01-02-1F$0$JC-01-02-1F$0$A$C3AC55402 | 7 |
| $TwtSys$00000139 | 6 |
| $DorLib2D$00000001 | 5 |
| $DorLib2D$00000002 | 5 |
| $plan$00002878 | 4 |
| JC-01-02-1F$0$$lvtry$00000171 | 4 |
| A$C12CC1AC8 | 3 |
| JC-01-02-1F$0$$lvtry$00000173 | 3 |
| JC-01-02-1F$0$$lvtry$00000219 | 3 |
| 25222 | 2 |
| A$C997b2d93 | 2 |
| $plan$00002826 | 2 |
| $WINLIB2D$00000007 | 1 |
| 2025.09.22-庆阳 t3$0$sink2 | 1 |
| 67YTGD | 1 |
| JC-01-02-1F$0$$lvtry$00000191 | 1 |
| POIDUCHC | 1 |

引用总数 6523 个：Model 顶层 6513 个（2、2、25、29、18、6437 之和）加嵌套 10 个（地面 `$TwtSys$00000546` 只出现在别的块定义内部，qselect 在 Model 层命中 0 个句柄）。`_ArchTick` 6 图有定义，零引用（只被标注样式当箭头）。跨图共有定义只有 `_AXISO`（76 个引用）与 `_ArchTick` 两个。`66D55C` 在后立面 4 个、正立面 2 个、地面 16 个，合计 22 个，全部远置（见 §8.2）。

## 8 地面块引用解剖（6437 个）

### 8.1 两类线型填充（6291 个，占 6437 的 97.7%）

- $LinePat$岩棉板引用 3715 个：旋转 {4.7124: 602, 3.1416: 3113}；X 范围 -300.0~105248.7；Y 范围 -245.4~9055.0；X 相邻间距众数 [(51.4, 189), (51.5, 136), (51.3, 127), (51.6, 27), (50.8, 12), (4.1, 11)]
- $LinePat$波浪线引用 2576 个：旋转 {4.7125: 209, 1.5708: 209, 3.1417: 1079, 6.2832: 1079}；X 范围 -291.0~105300.0；Y 范围 -289.1~9294.3；X 相邻间距众数 [(147.8, 44), (147.7, 42), (150.0, 30), (0.1, 22), (148.5, 16), (147.9, 12)]

`$LinePat$岩棉板`：定义 7 个实体，引用 3715 个，图层 JC-01-02-1F$0$A-PUB_HATCH（Color 252）。旋转只有两个值：π（3113 个）与 3π/2（602 个）。Y 缩放恒为 2.139082222437259，X 缩放为负值（镜像），绝对值 2.139 至 2.188，随墙段长度微调。X 相邻间距众数为 51.4mm、51.5mm、51.3mm。

`$LinePat$波浪线`：定义 2 个实体，引用 2576 个，图层 JC-01-02-1F$0$A-WALL（Color 41）。旋转四个值：π 与 2π 各 1079 个，π/2 与 3π/2 各 209 个。Y 缩放恒为 0.2455774770459767，X 缩放绝对值 0.246 至 0.267，正负成对，数量相同。X 相邻间距众数为 147.8mm、147.7mm、150.0mm。

两类插入点 X 范围覆盖整栋建筑（-300 至 105300），沿墙体连续排布。Phase 1 高效替代画法：放弃 6291 个逐点插入，改用墙体多段线加自定义 Hatch 线型图案表达保温与波浪线。排布原点取墙段起点，间距取 51.4mm（岩棉板）与 148mm（波浪线），方向取墙段走向。

### 8.2 其余 Model 顶层引用（146 个）

- `_AXISO` 19 个（轴号，见 §9）。
- 门窗 18 个：`$DorLib2D$00000001` 5 个（属性 M1024 有值 2 个，空值 3 个），`$DorLib2D$00000002` 5 个（M1524 1 个、MLC2442 2 个、MLC2447 2 个），`$WINLIB2D$00000001` 7 个（C1313 5 个、XC1313 2 个），`$WINLIB2D$00000007` 1 个（空属性，建-窗层）。AA-WINDOW_TEXT 层另有 MQ2、MQ1、MD1824 3 个独立 TEXT。
- 洁具区 25 个：`$DorLib2D$00000228` 7 个（空属性，AA-洁具及厨具层，X=16600 与 20100 两列），`$plan$00002878` 4 个（定义 73 个实体，全库最复杂），`$plan$00002826` 2 个，JC-01-02-1F$0$$lvtry$00000171 4 个、00000173 3 个、00000191 1 个、00000219 3 个，`2025.09.22-庆阳 t3$0$sink2` 1 个。
- 暖通室外机 `一拖一外机1` 19 个（定义 38 个实体，暖-VRF室外机层）：Y=9881.4 一排 6 个，Y=9668.4 一排 13 个。
- 柱符号 `_FZH` 11 个（缩放 200，旋转 90 度）：8 个在 AA-COLUMN 层，3 个在 建-柱-平面-混凝土柱层，坐标落在 X 15000 至 22500、Y 3650 至 8900。
- 幕墙竖挺 20 个：JC-01-02-1F$0$A$C3AC55402 13 个（12 个在同名前缀层，1 个在 AA-WINDOW 层），双层嵌套 JC-01-02-1F$0$JC-01-02-1F$0$A$C3AC55402 7 个（4 个在 建-墙层，3 个在双层嵌套层）。
- 远置残留 34 个（插入点在建筑 200m 以外，渲染取景自动忽略，Phase 1 丢弃）：66D55C 16 个（CDCC_Frame 层，X -501368 至 -401368），11111 16 个（建-洞口层，X -223897 至 365657），67YTGD 1 个（A-辅助线层，位于 -281996、86235），POIDUCHC 1 个（CDCC_Frame 层，位于 -577562、279826）。
- 嵌套引用 10 个：`$TwtSys$00000546` 在 Model 顶层零命中（qselect 命中 0 个句柄），countlist 在别的块定义内部数出 10 个。

19、18、25、19、11、20、34 加总为 146。146 加 6291 得 6437。

### 8.3 其他图块引用

- 后立面：`_AXISO` 18 个；25222 2 个（定义 100 个实体，位于建筑两端 X=7149.9 与 107150）；A$C12CC1AC8 3 个（定义 4 个实体，A-WINDOW 层）；A$C997b2d93 2 个（定义 2 个实体，建-幕墙层，X 缩放 -1 镜像）；66D55C 4 个远置。
- 正立面：`_AXISO` 16 个；66D55C 2 个远置。
- 屋面：`_AXISO` 19 个；`$TwtSys$00000139` 6 个（定义 3 个实体，EQUIP_雨水斗层，雨水斗，缩放 1.5）。
- 山墙：每图 `_AXISO` 2 个。

## 9 轴网

屋面、地面、正立面三图共用编号轴，X 坐标：0（1 轴）、7500（3 轴）、15000（4 轴）、22500（5 轴）、30000（6 轴）、37500（7 轴）、45000（8 轴）、50550（9 轴）、52250（10 轴）、62700（11 轴）、73500（12 轴）、75600（13 轴）、82500（14 轴）、90000（15 轴）、97500（16 轴）、105000（18 轴）。三图轴号属性都不含 2 与 17（互相印证，原图如此）。

无号附加轴线：屋面与正立面在 X=51150、51650、74100、75000 有轴线无轴号。地面再加 X=18500、60000、Y=4500 三条无号轴线。

字母轴（屋面、地面）：A 在 Y=0，B 在 Y=2400，C 在 Y=9000。轴号块插在 X=-3323.7（屋面）与 -3323.8（地面）、Y 取轴线值的位置。

山墙：A、C 两轴位于 X=0 与 X=9000。山墙2 的 A 在 X=0、C 在 X=9000。山墙1 相反（C 在 X=0、A 在 X=9000）。两图为镜像视角。

后立面镜像：轴号从左到右为 18 至 1（18 在 X=0.1，1 在 X=105000.1），与正立面（1 在 X=0，18 在 X=105000）成镜像。后立面是唯一含 2 轴与 17 轴的图（2 在 X=100000.1，17 在 X=5000.1）。后立面轴线 X 坐标带 0.1 与 0.3 小数偏移（0.0 与 0.1、30000.1 与 30000.3 成对出现），跨图对齐以正立面、屋面、地面的整数轴为准，后立面只取轴号语义。

立面 Y 向轴层线：正立面 Y=-150、0、5300。后立面 Y=0、5300。对应标高 -0.150、±0.000 与 5.300。

## 10 标高

高程 TEXT 字高全部 525，样式 ZYWK，图层 AA-文字：

| 图 | 高程值与个数 |
|---|---|
| gable-elevation-2 | -0.150 1 个、5.400 1 个、6.000 1 个、%%P0.000 1 个 |
| gable-elevation-1 | -0.150 2 个、5.400 2 个、6.000 2 个、%%P0.000 2 个 |
| roof-plan | 6.000 3 个（女儿墙顶） |
| rear-elevation | -0.150 2 个、4.700 1 个、5.300 2 个、6.000 2 个、%%P0.000 2 个 |
| front-elevation | -0.150 2 个、4.700 1 个、5.300 2 个、6.000 2 个、%%P0.000 2 个 |
| ground-floor-plan | -0.008 1 个、-0.020 2 个、-0.150 1 个、%%P0.000 2 个 |

%%P0.000 在 PNG 中渲染为 ±0.000。

## 11 逐图明细

每节含四块：类型-图层交叉表、TEXT 全量表、块属性全量表、标注与填充小结。数据由 `.tmp/04-report.py` 从全实体 dump 直接生成，未经手编辑。

### 11.1 gable-elevation-2（78 个实体）

**类型-图层交叉表（只列非零）：**

| 类型 | 图层 | 数量 |
|---|---|---:|
| Block Reference | AA-AXIS | 2 |
| Circle | AA-DIM_LEAD | 4 |
| Circle | AA-文字 | 2 |
| Dimension | AA-PUB_DIM | 8 |
| Hatch | 建-填充 | 4 |
| Line | AA-AXIS | 2 |
| Line | AA-DIM_LEAD | 7 |
| Line | AA-DIM_SYMB | 16 |
| Line | AA-DOTE | 1 |
| Polyline | 0 | 1 |
| Polyline | AA-DIM_SYMB | 1 |
| Polyline | 建-墙 | 1 |
| Polyline | 建-幕墙 | 5 |
| Polyline | 建-节点-3号笔 | 1 |
| Text | AA-DIM_LEAD | 14 |
| Text | AA-文字 | 9 |

**TEXT 全量（23 个，去重 19 个）：**

| 值 | 次数 | 字高 | 样式 | 图层 |
|---|---:|---|---|---|
| 预辊涂氟碳漆 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| + | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 金属粉 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 0.6mm | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| A | 1 | {500.29: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| ~ | 1 | {1050.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| C | 1 | {520.25: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 轴立面图 | 1 | {1050.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 1:150 | 1 | {750.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 厚 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 750 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 型闪银色压型钢板 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 65mm | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 宽 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 厚闪银色彩钢板收边 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 5.400 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 6.000 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| -0.150 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| %%P0.000 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |

**块属性全量（2 行）：**

| 块 | tag | 值 | 样式 | 图层 | X | Y |
|---|---|---|---|---|---:|---:|
| _AXISO | A | C | _TCH_AXIS | AA-AXIS | 9000.0 | -30936.3 |
| _AXISO | A | A | _TCH_AXIS | AA-AXIS | -0.0 | -30936.3 |

**标注（8）：**样式 {'_TCH_ARCH&&150': 8}；类型 {'aligned': 8}；测量值 [150.0, 300.0, 300.0, 600.0, 5400.0, 6150.0, 9000.0, 9600.0]

**填充（4）：**{('ANSI33', 120.0, '建-填充'): 1, ('ANSI37', 25.0, '建-填充'): 3}

### 11.2 gable-elevation-1（100 个实体）

**类型-图层交叉表（只列非零）：**

| 类型 | 图层 | 数量 |
|---|---|---:|
| Block Reference | AA-AXIS | 2 |
| Circle | AA-DIM_LEAD | 4 |
| Circle | AA-文字 | 2 |
| Dimension | AA-PUB_DIM | 12 |
| Hatch | 建-填充 | 4 |
| Line | AA-AXIS | 2 |
| Line | AA-DIM_LEAD | 6 |
| Line | AA-DIM_SYMB | 32 |
| Polyline | 0 | 1 |
| Polyline | AA-DIM_SYMB | 1 |
| Polyline | 建-墙 | 1 |
| Polyline | 建-幕墙 | 5 |
| Polyline | 建-节点-3号笔 | 1 |
| Text | AA-DIM_LEAD | 14 |
| Text | AA-文字 | 13 |

**TEXT 全量（27 个，去重 19 个）：**

| 值 | 次数 | 字高 | 样式 | 图层 |
|---|---:|---|---|---|
| 预辊涂氟碳漆 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| + | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 金属粉 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 0.6mm | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 5.400 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| 6.000 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| -0.150 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| %%P0.000 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| C | 1 | {520.25: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| ~ | 1 | {1050.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| A | 1 | {500.29: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 轴立面图 | 1 | {1050.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 1:150 | 1 | {750.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 65mm | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 宽 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 厚闪银色彩钢板收边 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 厚 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 750 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 型闪银色压型钢板 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |

**块属性全量（2 行）：**

| 块 | tag | 值 | 样式 | 图层 | X | Y |
|---|---|---|---|---|---:|---:|
| _AXISO | A | A | _TCH_AXIS | AA-AXIS | 9000.0 | -4975.9 |
| _AXISO | A | C | _TCH_AXIS | AA-AXIS | -0.0 | -4975.9 |

**标注（12）：**样式 {'_TCH_ARCH&&150': 12}；类型 {'aligned': 12}；测量值 [150.0, 150.0, 300.0, 300.0, 600.0, 600.0, 5400.0, 5400.0, 6150.0, 6150.0, 9000.0, 9600.0]

**填充（4）：**{('ANSI33', 120.0, '建-填充'): 1, ('ANSI37', 25.0, '建-填充'): 3}

### 11.3 roof-plan（198 个实体）

**类型-图层交叉表（只列非零）：**

| 类型 | 图层 | 数量 |
|---|---|---:|
| Arc | VPIPE-雨水 | 1 |
| Block Reference | AA-AXIS | 19 |
| Block Reference | EQUIP_雨水斗 | 6 |
| Circle | VPIPE-雨水 | 8 |
| Hatch | AA-DIM_SYMB | 19 |
| Hatch | SE_ROOF_RIDG | 5 |
| Hatch | 建-填充 | 2 |
| Line | AA-AXIS | 23 |
| Line | AA-DIM_SYMB | 9 |
| Line | AD-AXIS-AXIS | 19 |
| Line | CDCC_Frame | 1 |
| Line | JC-01-02-RF$0$A-WATER | 1 |
| Line | 建-屋面 | 3 |
| Line | 建-平-看线 | 18 |
| Polyline | AA-DIM_SYMB | 19 |
| Polyline | CDCC_Frame | 1 |
| Polyline | ZDHJ | 2 |
| Polyline | 建-屋面 | 7 |
| Polyline | 建-平-看线 | 4 |
| Text | AA-文字 | 31 |

**TEXT 全量（31 个，去重 7 个）：**

| 值 | 次数 | 字高 | 样式 | 图层 |
|---|---:|---|---|---|
| 0.5%%% | 10 | {525.0: 10} | {'ZYWK': 10} | {'AA-文字': 10} |
| 5%%% | 9 | {525.0: 9} | {'ZYWK': 9} | {'AA-文字': 9} |
| 6.000 | 3 | {525.0: 3} | {'ZYWK': 3} | {'AA-文字': 3} |
| 屋面（不上人） | 3 | {750.0: 3} | {'ZYWK': 3} | {'AA-文字': 3} |
| ( | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| 女儿墙顶 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| ) | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |

**块属性全量（19 行）：**

| 块 | tag | 值 | 样式 | 图层 | X | Y |
|---|---|---|---|---|---:|---:|
| _AXISO | A | 18 | _TCH_AXIS | AA-AXIS | 105000.0 | -4089.5 |
| _AXISO | A | 16 | _TCH_AXIS | AA-AXIS | 97500.0 | -4089.5 |
| _AXISO | A | 15 | _TCH_AXIS | AA-AXIS | 90000.0 | -4089.5 |
| _AXISO | A | 14 | _TCH_AXIS | AA-AXIS | 82500.0 | -4089.5 |
| _AXISO | A | 13 | _TCH_AXIS | AA-AXIS | 75600.0 | -4089.5 |
| _AXISO | A | 12 | _TCH_AXIS | AA-AXIS | 73500.0 | -4089.5 |
| _AXISO | A | 11 | _TCH_AXIS | AA-AXIS | 62700.0 | -4089.5 |
| _AXISO | A | 10 | _TCH_AXIS | AA-AXIS | 52250.0 | -4089.5 |
| _AXISO | A | 9 | _TCH_AXIS | AA-AXIS | 50550.0 | -4089.5 |
| _AXISO | A | 8 | _TCH_AXIS | AA-AXIS | 45000.0 | -4089.5 |
| _AXISO | A | 7 | _TCH_AXIS | AA-AXIS | 37500.0 | -4089.5 |
| _AXISO | A | 6 | _TCH_AXIS | AA-AXIS | 30000.0 | -4089.5 |
| _AXISO | A | 5 | _TCH_AXIS | AA-AXIS | 22500.0 | -4089.5 |
| _AXISO | A | 4 | _TCH_AXIS | AA-AXIS | 15000.0 | -4089.5 |
| _AXISO | A | 3 | _TCH_AXIS | AA-AXIS | 7500.0 | -4089.5 |
| _AXISO | A | 1 | _TCH_AXIS | AA-AXIS | 0.0 | -4089.5 |
| _AXISO | A | C | _TCH_AXIS | AA-AXIS | -3323.7 | 9000.0 |
| _AXISO | A | B | _TCH_AXIS | AA-AXIS | -3323.7 | 2400.0 |
| _AXISO | A | A | _TCH_AXIS | AA-AXIS | -3323.7 | 0.0 |

**填充（26）：**{('ANSI32', 100.0, 'SE_ROOF_RIDG'): 5, ('能通行的沼泽地', 97.5, '建-填充'): 1, ('纤维材料', 50.0, '建-填充'): 1, ('SOLID', 1.0, 'AA-DIM_SYMB'): 19}

### 11.4 rear-elevation（436 个实体）

**类型-图层交叉表（只列非零）：**

| 类型 | 图层 | 数量 |
|---|---|---:|
| Block Reference | 0 | 2 |
| Block Reference | A-WINDOW | 3 |
| Block Reference | AA-AXIS | 18 |
| Block Reference | CDCC_Frame | 4 |
| Block Reference | 建-幕墙 | 2 |
| Circle | AA-DIM_LEAD | 14 |
| Circle | AA-文字 | 2 |
| Circle | 建-洞口 | 22 |
| Circle | 建-符号 | 1 |
| Dimension | AA-PUB_DIM | 42 |
| Hatch | A-百叶 | 1 |
| Hatch | L-细线 | 2 |
| Hatch | 建-填充 | 19 |
| Hatch | 建-幕墙 | 3 |
| Line | A-DIM_ELEV | 1 |
| Line | AA-AXIS | 22 |
| Line | AA-DIM_LEAD | 37 |
| Line | AA-DIM_SYMB | 35 |
| Line | AD-AXIS-AXIS | 9 |
| Line | 建-墙 | 1 |
| Line | 建-平-看线 | 5 |
| Line | 建-窗 | 1 |
| Polyline | 0 | 5 |
| Polyline | A-LINE | 1 |
| Polyline | A-WINDOW | 20 |
| Polyline | AA-DIM_LEAD | 2 |
| Polyline | AA-DIM_SYMB | 1 |
| Polyline | AA-WINDOW | 10 |
| Polyline | STAIR | 1 |
| Polyline | 建-墙 | 21 |
| Polyline | 建-幕墙 | 16 |
| Polyline | 建-节点-3号笔 | 1 |
| Polyline | 建-节点-9号笔 | 3 |
| Polyline | 建-门扇 | 2 |
| Text | AA-DIM_LEAD | 81 |
| Text | AA-文字 | 19 |
| Wipeout | 建-轴线 | 7 |

**TEXT 全量（100 个，去重 43 个）：**

| 值 | 次数 | 字高 | 样式 | 图层 |
|---|---:|---|---|---|
| + | 9 | {525.0: 9} | {'ZYWK': 9} | {'AA-DIM_LEAD': 9} |
| 金属粉 | 9 | {525.0: 9} | {'ZYWK': 9} | {'AA-DIM_LEAD': 9} |
| 预辊涂氟碳漆 | 6 | {525.0: 6} | {'ZYWK': 6} | {'AA-DIM_LEAD': 6} |
| 0.6mm | 6 | {525.0: 6} | {'ZYWK': 6} | {'AA-DIM_LEAD': 6} |
| 宽 | 5 | {525.0: 5} | {'ZYWK': 5} | {'AA-DIM_LEAD': 5} |
| 溢流口，洞直径 | 3 | {525.0: 3} | {'ZYWK': 3} | {'AA-DIM_LEAD': 3} |
| 150mm | 3 | {525.0: 3} | {'ZYWK': 3} | {'AA-DIM_LEAD': 3} |
| 余同 | 3 | {525.0: 3} | {'ZYWK': 3} | {'AA-DIM_LEAD': 3} |
| RAL7024 | 3 | {525.0: 3} | {'ZYWK': 3} | {'AA-DIM_LEAD': 3} |
| 氟碳漆 | 3 | {525.0: 3} | {'ZYWK': 3} | {'AA-DIM_LEAD': 3} |
| 2.5mm | 3 | {525.0: 3} | {'ZYWK': 3} | {'AA-DIM_LEAD': 3} |
| 65mm | 3 | {525.0: 3} | {'ZYWK': 3} | {'AA-DIM_LEAD': 3} |
| 5.300 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| 连廊 | 2 | {750.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| 65 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 应急照明灯具 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 厚闪银色彩钢板收边 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 6.000 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| -0.150 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| %%P0.000 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| 厚闪银色铝板 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 厚 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 750 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 型闪银色压型钢板 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 厚深灰彩钢板收边 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| -1 | 1 | {750.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| -2 | 1 | {750.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 闪银色 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 0.6 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 厚彩钢板边框（余同） | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 钢套管 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| DN150 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| （余同） | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 中心距室内地面 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 300 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 4.700 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 门廊 | 1 | {750.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 厚深灰色铝单板 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 18 | 1 | {414.51: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| ~ | 1 | {1050.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 1 | 1 | {559.29: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 轴立面图 | 1 | {1050.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 1:150 | 1 | {750.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |

**块属性全量（18 行）：**

| 块 | tag | 值 | 样式 | 图层 | X | Y |
|---|---|---|---|---|---:|---:|
| _AXISO | A | 7 | _TCH_AXIS | AA-AXIS | 67500.1 | -5712.7 |
| _AXISO | A | 18 | _TCH_AXIS | AA-AXIS | 0.1 | -5855.3 |
| _AXISO | A | 17 | _TCH_AXIS | AA-AXIS | 5000.1 | -5855.3 |
| _AXISO | A | 16 | _TCH_AXIS | AA-AXIS | 7500.1 | -5855.3 |
| _AXISO | A | 15 | _TCH_AXIS | AA-AXIS | 15000.1 | -5855.3 |
| _AXISO | A | 14 | _TCH_AXIS | AA-AXIS | 22500.1 | -5855.3 |
| _AXISO | A | 13 | _TCH_AXIS | AA-AXIS | 29400.1 | -5855.3 |
| _AXISO | A | 12 | _TCH_AXIS | AA-AXIS | 31500.1 | -5855.3 |
| _AXISO | A | 11 | _TCH_AXIS | AA-AXIS | 42300.1 | -5855.3 |
| _AXISO | A | 10 | _TCH_AXIS | AA-AXIS | 52750.1 | -5855.3 |
| _AXISO | A | 9 | _TCH_AXIS | AA-AXIS | 54450.1 | -5855.3 |
| _AXISO | A | 8 | _TCH_AXIS | AA-AXIS | 60000.1 | -5855.3 |
| _AXISO | A | 6 | _TCH_AXIS | AA-AXIS | 75000.1 | -5855.3 |
| _AXISO | A | 5 | _TCH_AXIS | AA-AXIS | 82500.1 | -5855.3 |
| _AXISO | A | 4 | _TCH_AXIS | AA-AXIS | 90000.1 | -5855.3 |
| _AXISO | A | 3 | _TCH_AXIS | AA-AXIS | 97500.1 | -5855.3 |
| _AXISO | A | 2 | _TCH_AXIS | AA-AXIS | 100000.1 | -5855.3 |
| _AXISO | A | 1 | _TCH_AXIS | AA-AXIS | 105000.1 | -5855.3 |

**标注（42）：**样式 {'_TCH_ARCH&&150': 42}；类型 {'aligned': 42}；测量值 [150.0, 150.0, 300.0, 300.0, 400.0, 449.9, 500.0, 700.0, 700.0, 900.0, 1100.0, 1100.0, 1300.0, 1300.0, 1500.0, 1500.0, 1500.0, 1500.0, 1500.0, 1500.0, 1500.0, 2500.0, 2500.0, 3149.9, 5000.0, 5000.0, 5300.0, 5300.0, 6150.0, 6150.0, 6150.0, 7500.0, 7500.0, 7500.0, 7500.0, 7500.0, 7500.0, 7500.0, 7500.0, 11050.0, 11400.0, 105600.0]

**填充（25）：**{('ANSI33', 200.0, '建-填充'): 6, ('ANSI37', 25.0, '建-填充'): 7, ('碎沙', 20.0, '建-幕墙'): 1, ('碎沙', 20.0, '建-填充'): 1, ('MUDST', 50.0, '建-填充'): 4, ('纤维材料', 50.0, '建-填充'): 1, ('ANSI37', 25.0, '建-幕墙'): 2, ('ANSI32', 20.0, 'A-百叶'): 1, ('SOLID', 1.0, 'L-细线'): 2}

### 11.5 front-elevation（460 个实体）

**类型-图层交叉表（只列非零）：**

| 类型 | 图层 | 数量 |
|---|---|---:|
| Block Reference | AA-AXIS | 16 |
| Block Reference | CDCC_Frame | 2 |
| Circle | AA-DIM_LEAD | 30 |
| Circle | AA-文字 | 2 |
| Dimension | AA-PUB_DIM | 26 |
| Hatch | 建-填充 | 23 |
| Line | AA-AXIS | 20 |
| Line | AA-DIM_LEAD | 42 |
| Line | AA-DIM_SYMB | 35 |
| Line | AA-WINDOW | 12 |
| Line | AD-AXIS-AXIS | 10 |
| Line | 建-墙 | 2 |
| Line | 建-幕墙 | 2 |
| Line | 建-平-看线 | 16 |
| Line | 建-轴线 | 1 |
| Polyline | 0 | 1 |
| Polyline | A-CURTWALL-竖挺 | 3 |
| Polyline | A-LINE | 1 |
| Polyline | A134-地面 | 1 |
| Polyline | AA-DIM_LEAD | 2 |
| Polyline | AA-DIM_SYMB | 1 |
| Polyline | AA-WINDOW | 24 |
| Polyline | 图层 1 | 10 |
| Polyline | 建-墙 | 18 |
| Polyline | 建-幕墙 | 15 |
| Polyline | 建-窗 | 4 |
| Polyline | 建-节点-3号笔 | 3 |
| Spline | 图层 1 | 15 |
| Text | AA-DIM_LEAD | 104 |
| Text | AA-文字 | 19 |

**TEXT 全量（123 个，去重 39 个）：**

| 值 | 次数 | 字高 | 样式 | 图层 |
|---|---:|---|---|---|
| + | 13 | {525.0: 13} | {'ZYWK': 13} | {'AA-DIM_LEAD': 13} |
| 金属粉 | 13 | {525.0: 13} | {'ZYWK': 13} | {'AA-DIM_LEAD': 13} |
| 预辊涂氟碳漆 | 10 | {525.0: 10} | {'ZYWK': 10} | {'AA-DIM_LEAD': 10} |
| 0.6mm | 10 | {525.0: 10} | {'ZYWK': 10} | {'AA-DIM_LEAD': 10} |
| RAL7024 | 7 | {525.0: 7} | {'ZYWK': 7} | {'AA-DIM_LEAD': 7} |
| 65mm | 6 | {525.0: 6} | {'ZYWK': 6} | {'AA-DIM_LEAD': 6} |
| 宽 | 6 | {525.0: 6} | {'ZYWK': 6} | {'AA-DIM_LEAD': 6} |
| 厚 | 4 | {525.0: 4} | {'ZYWK': 4} | {'AA-DIM_LEAD': 4} |
| 750 | 4 | {525.0: 4} | {'ZYWK': 4} | {'AA-DIM_LEAD': 4} |
| 氟碳漆 | 3 | {525.0: 3} | {'ZYWK': 3} | {'AA-DIM_LEAD': 3} |
| 厚深灰彩钢板收边 | 3 | {525.0: 3} | {'ZYWK': 3} | {'AA-DIM_LEAD': 3} |
| 厚闪银色彩钢板收边 | 3 | {525.0: 3} | {'ZYWK': 3} | {'AA-DIM_LEAD': 3} |
| 型闪银色压型钢板 | 3 | {525.0: 3} | {'ZYWK': 3} | {'AA-DIM_LEAD': 3} |
| 2.5 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 厚深灰色铝板合金扣盖 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| （金属盖板、上下框） | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 灰蓝色中空钢化 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| LOW-E | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 玻璃 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 5.300 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| 6.000 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| -0.150 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| %%P0.000 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| 2.5mm | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 厚深灰色铝板边框 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-DIM_LEAD': 2} |
| 闪银色 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| LOGO | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 及背后骨架由总包单位二次深化 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 具体位置由业主确定后再施工 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 1 | 1 | {559.29: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| ~ | 1 | {1050.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 18 | 1 | {414.51: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 轴立面图 | 1 | {1050.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 1:150 | 1 | {750.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 3mm | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 厚深灰色铝单板 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 4.700 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 型深灰色压型钢板 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-DIM_LEAD': 1} |
| 门廊 | 1 | {750.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |

**块属性全量（16 行）：**

| 块 | tag | 值 | 样式 | 图层 | X | Y |
|---|---|---|---|---|---:|---:|
| _AXISO | A | 18 | _TCH_AXIS | AA-AXIS | 105000.0 | -5818.1 |
| _AXISO | A | 16 | _TCH_AXIS | AA-AXIS | 97500.0 | -5818.1 |
| _AXISO | A | 15 | _TCH_AXIS | AA-AXIS | 90000.0 | -5818.1 |
| _AXISO | A | 14 | _TCH_AXIS | AA-AXIS | 82500.0 | -5818.1 |
| _AXISO | A | 13 | _TCH_AXIS | AA-AXIS | 75600.0 | -5818.1 |
| _AXISO | A | 12 | _TCH_AXIS | AA-AXIS | 73500.0 | -5818.1 |
| _AXISO | A | 11 | _TCH_AXIS | AA-AXIS | 62700.0 | -5818.1 |
| _AXISO | A | 10 | _TCH_AXIS | AA-AXIS | 52250.0 | -5818.1 |
| _AXISO | A | 9 | _TCH_AXIS | AA-AXIS | 50550.0 | -5818.1 |
| _AXISO | A | 8 | _TCH_AXIS | AA-AXIS | 45000.0 | -5818.1 |
| _AXISO | A | 7 | _TCH_AXIS | AA-AXIS | 37500.0 | -5818.1 |
| _AXISO | A | 6 | _TCH_AXIS | AA-AXIS | 30000.0 | -5818.1 |
| _AXISO | A | 5 | _TCH_AXIS | AA-AXIS | 22500.0 | -5818.1 |
| _AXISO | A | 4 | _TCH_AXIS | AA-AXIS | 15000.0 | -5818.1 |
| _AXISO | A | 3 | _TCH_AXIS | AA-AXIS | 7500.0 | -5818.1 |
| _AXISO | A | 1 | _TCH_AXIS | AA-AXIS | 0.0 | -5818.1 |

**标注（26）：**样式 {'_TCH_ARCH&&150': 26}；类型 {'aligned': 26}；测量值 [150.0, 150.0, 300.0, 300.0, 500.0, 700.0, 700.0, 900.0, 5300.0, 5300.0, 6150.0, 6150.0, 6150.0, 7500.0, 7500.0, 7500.0, 7500.0, 7500.0, 7500.0, 7500.0, 7500.0, 7500.0, 7500.0, 11050.0, 11400.0, 105600.0]

**填充（23）：**{('ANSI33', 200.0, '建-填充'): 3, ('ANSI37', 25.0, '建-填充'): 10, ('ANSI33', 120.0, '建-填充'): 1, ('LINE', 20.0, '建-填充'): 4, ('能通行的沼泽地', 97.5, '建-填充'): 1, ('碎沙', 20.0, '建-填充'): 4}

### 11.6 ground-floor-plan（7020 个实体）

**类型-图层交叉表（只列非零）：**

| 类型 | 图层 | 数量 |
|---|---|---:|
| Block Reference | A-辅助线 | 1 |
| Block Reference | AA-AXIS | 19 |
| Block Reference | AA-COLUMN | 8 |
| Block Reference | AA-WINDOW | 18 |
| Block Reference | AA-洁具及厨具 | 7 |
| Block Reference | CDCC_Frame | 17 |
| Block Reference | JC-01-02-1F$0$A-CURTWALL-竖挺 | 12 |
| Block Reference | JC-01-02-1F$0$A-PUB_HATCH | 3715 |
| Block Reference | JC-01-02-1F$0$A-WALL | 2576 |
| Block Reference | JC-01-02-1F$0$JC-01-02-1F$0$A-CURTWALL-竖挺 | 3 |
| Block Reference | 建-墙 | 4 |
| Block Reference | 建-柱-平面-混凝土柱 | 3 |
| Block Reference | 建-洁具 | 18 |
| Block Reference | 建-洞口 | 16 |
| Block Reference | 建-窗 | 1 |
| Block Reference | 暖-VRF室外机 | 19 |
| Circle | DIM_LEAD | 2 |
| Circle | VPIPE-雨水 | 11 |
| Hatch | AA-DIM_SYMB | 1 |
| Hatch | PUB_HATCH | 19 |
| Hatch | 建-填充 | 8 |
| Hatch | 建-平-墙 | 1 |
| Line | 0 | 2 |
| Line | AA-AXIS | 23 |
| Line | AA-DIM_SYMB | 18 |
| Line | AA-WALL | 124 |
| Line | AA-WINDOW | 6 |
| Line | AA-散水 | 1 |
| Line | AA-洁具及厨具 | 61 |
| Line | AD-AXIS-AXIS | 23 |
| Line | CDCC_Frame | 1 |
| Line | COLUMN | 38 |
| Line | JC-02-02-1F$0$A-暖留洞 | 6 |
| Line | VRV-PIPE | 19 |
| Line | 建-墙-轻质墙 | 51 |
| Line | 建-平-看线 | 1 |
| Line | 建-洞口 | 6 |
| Line | 建-门扇 | 1 |
| Polyline | 0 | 52 |
| Polyline | AA-DIM_SYMB | 2 |
| Polyline | AA-WINDOW | 6 |
| Polyline | AA-散水 | 11 |
| Polyline | JC-01-02-1F$0$A-CURTWALL | 1 |
| Polyline | PIPE-雨水 | 3 |
| Polyline | S-钢_钢柱 | 38 |
| Polyline | 建-幕墙 | 4 |
| Polyline | 建-平-墙 | 1 |
| Polyline | 建-洁具 | 2 |
| Polyline | 建-洞口 | 3 |
| Polyline | 建-窗 | 1 |
| Text | AA-WINDOW_TEXT | 3 |
| Text | AA-文字 | 33 |

**TEXT 全量（36 个，去重 22 个）：**

| 值 | 次数 | 字高 | 样式 | 图层 |
|---|---:|---|---|---|
| 车间 | 6 | {750.0: 6} | {'ZYWK': 6} | {'AA-文字': 6} |
| （戊类 | 4 | {525.0: 4} | {'ZYWK': 4} | {'AA-文字': 4} |
| 耐火等级二级） | 4 | {525.0: 4} | {'ZYWK': 4} | {'AA-文字': 4} |
| -0.020 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| %%P0.000 | 2 | {525.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| 1 | 2 | {750.0: 2} | {'ZYWK': 2} | {'AA-文字': 2} |
| MQ2 | 1 | {446.25: 1} | {'_TCH_WINDOW': 1} | {'AA-WINDOW_TEXT': 1} |
| MQ1 | 1 | {446.25: 1} | {'_TCH_WINDOW': 1} | {'AA-WINDOW_TEXT': 1} |
| MD1824 | 1 | {446.25: 1} | {'_TCH_WINDOW': 1} | {'AA-WINDOW_TEXT': 1} |
| 与道路顺坡连接 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| -0.150 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 门廊 | 1 | {750.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 水泥找平层平整度正负差相加小于 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 20mm | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| -0.008 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 2 | 1 | {750.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| a | 1 | {750.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| b | 1 | {750.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 男卫 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 女卫 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| 盥洗室 | 1 | {525.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |
| c | 1 | {750.0: 1} | {'ZYWK': 1} | {'AA-文字': 1} |

**块属性全量（44 行）：**

| 块 | tag | 值 | 样式 | 图层 | X | Y |
|---|---|---|---|---|---:|---:|
| $DorLib2D$00000228 | A |  | _TCH_WINDOW | AA-洁具及厨具 | 16600.0 | 8150.0 |
| $DorLib2D$00000228 | A |  | _TCH_WINDOW | AA-洁具及厨具 | 16600.0 | 6950.0 |
| $DorLib2D$00000228 | A |  | _TCH_WINDOW | AA-洁具及厨具 | 16600.0 | 4550.0 |
| $DorLib2D$00000228 | A |  | _TCH_WINDOW | AA-洁具及厨具 | 16600.0 | 5750.0 |
| $DorLib2D$00000228 | A |  | _TCH_WINDOW | AA-洁具及厨具 | 20100.0 | 6400.0 |
| $DorLib2D$00000228 | A |  | _TCH_WINDOW | AA-洁具及厨具 | 20100.0 | 7400.0 |
| $DorLib2D$00000228 | A |  | _TCH_WINDOW | AA-洁具及厨具 | 20100.0 | 8300.0 |
| $DorLib2D$00000002 | A | M1524 | ZYWK | AA-WINDOW | 15000.0 | 2050.0 |
| $WINLIB2D$00000001 | A | C1313 | _TCH_WINDOW | AA-WINDOW | 11250.0 | 9150.0 |
| $DorLib2D$00000002 | A | MLC2442 | _TCH_WINDOW | AA-WINDOW | 2500.0 | 9150.0 |
| $WINLIB2D$00000001 | A | C1313 | _TCH_WINDOW | AA-WINDOW | 17650.0 | 9150.0 |
| _AXISO | A | C | _TCH_AXIS | AA-AXIS | -3323.8 | 9000.0 |
| _AXISO | A | B | _TCH_AXIS | AA-AXIS | -3323.8 | 2400.0 |
| _AXISO | A | A | _TCH_AXIS | AA-AXIS | -3323.8 | 0.0 |
| _AXISO | A | 18 | _TCH_AXIS | AA-AXIS | 105000.0 | -4089.5 |
| _AXISO | A | 16 | _TCH_AXIS | AA-AXIS | 97500.0 | -4089.5 |
| _AXISO | A | 15 | _TCH_AXIS | AA-AXIS | 90000.0 | -4089.5 |
| _AXISO | A | 14 | _TCH_AXIS | AA-AXIS | 82500.0 | -4089.5 |
| _AXISO | A | 13 | _TCH_AXIS | AA-AXIS | 75600.0 | -4089.5 |
| _AXISO | A | 12 | _TCH_AXIS | AA-AXIS | 73500.0 | -4089.5 |
| _AXISO | A | 11 | _TCH_AXIS | AA-AXIS | 62700.0 | -4089.5 |
| _AXISO | A | 10 | _TCH_AXIS | AA-AXIS | 52250.0 | -4089.5 |
| _AXISO | A | 9 | _TCH_AXIS | AA-AXIS | 50550.0 | -4089.5 |
| _AXISO | A | 8 | _TCH_AXIS | AA-AXIS | 45000.0 | -4089.5 |
| _AXISO | A | 7 | _TCH_AXIS | AA-AXIS | 37500.0 | -4089.5 |
| _AXISO | A | 6 | _TCH_AXIS | AA-AXIS | 30000.0 | -4089.5 |
| _AXISO | A | 5 | _TCH_AXIS | AA-AXIS | 22500.0 | -4089.5 |
| _AXISO | A | 4 | _TCH_AXIS | AA-AXIS | 15000.0 | -4089.5 |
| _AXISO | A | 3 | _TCH_AXIS | AA-AXIS | 7500.0 | -4089.5 |
| _AXISO | A | 1 | _TCH_AXIS | AA-AXIS | -0.0 | -4089.5 |
| $DorLib2D$00000001 | A |  | _TCH_WINDOW | AA-WINDOW | 25825.0 | 3600.0 |
| $DorLib2D$00000001 | A |  | _TCH_WINDOW | AA-WINDOW | 23225.0 | 3600.0 |
| $DorLib2D$00000001 | A | M1024 | _TCH_WINDOW | AA-WINDOW | 18500.0 | 4350.0 |
| $DorLib2D$00000001 | A | M1024 | _TCH_WINDOW | AA-WINDOW | 21798.8 | 5700.0 |
| $WINLIB2D$00000007 | A |  | HD2008 | 建-窗 | 17650.0 | 8900.0 |
| $DorLib2D$00000001 | A |  | _TCH_WINDOW | AA-WINDOW | 29425.0 | 3600.0 |
| $WINLIB2D$00000001 | A | XC1313 | _TCH_WINDOW | AA-WINDOW | 26250.0 | 9150.0 |
| $WINLIB2D$00000001 | A | C1313 | _TCH_WINDOW | AA-WINDOW | 33750.0 | 9150.0 |
| $WINLIB2D$00000001 | A | C1313 | _TCH_WINDOW | AA-WINDOW | 41250.0 | 9150.0 |
| $WINLIB2D$00000001 | A | XC1313 | _TCH_WINDOW | AA-WINDOW | 48000.0 | 9150.0 |
| $WINLIB2D$00000001 | A | C1313 | _TCH_WINDOW | AA-WINDOW | 54750.0 | 9150.0 |
| $DorLib2D$00000002 | A | MLC2447 | _TCH_WINDOW | AA-WINDOW | 63000.0 | 5700.0 |
| $DorLib2D$00000002 | A | MLC2447 | _TCH_WINDOW | AA-WINDOW | 73800.0 | 5700.0 |
| $DorLib2D$00000002 | A | MLC2442 | _TCH_WINDOW | AA-WINDOW | 102500.0 | 9150.0 |

**填充（29）：**{('SOLID', 1.0, '建-填充'): 8, ('ANSI33', 20.0, '建-平-墙'): 1, ('多孔材料', 100.0, 'PUB_HATCH'): 2, ('多孔材料', 75.0, 'PUB_HATCH'): 17, ('SOLID', 1.0, 'AA-DIM_SYMB'): 1}

## 12 异常清单

1. 远置残留引用 40 个：地面 34 个、后立面 4 个、正立面 2 个。插入点在建筑 200m 以外，渲染取景自动忽略。处理：丢弃。
2. 屋面、地面、正立面缺 2 轴与 17 轴，后立面独有 1 至 18 全轴号。处理：按原样保留，三联验收以原图为准，prompt-schema 标注轴号不连续。
3. 后立面轴线 X 坐标带 0.1 与 0.3 小数偏移。处理：绘图取整数轴。
4. 地面 0 层 52 个多段线含 38 个红色直接色与 14 个 ByBlock。处理：按坐标核对后归入 S-钢_钢柱层。
5. 正立面 15 个 Spline 全部在 图层 1（残留图层名）。15 个全部闭合，坐标落在 X 53533 至 61510、Y 1846 至 3126（9 至 11 轴门廊开间）。处理：并入幕墙层。
6. 前后立面 A-WINDOW 与 AA-WINDOW 双套门窗层（23 个对 76 个）。处理：归并为 A-WIND，配色取 Yellow。
7. 17 个零实体图层（见 §3）。处理：丢弃。
8. 全库直接色文字 248 个（White 213 个，Color 40 35 个）。处理：归并时建独立文字图层保留配色，取消直接色。
9. 屋面当前样式 宋体残留（31 个 TEXT 实际全部用 ZYWK）。处理：template 统一当前样式为 ZYWK。
10. 地面 `$TwtSys$00000546` 10 个嵌套引用（天正内部块）。处理：丢弃。

## 13 Phase 1 输入建议

保留：`_TCH_ARCH&&150` 全参数；ZYWK、`_TCH_AXIS`、`_TCH_WINDOW` 三个样式；CENTER、DOTE、TG_Y 三个线型；`_AXISO`、`_ArchTick`、`_FZH`、门窗 4 块、雨水斗、室外机六类块；整数轴网；§10 标高值；白字做法与橙字房名配色（转图层色实现）。

丢弃：17 个空图层；40 个远置引用；10 个嵌套 `$TwtSys`；DASH 定义；`_TCH_LABEL`、宋体、TG_LINETYPE 三个零引用样式；HD2008（只有 1 个空属性引用，按零引用处理）；图层 1（15 个 Spline 并入幕墙层）。

重画：6291 个 LinePat 引用改 Hatch 表达（见 §8.1）。

## 附录 A MCP 验证记录

本附录全部命令经过 MCP（`tools.cadcraft.*`，经仓库根 `opencode.json` 接入），非 CLI。A.3 的写操作只触碰 `.tmp/write-test.dxf` 副本。

### A.1 读链路（6 图 open 加 inspect，与 CLI 计数核对）

调用：`open({path})` 返回 entities；`inspect_drawing({})` 返回 entityCount 与 skipped。

- 山墙2.dxf：open 78，inspect 78，CLI 78，一致，skipped 0
- 山墙1.dxf：open 100，inspect 100，CLI 100，一致，skipped 0
- 功能车间-屋面.dxf：open 198，inspect 198，CLI 198，一致，skipped 0
- 功能车间-后立面图.dxf：open 436，inspect 436，CLI 436，一致，skipped 0
- 功能车间-正立面图.dxf：open 460，inspect 460，CLI 460，一致，skipped 0
- 功能车间-地面.dxf：open 7020，inspect 7020，CLI 7020，一致，skipped 0

skipped 全为 `{"count":0,"sections":{}}`。MCP 会话在多次调用之间保持（inspect 读到上一次 open 的图）。

### A.2 查询与渲染抽查（山墙2）

`query_entities({limit:3})` 返回 count 78，首个实体为 Hatch（ANSI33，建-填充层）。`find_text({limit:10})` 返回 count 25，含轴立面图、1:150、预辊涂氟碳漆、`_AXISO` 属性 A 与 C。`render({path:".tmp/mcp-render-check.png",background:"white"})` 成功，返回图片内联显示：白底，7 号色呈黑色，中文字清晰。

### A.3 副本写入验证（.tmp/write-test.dxf，山墙2 副本）

1. `open({path:".tmp/write-test.dxf"})` 返回 `{"entities":78,"index":2,"saved_view":true,"warnings":[]}`。
2. `inspect_drawing({})`：entityCount 78，Line 26。
3. `execute({command:"line",params:{points:[[0,0],[1000,0]]}})` 返回 `{"handles":["1AE"]}`。
4. `inspect_drawing({})`：entityCount 79，Line 27。`query_entities({type:"Line",limit:100})` 命中 1AE：直线 (0,0) 至 (1000,0)，CDCC_Frame 层。
5. `execute({command:"erase",params:{handles:["1AE"]}})` 返回 `{"erased":1}`。`inspect_drawing({})`：entityCount 78，Line 26。
6. `save({path:".tmp/write-test-out.dxf"})` 返回 `{"binary":false,"bytes":332546,"portableFonts":false,"version":"2010"}`。
7. `cadcraft-cli info .tmp/write-test-out.dxf`：78 个实体，skipped 0，readNotes 空，counts 与原件一致。

### A.4 inputs/ 完整性

写入验证前后 `sha256sum -c` 6 行全 OK：

- 60434490e2d9a7881bca4b36059a72dd294d9c4cd13f5b4e4e20b07f6b99aba4 功能车间-后立面图.dxf
- cd20993f32d21d673cc6348a04a38465e5a9eb0904d458d6bc6690e3ec117317 功能车间-地面.dxf
- af474326a27593ae65382dd3426fa734fba4f48ed862170ec8b7fea45b468c25 功能车间-屋面.dxf
- ce43e3bba19ffc8f655e1b7e18bc18bd11d7ddf6d1e1bbf010b25ea5c98ab7d2 功能车间-正立面图.dxf
- cb15c771dd587fcdd155096c74419a6120e029aa9330d1c709bc94921c375be6 山墙1.dxf
- 0347240222910f5dcfbce15786200e26f9d29c39aae9b85aacf0fbc19f6efbe1 山墙2.dxf

### A.5 mcp_config.json 与 opencode.json 的关系

仓库根 `opencode.json` 声明 `mcp.servers.cadcraft`（本地命令 `cadcraft-cli mcp`），是本仓库 OpenCode 会话的 MCP 来源。本附录 A.1 至 A.3 全部证据都经过这条链路。

插件内 `.agents/plugins/arch-drafter/mcp_config.json` 声明 `mcpServers.cadcraft`（同一命令），由 agy 插件装载器读取（`agy plugin validate --json` 显示 `components.mcpServers` 为 1），随插件分发给启用 arch-drafter 的会话。

两者内容一致，作用域不同：前者管本仓库开发会话，后者管插件消费者。agy 帮助文本未给出两者并存时的显式优先级，本报告不做断言。实测结论：两者并存时本会话 MCP 全程正常，validate --strict 通过。

## 附录 B 基准 PNG 清单

6 张全部由 `cadcraft-cli convert` 从 inputs/ 原件直渲，分辨率全部为 2400 像素宽、1600 像素高、RGBA：

| 文件 | 大小（字节） | 目检结论 |
|---|---|---|
| gable-elevation-2.png | 165042 | 中文清晰，标高与轴号正常 |
| gable-elevation-1.png | 185222 | 中文清晰，两侧标高对称正常 |
| roof-plan.png | 108206 | 中文清晰，坡度与轴号正常 |
| rear-elevation.png | 217669 | 中文清晰，轴号 18 至 1 镜像正常 |
| front-elevation.png | 248760 | 中文清晰，轴号 1 至 18 正常 |
| ground-floor-plan.png | 175519 | 中文清晰，保温填充条带正常 |

构图说明：屋面、正立面、后立面、地面 4 图细长构图是因为全幅面 extents 取景（建筑长 105.6m，深 9.6m）。基准语义保持全幅面，不裁剪。

灰三角结论：正立面 PNG 右侧灰色三角是图纸内容，不是渲染 artifact。对应填充 4B0（ANSI37 点图案，三角形区域，顶点 (90000,5935)、(90000,0)、(105300,0)，覆盖 15 至 18 轴开间）。全幅面缩小后密点呈现灰色。局部放大渲染（`.tmp/triangle-crop.png`，`--window=88000,-500,106500,6500`）确认三角边界与填充环路重合。

## 附录 C 复现命令

```bash
bash .tmp/01-dump.sh        # 全量 dump：info、countlist、style、dimstyle、blocks、qselect、drawing.inspect
python3 .tmp/02-analyze.py  # 聚合：.tmp/fragments.md（1026 行，分析工作底稿）
python3 .tmp/04-report.py   # 生成报告数据碎片：.tmp/rep-*.md
python3 .tmp/05-splice.py   # 占位拼接：生成本报告终稿
bash .tmp/03-render.sh      # 6 张基准 PNG
```

## 附录 D 插件校验证据

命令：`agy plugin validate .agents/plugins/arch-drafter --strict`（含 T5 四个占位 README 后重跑）。

```
Validating arch-drafter (.agents/plugins/arch-drafter/plugin.json)

  · plugin.json: no logo: the plugin shows a generic icon. Add "logo": "assets/logo.svg" (a .png, .svg, .jpg, .jpeg or .webp file inside the plugin)

  skills 0 · agents 0 · rules 0 · hooks 0 · mcpServers 1 · sidecars 0

✔ Validation passed
EXIT=0
```

