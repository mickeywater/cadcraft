# mapping-schema（arch-drafter AI 绘图规则手册）

- 模板：`assets/template.dxf`；机器版：`assets/mapping-schema.json`（字段一致，JSON 为准）。
- 依据：`benchmarks/workshop-annex/source-analysis.md`（Phase 0，929 行）+ Phase 1 抽取探针（merge-table.json、.tmp/ev 目检）。
- 版本：0.9.2（P3：标注族 _TCH_ARCH&&50/100/150/200＋引线族 _TCH_LEADER&&50/100/150/200（§5.2，scale 联动）＋标准图框块 A-FRAM-STD（§4）；
  残缺口：7 种真图案待用户投放（已裁决，见 benchmarks/workshop-annex/pat-source-survey.md §2），收齐后升 1.0；
  除所列外其余冻结）。单位：毫米（INSUNITS=0 沿用原图，数值即 mm；LTSCALE=100，LUNITS=2 小数，LUPREC=0）。

## 1 总则（MCP 绘图铁律）

1. 100% 实体落在 24 个标准英文图层（或 0/Defpoints 系统层）；零杂层、零未归属实体。
2. 全部 ByLayer，禁止直接色/直接线型（原图 357 个直接色已收敛为图层色；唯一例外：TG_Y 雨水管用实体线型覆盖，见 §6.4）。
3. 文字样式只用 ZYWK（正文统一当前样式）；轴号属性随 _AXISO 定义（HD2008，白字，落 A-ANNO-TEXT，见 §6.1 裁决，_TCH_AXIS 仅保真保留）；门窗编号用 _TCH_WINDOW 独立 TEXT；标注样式按 `drawing_scale` 取族内对应项（§5.2，默认当前 `_TCH_ARCH&&150`）。
4. 字高三档：525（正文/标高/说明）、750（房间名/图名）、1050（图题主字）；门窗编号 446.25（_TCH_WINDOW，见 §6.3/§6.6）。
5. 特殊码：`%%P` 渲染为 ±，`%%%` 渲染为 %（沿用原图写法）。
6. 轴号 2/17 缺号（屋面/地面/正立面无 2、17 轴，后立面镜像含全轴）：按原样绘制，不可脑补补齐。
7. 后立面轴线取整数轴（原图 0.1/0.3 小数偏移丢弃）；山墙 1/2 为 A-C 镜像视角。
8. 6291 个 LinePat 保温/波浪线引用一律改 Hatch 表达，禁止逐点插入图块。

## 2 标准图层总表（24 + 0/Defpoints = 26）

| 图层 | ACI | 线型 | 用途 |
|---|---|---|---|
| A-AXIS | 1 Red | CENTER | 轴网主线（通长网格线） |
| A-AXIS-NUM | 3 Green | Continuous | 轴号（_AXISO 气泡 + 网格到气泡的短线） |
| S-COLS | 4 Cyan | Continuous | 柱（钢柱/混凝土柱/_FZH 符号） |
| S-BEAM | 2 Yellow | Continuous | 钢梁（源图空，预留） |
| S-BRAC | 134 | Continuous | 柱间支撑（源图空，预留） |
| A-WALL | 4 Cyan | Continuous | 主墙/外墙（平面双线 + 立面墙身） |
| A-WALL-PART | 2 Yellow | Continuous | 轻质隔墙 |
| A-CURT | 140 | Continuous | 幕墙/竖挺/入口组合 |
| A-DOOR | 2 Yellow | Continuous | 门（图块 + 扇 + 平面洞口叉） |
| A-WIND | 2 Yellow | Continuous | 窗/百叶 + 1430 窗遮罩 |
| A-ROOF | 21 | Continuous | 屋面/屋脊 |
| A-ROOF-DRAIN | 4 Cyan | Continuous | 排水沟/雨水斗/落水管/溢流口 |
| A-SITE | 144 | Continuous | 散水/室外地坪/看线/台阶 |
| A-HATCH | 9 | Continuous | 通用填充 |
| A-INSL | 252 | Continuous | 保温构造（岩棉 Hatch 重画，图案待投放） |
| A-DETL | 3 Green | Continuous | 节点细部/辅助线 |
| A-EQPM | 7 White | Continuous | 暖通/消防设备（VRF 机组/垫座/管/留洞） |
| A-FIXT | 8 | Continuous | 洁具 |
| A-ANNO-DIMS | 3 Green | Continuous | 尺寸标注 |
| A-ANNO-ELEV | 7 White | Continuous | 标高数值（三角画在 SYMB） |
| A-ANNO-TEXT | 7 White | Continuous | 做法说明/图题/坡度/注释正文 |
| A-ANNO-ROOM | 40 | Continuous | 房间名与图名（橙色，§3 框架外新增） |
| A-ANNO-SYMB | 3 Green | Continuous | 引线/符号/门窗编号/标高三角/坡度块 |
| A-FRAM | 7 White | Continuous | 图框图签 |
| 0 | 7 White | Continuous | 系统层保留（块内继承部件在此） |
| Defpoints | 7 White | Continuous | 系统层保留（不可删） |

## 3 图层归并详表（76 旧图层 → 26）

`实体` 为 6 图合计（source-analysis §3，`+N` 为块定义内随块内容）。目标栏唯一状态：并入（全层归一）、拆（分流多处）、保留（定义不动）、丢弃（定义已删；内容去向见备注）。

| 旧图层 | 实体 | 目标 | 颜色变化 | 备注 |
|---|---:|---|---|---|
| 0 | 64 | 0（保留）+ EQPM/WALL/CURT/SITE | 按目标 | 拆：定义保留；52 垫座→EQPM，2 墙线→WALL，2 入口引用→CURT 插入，8 地坪线→SITE |
| A-CURTWALL-竖挺 | 3 | A-CURT | 13→140 | 正立面竖挺 |
| A-DIM_ELEV | 1 | A-ANNO-ELEV | Red→White | 后立面 1 线 |
| A-LINE | 2 | A-DETL | 171→Green | 前后立面各 1 条三折辅助线（入口区） |
| A-WINDOW | 23 | A-WIND | Yellow= | 后立面门窗（与 AA-WINDOW 合并） |
| A-百叶 | 1 | A-WIND | 253→Yellow | 后立面 ANSI32 百叶填充 |
| A-辅助线 | 1 | 丢弃 | — | 67YTGD 远置引用（-282k,86k） |
| A134-地面 | 1 | A-SITE | Magenta→144 | 正立面门廊地坪折线 |
| AA-AXIS | 168 | A-AXIS-NUM | Green= | 76 轴号引用 + 92 气泡连接短线 |
| AA-AXIS_TEXT | 0 | 丢弃 | — | 空壳（6 图全空） |
| AA-COLUMN | 8 | S-COLS | Cyan= | 8 个 _FZH 引用 |
| AA-DIM_IDEN | 0 | 丢弃 | — | 空壳 |
| AA-DIM_LEAD | 361 | A-ANNO-TEXT + A-ANNO-SYMB | White= / Green= | 拆：213 白字做法→TEXT，148 引线圈线→SYMB |
| AA-DIM_SYMB | 190 | A-ANNO-SYMB | Green= | 含 20 坡度三角（几何全表见 §6.4.3） |
| AA-DOTE | 1 | A-AXIS-NUM | 215→Green, DOTE→Cont | 山墙2 A 轴短线 |
| AA-PUB_DIM | 88 | A-ANNO-DIMS | Green= | 全部 88 个标注 |
| AA-WALL | 124 | A-WALL | Cyan= | 地面主墙双线 |
| AA-WINDOW | 76 | A-DOOR + A-WIND + A-CURT | Yellow= | 拆：10 门引用→DOOR，7 窗引用+58 线→WIND，1 竖挺→CURT |
| AA-WINDOW_TEXT | 3 | A-ANNO-SYMB | 150→Green | MQ2/MQ1/MD1824 |
| AA-散水 | 12 | A-SITE | Yellow→144 | 散水轮廓 |
| AA-文字 | 132 | ELEV + ROOM + TEXT + SYMB | 见备注 | 拆：39 标高→ELEV，35 橙字房名→ROOM，50 白字正文→TEXT，8 圈→SYMB |
| AA-洁具及厨具 | 68 | A-FIXT | 8= | 7 引用 + 61 线 |
| AD-AXIS-AXIS | 61 | A-AXIS | Red/CENTER= | 通长轴线 |
| CDCC_Frame | 26 | A-FRAM | White= | 并入：图框实体→FRAM；22 远置引用为垃圾随模型清空删除 |
| COLUMN | 38 | S-COLS | Yellow→Cyan | 柱边线 |
| DIM_LEAD | 2 | A-ANNO-SYMB | Green= | 2 个 r10 圈（Z=5000） |
| Defpoints | 0 | Defpoints | 保留 | 系统层不可删（报告 §13 误列丢弃） |
| EQUIP_灭火器 | 0 | 丢弃 | — | 空壳 |
| EQUIP_雨水斗 | 6 | A-ROOF-DRAIN | White→Cyan | 6 个雨水斗引用 |
| JC-A-CURTWALL | 1 | A-CURT | Cyan→140 | 1 多段线 |
| JC-A-CURTWALL-竖挺 | 12 | A-CURT | 13→140 | 竖挺引用 |
| JC-A-PUB_HATCH | 3715 | A-INSL | 252= | 岩棉板引用改 Hatch（间距 51.4mm） |
| JC-A-WALL | 2576 | A-WALL | 41→Cyan | 波浪线引用改 Hatch（间距 148mm） |
| JC-JC-A-CURTWALL-竖挺 | 3 | A-CURT | 13→140 | 双层嵌套竖挺引用 |
| JC-$_TCH_BOUNDARY | 0 | 丢弃 | 空层已删 | 模型 0 实体；竖挺块定义内 1 线随定义并入 A-CURT |
| JC-RF-A-WATER | 1 | A-ROOF-DRAIN | Green→Cyan | 屋面雨水线 |
| JC-02-A-暖留洞 | 6 | A-EQPM | 33→White | C 墙暖通留洞叉 |
| L-细线 | 2 | A-DETL | Cyan→Green | 2 个青色 SOLID 小板 |
| N-提建筑 | 0 | 丢弃 | — | 空壳（3 图） |
| PIPE-雨水 | 3 | A-ROOF-DRAIN | Cyan=, TG_Y 保留 | TG_Y 线型实体覆盖 |
| PUB_HATCH | 19+1 | A-HATCH + S-COLS | 8→9 / 8→Cyan | 拆：19 模型填充→HATCH；_FZH 定义内实心 1→COLS |
| S-钢_柱间支撑 | 0 | 丢弃 | 空层已删 | 无内容；S-BRAC 为新建预留层，继承 134 色 |
| S-钢_钢柱 | 38 | S-COLS | Cyan= | 38 柱多段线 |
| SE_ROOF_RIDG | 5 | A-ROOF | 251→21 | 5 个 ANSI32 屋脊填充 |
| STAIR | 1 | A-SITE | Yellow→144 | 后立面台阶线（100100→104901,Y=0） |
| VPIPE-消防 | 0 | 丢弃 | 空层已删 | 无内容（3 图全空）；语义由 A-EQPM 覆盖 |
| VPIPE-雨水 | 20 | A-ROOF-DRAIN | Cyan= | 含 Color222 直接色圆弧→图层色 |
| VRV-PIPE | 19 | A-EQPM | Red→White | 冷媒管短线 |
| WINDOW_TEXT | 0 | 丢弃 | — | 空壳 |
| ZDHJ | 2 | A-DETL | White= | 屋面 5 轴×C 轴 2 短线 |
| 图层 1 | 25 | A-CURT | White→140 | 正立面 10 线 + 15 闭合样条（门廊） |
| 建-填充 | 60 | A-HATCH | 9= | 通用填充主体 |
| 建-墙 | 48+4 | A-WALL + A-CURT | White/Cyan→对应 | 拆：44 立面墙线→WALL，地面 4 竖挺引用→CURT；另竖挺块定义内 4 线→CURT |
| 建-墙-轻质墙 | 51 | A-WALL-PART | Yellow= | 轻质隔墙 |
| 建-屋面 | 10 | A-ROOF | 21= | 屋面线 |
| 建-屋面-排水沟落水口 | 0 | 丢弃 | 空层已删 | 模型 0 实体；入口块定义内 2 线随定义并入 A-ROOF-DRAIN |
| 建-幕墙 | 52 | A-CURT | 140= | 幕墙主体 |
| 建-平-墙 | 2 | A-WALL | 30→Cyan | X=60000 墙带 + ANSI33 填充 |
| 建-平-看线 | 44 | A-SITE | 144= | 看线主体 |
| 建-文字 | 0 | 丢弃 | 空层已删 | 模型 0 实体；_AXISO 属性定义随定义并入 A-ANNO-TEXT（保白字） |
| 建-柱-平面-混凝土柱 | 3 | S-COLS | White→Cyan | 3 个 _FZH 引用 |
| 建-梁-剖立面-钢梁 | 0 | 丢弃 | 空层已删 | 模型 0 实体；入口块定义内 14 线随定义并入 S-BEAM |
| 建-梁-平面-钢梁 | 0 | 丢弃 | 空层已删 | 模型 0 实体；入口块定义内 1 线随定义并入 S-BEAM；S-BEAM 新建继承 Yellow |
| 建-洁具 | 20 | A-FIXT | 55→8 | 17 在楼内引用 + 2 线；sink2 远置引用丢弃 |
| 建-洞口 | 47 | A-ROOF-DRAIN + A-DOOR | 见备注 | 拆：后立面 22 溢流口圆→DRAIN；地面 9 洞口叉→DOOR；16 远置引用丢弃 |
| 建-窗 | 7 | A-WIND | 135→Yellow | 窗线 + 1 引用 |
| 建-符号 | 1 | A-ANNO-SYMB | 13→Green | r30 小圈 |
| 建-符号-门编号 | 0 | 丢弃 | — | 空壳 |
| 建-节点-1号笔 | 0 | 丢弃 | 空层已删 | 模型 0 实体；入口块定义内 1 线随定义并入 A-DETL |
| 建-节点-3号笔 | 6 | A-DETL | Green= | 细部线 |
| 建-节点-9号笔 | 3 | A-DETL | 9→Green | 细部线 |
| 建-设备 | 0 | 丢弃 | 空层已删 | 模型 0 实体；雨水斗块定义内 3 线随定义并入 A-ROOF-DRAIN |
| 建-轴线 | 8+1 | A-AXIS + A-WIND | Red/CENTER= / — | 拆：正立面 1 通长线→AXIS；后立面 7 窗遮罩＋窗块定义内 1 遮罩→WIND |
| 建-门扇 | 3+1 | A-DOOR | 32→Yellow | 并入：3 模型门扇线＋入口块定义内 1 线 |
| 暖-VRF室外机 | 19 | A-EQPM | White= | 19 台外机引用 |
| 洁具 | 0 | 丢弃 | 空层已删 | 模型 0 实体；洁具块定义内 73 线随定义并入 A-FIXT |

注：JC- 前缀为 Xref 残留（全称见 JSON），归并后彻底剔除。

## 4 图块手册（22 个：18 重命名 + 3 TCH 保留 + 1 P3 图框）

插入统一用 `insert {name, at, scale, rotation}`（门窗块无 attdef，不传 attribs，编号另见 §6.3；_AXISO 传 attribs:{A}；A-FRAM-STD 传 attribs:{PROJECT,TITLE,SCALE}）。记法：`[x,y]`＝scale 向量；`-` 前缀＝该轴镜像；`/`＝源内多值并列（按注选值）；`±`＝正负皆见；rotation 为度
（`按spec`＝照 prompt-schema v0.5.0 R8 实例 `rotation` 值插入，缺省 0）。`scale.x` 多为标称宽度（门 1000/1500/2400，窗 1300）。

| 图块 | 旧名 | 源引用 | 插入图层 | scale | rotation | 属性 A |
|---|---|---:|---|---|---|---|
| _AXISO | _AXISO | 76 | A-AXIS-NUM | [1200,1200] | 0 | 轴号（样式取定义 HD2008，白字落 A-ANNO-TEXT；attribs:{A} 传号） |
| _ArchTick | _ArchTick | 0 | — | — | — | 标注箭头，禁止手插 |
| _FZH | _FZH | 11 | S-COLS | [200,200] | 90 | 无（2 个 Y 拉伸至 500） |
| A-DOR-01 | $DorLib2D$00000001 | 5 | A-DOOR | [1000,-1000]/[1050,-1050] | 按spec | M1024 用 1000（2 个），无编号用 1050（3 个）；编号独立 TEXT |
| A-DOR-02 | $DorLib2D$00000002 | 5 | A-DOOR | [-1500,1500]/[2400,±2400] | 按spec | M1524/MLC2442/MLC2447 按注选值；编号独立 TEXT |
| A-FIXT-01 | $DorLib2D$00000228 | 7 | A-FIXT | [±600,-600] | 按spec | 空（X=16600 列 rot270 / X=20100 列 rot90，列内统一） |
| A-WIN-01 | $WINLIB2D$00000001 | 7 | A-WIND | [1300,-300] | 0 | C1313/XC1313 独立 TEXT |
| A-WIN-02 | $WINLIB2D$00000007 | 1 | A-WIND | [1300,200] | 180 | 空（17650,8900） |
| A-DRAIN-01 | $TwtSys$00000139（屋面） | 6 | A-ROOF-DRAIN | [1.5,±1.5] | 0 | 无（Ø281，±y 镜像） |
| A-VRF-01 | 一拖一外机1 | 19 | A-EQPM | [±1,1] | 按spec | 无（Y=9881.4 六台 rot180 / 9668.4 十三台 rot0，成对非均布） |
| A-FIXT-02 | $plan$00002878 | 4 | A-FIXT | [1,1] | 按spec(90) | 无（73 线最复杂洁具，4~6 轴卫生区） |
| A-FIXT-03 | $plan$00002826 | 2 | A-FIXT | [±1,±1] | 按spec | 无 |
| A-FIXT-04 | $lvtry$00000171 | 4 | A-FIXT | [0.8,0.8]/[-1,1] | 按spec | 无（[0.8,0.8] 两台 rot270，其余 rot180/等价网） |
| A-FIXT-05 | $lvtry$00000173 | 3 | A-FIXT | [1,1] | 0 | 无（Y=5580 一排） |
| A-FIXT-06 | $lvtry$00000191 | 1 | A-FIXT | [-1,1] | 按spec(90) | 无（18600,8500） |
| A-FIXT-07 | $lvtry$00000219 | 3 | A-FIXT | [1,1] | 按spec(270) | 无（X=18400 一列） |
| A-CUR-MULL-01 | JC-A$C3AC55402 | 13 | A-CURT | [-1,1] | 按spec | 无（含 65×335 遮罩；南侧 Y=-335 两端簇 5+6 取 rot180，(51550,2367.5) 取 270，(-321,-321) 取 135） |
| A-CUR-MULL-02 | JC-JC-A$C3AC55402 | 7 | A-CURT | [1,1] | 0 | 无（含 65×300 遮罩；独立几何非嵌套） |
| A-ENTRY-01 | 25222（后立面） | 2 | A-CURT | [1,1] | 0 | 无（100 线端部入口组合；7150/107150） |
| A-WIN-03 | A$C12CC1AC8（后立面） | 3 | A-WIND | [1,1] | 0 | 无（含 1300×1300 遮罩；门廊 Y=1100） |
| A-CUR-01 | A$C997b2d93（后立面） | 2 | A-CURT | [-1,1] | 0 | 无（65×4200 西端幕墙板，x 镜像） |
| A-FRAM-STD | —（P3 新建） | 0 | A-FRAM | [1,1] | 0 | PROJECT/TITLE/SCALE（ZYWK，750/1050/750；外框 126150×89100＋内框 1500 缩进；attribs 传值） |

丢弃图块（8）：$LinePat$岩棉板/波浪线（改 Hatch）、$TwtSys$00000546（嵌套）、11111/66D55C/67YTGD/POIDUCHC/sink2（远置）。

## 5 文字 / 标注 / 线型 / 填充

### 5.1 文字样式（7 个，当前 ZYWK）

| 样式 | 英文字体 | 中文字体 | 宽比 | 高度 | 用途 |
|---|---|---|---:|---:|---|
| ZYWK（当前） | tssdeng.shx | ZYWK-CHN | 0.7 | 0 | 正文 337/340（另 3 个为门窗编号 MQ2/MQ1/MD1824，用 _TCH_WINDOW） |
| ZYWK_T3 | ZYWK-ENG | ZYWK-CHN | 0.7 | 0 | 标注文字（DIMTXSTY） |
| _TCH_AXIS | COMPLEX | GBCBIG | 1.0 | 0 | 保真保留（模板内零引用；源插入值用它，新插入取 HD2008） |
| _TCH_WINDOW | SIMPLEX | GBCBIG | 1.0 | 3.5 | 门窗编号独立 TEXT（源 3 个 MQ2/MQ1/MD1824；固定高度沿用地面源） |
| Standard | gbenor.shx | gbcbig.shx | 1.0 | 0 | 缺省（正文零引用） |
| HD2008 | XD-HZS | XD-HZTXT | 0.7 | 0 | 现行轴号样式（_AXISO 定义驱动，新插入即用，落白字层） |
| TG_LINETYPE | @ISOCP | @HZTXT | 0.75 | 3.0 | 保留（purge 拒绝，引用者未定位，排除矩阵见验证记录附录 B） |

Linux 无头渲染：Noto CJK 回退链命中，中文无乱码（Phase 0 已验，无需 CADCRAFT_FONTFALLBACK）。

### 5.2 标注样式族（P3，当前 _TCH_ARCH&&150）

| 样式 | 箭头 | 字高 | 界线延伸/偏移 | 字隙 | 用途 |
|---|---|---:|---:|---:|---|
| _TCH_ARCH&&50 | 50 | 175 | 125 / 150 | 50 | 1:50 尺寸标注（_ArchTick，ZYWK_T3，fit=3） |
| _TCH_ARCH&&100 | 100 | 350 | 250 / 300 | 100 | 1:100 尺寸标注 |
| _TCH_ARCH&&150 | 150 | 525 | 375 / 450 | 150 | 1:150 尺寸标注（源样式，69/69 参数与正立面源一致） |
| _TCH_ARCH&&200 | 200 | 700 | 500 / 600 | 200 | 1:200 尺寸标注 |
| _TCH_LEADER&&50 | 167 | 175 | 125 / 150 | 50 | 1:50 引线（箭头 167=500×50/150，DIMLDRBLK 空） |
| _TCH_LEADER&&100 | 333 | 350 | 250 / 300 | 100 | 1:100 引线（箭头 333） |
| _TCH_LEADER&&150 | 500 | 525 | 375 / 450 | 150 | 1:150 引线（箭头 500，Memory §3.3） |
| _TCH_LEADER&&200 | 667 | 700 | 500 / 600 | 200 | 1:200 引线（箭头 667） |

换算：尺寸 `arrow=denom，text=525×denom/150，extE=375×f，extO=450×f，gap=150×f`；引线 `arrow=500×denom/150` 取整。
用法：画尺寸前 `dimstyle.current {name: _TCH_ARCH&&<denom>}`（`<denom>` 取 `drawing_scale` 分母）；画引线前切 `_TCH_LEADER&&<denom>`（或等价 `dimstyle.overrides {DIMASZ: arrow, DIMLDRBLK: ""}`，画完 `clear` 复位，见 Memory §3.3）。
全部 88 个源标注皆 aligned 型。STANDARD 保留零引用。

### 5.3 线型（LTSCALE=100）

| 线型 | 定义 | 用途 |
|---|---|---|
| Continuous | 实线 | 缺省 |
| CENTER | 1.25,-0.25,0.25,-0.25 | A-AXIS 轴线 |
| DOTE | 2.0,-0.2,0.02,-0.2 | 保留已加载（源 1 线已收敛） |
| TG_Y | 2.0,-0.3,0.0（嵌 Y 字） | A-ROOF-DRAIN 雨水管实体覆盖 |
| DASH | 0.25,-0.1 | 保留（purge 拒绝，引用者未定位，排除矩阵见验证记录附录 B；TASK §3 亦列保留） |

引擎线型名单另含 ByBlock/ByLayer 两个伪项（合计 7 项，见 §8）。

### 5.4 填充图案（源图实测，按需取用）

ANSI37（scale 25，立面密点）/ ANSI33（20/120/200）/ ANSI32（20 屋脊/百叶）/ SOLID / LINE（20）/ MUDST（50）/
碎沙（20）/ 纤维材料（50）/ 多孔材料（75/100，PUB 区）/ 能通行的沼泽地（97.5）。
注意（0.9.0 待投放声明，Phase 4 修订）：7 种真图案待投放——5 种源命名（MUDST/碎沙/纤维材料/
多孔材料/能通行的沼泽地，非引擎内置）+ 2 种 LinePat 转制（岩棉板→`ARCH_INSL`、波浪线→`ARCH_WAVE`）。
A-INSL 保温图案未定稿（Phase 1 验证卡曾暂用 ANSI32 s100 验层色，系历史做法；生产图禁占位，
见下）；波浪线 Hatch（A-WALL，间距 148mm）图案亦待投放。合法来源穷尽无果
（见 pat-source-survey.md），严禁逆向编造。
投放接口（已写死）：文件 `assets/patterns/arch-drafter.pat`（单文件多图案，源名原样保留）；
加载 `hatch {patternFile, pattern, scale}` 或 `hatch.patterns {file}` 预加载（机制已实测）；
scale 取本节源实测值（多孔 75/100、碎沙 20、纤维 50、MUDST 50、沼泽 97.5；岩棉/波浪按间距
51.4/148 折算，投放验收时定）；验证口径 R4（1000 框线数差 ≤2）。
缺图案时生产画法：只画精确边界（多段线闭合环，落对应图层），不套用任何近似图案
（错图案≈编造，总管裁决 T8）；运行记录逐项声明待投放；投放后按边界画 hatch +
真图案，复验 R4。真图案到位前 R4①②皆不判通过（无 hatch 无包络，如实挂起）；
投放验收入库 7 项标准见 pat-source-survey.md §3，Phase 5 三联以真图案复验为准。

## 6 MCP 标准画法（按构件）

前置：`open template.dxf`；画后必 `inspect_drawing` + `render` 目检；命令 id 以 `list_commands` 为准。

### 6.1 轴网（先算表，再画线）

1. A-AXIS（Red/CENTER）：通长网格线。`line {points}` 整轴绘制，X 轴取整数坐标（附录 A）。
2. A-AXIS-NUM（Green）：气泡连接线（网格线到气泡边全长，非 600：屋面/地面/正后立面数字轴 3489.5、
   字母轴 2723.7、山墙见 SUP-AXIS），同层插入 `_AXISO {at, scale:[1200,1200], attribs:{A:"号"}}`。
   气泡 Ø1200；各图气泡中心见验收 prompt SUP-AXIS 表（后立面按镜像公式，7 轴 y-5712.7 系源 quirks 原样）。
   裁决（唯一口径）：新插入轴号样式取定义 HD2008、字高 840（0.7×1200）、落 A-ANNO-TEXT 白字（验证卡实测，渲染清晰，直接采用）。
   源文件插入值样式 _TCH_AXIS 仅保真保留（模板内零引用），新图不传 _TCH_AXIS。
3. 立面 Y 向轴线同样画在 A-AXIS：正立面 Y=-150/0/5300，后立面 Y=0/5300（后立面 -150 缺失见附录 A）。
   后立面轴号镜像公式：rear_x(N) = 105000 − plan_x(N)（+2@100000/17@5000）；内容 x 按 SUP 表 verbatim，不镜像。
4. 无号轴分段：地面 X18500（y2799–9000）、X60000（y4300–9000）、Y4500（x0–7500 与 97500–105000 两段）按 SUP-AXIS 跨度绘制；其余通长。

### 6.2 墙与保温（A-WALL / A-INSL）

1. A-WALL：平面墙双线（Cyan），按验收 prompt SUP-WALLS 分段线表逐段绘制（含洞口断开、伸缩缝错台，
   不得通长连线）；立面墙身线同层（源白色收敛为 Cyan），按 SUP-ELEV 表。
2. A-INSL（252）：岩棉 Hatch。起点＝墙段首笔起点（墙线第一点），方向＝墙走向，间距 51.4mm（X 众数 51.3~51.6）；
   波浪线 Hatch（间距 148mm，众数 147.7~150.0）画在 A-WALL。图案名 `ARCH_INSL`/`ARCH_WAVE`，
   真图案待投放（§5.4 接口；缺图案规则见 arch-draw SKILL），投放前只画精确边界（§5.4）。
   禁止插入 $LinePat$（已删）。多段线边界 + `hatch {handles, pattern, scale}` 表达。
   保温/波浪边界走向以 SUP-WALLS 墙线为准（含缝错台处转折）。
3. 轻质隔墙 A-WALL-PART（Yellow）按 SUP-WALLS 分段单线；隔墙端头/洞口封口短线（COLUMN 38 源型）按 SUP-COLS-CAP 逐条画在 S-COLS。

### 6.3 门窗幕墙（A-DOOR / A-WIND / A-CURT）

1. 门窗一律插块：A-DOR-01/02 → A-DOOR，A-WIN-01/02/03 → A-WIND；插入点居洞口中心、墙中线（源窗中线 Y=9150 即 C 墙中）。
   插入旋转按 spec `rotation`（R8，缺省 0；门/洁具/幕墙/VRF 源多为 90/180/270，严禁归零）。
   编号用 h446.25 _TCH_WINDOW 独立 TEXT 画在 A-ANNO-SYMB（块内无 attdef，insert attribs 报 unknownTags，验证卡实测），
   居中置于洞口上方；统一间距 offset_mm=390（Phase 4 定：源 3 处编号基线距被标物近边实测 390.1/388.5/388.5，
   众数 390；定义为编号基线至洞口上沿的垂直间距。源 3 处皆为线画洞口/幕墙、非块洞口，
   块洞口适用待 Phase 5 三联确认），
   scale.x 取标称宽度（DOR-01: M1024→1000，无编号→1050；DOR-02: M1524→1500，MLC→2400；WIN-01→1300），镜像用负值。
   不编号：`wall_ref: FACADE` 实例、无 mark 实例（NONE_1/NONE_W1 空属性源型）；MQ1/MQ2/MD1824 按 SUP-TAG 画独立 TEXT。
2. 平面门洞：源门洞仅墙体断开、无 150 叉线（§6.3 旧叉线规则作废删除）；门扇线同层 A-DOOR（源 1 条，见 SUP 表）。
3. 幕墙竖挺 A-CUR-MULL-01（南侧 Y=-335 两端簇 5+6，rotation 180，scale [-1,1]）/02（缝柱，rot0）→ A-CURT（C140）；
   面板 A-CUR-01（65×4200 竖板，取 x 镜像）、图层 1 样条（门廊不规则沿）同层。
4. 端部入口 A-ENTRY-01 插在 A-CURT，插入点取端轴基点（西端 7150/东端 107150，Y=0；定义内容偏西 1800~7500，源引用在 0 层，归并后统一）。
5. 窗遮罩：1430×1430 Wipeout 居中盖窗，A-WIND（源 7 个实测 Y1035~2465，后立面；地面图无遮罩）。
6. 立面门窗线套（后立面 7 窗：外框 1300×1300 y1100–2400 ＋内框 1200×1200 ＋ V 棂 ＋ 1430 遮罩框；
   前立面端部幕墙 1500 网格：65 宽竖挺三线通高 ＋ y2000/4000 横档三线；门廊样条 15 闭合）按 SUP-ELEV 表逐项绘制。

### 6.4 屋面排水（A-ROOF / A-ROOF-DRAIN）

1. 屋面轮廓/屋脊 A-ROOF（21）；屋脊 ANSI32 Hatch 同层。
2. 雨水斗 A-DRAIN-01（scale 1.5，Ø281：r93.75 圆＋±18.75/±91.86 立管线，均×1.5）→ A-ROOF-DRAIN；雨水圈 r112.5 同层
   （RD6 取 3/4 弧：135°→45° 逆时针，见 SUP-DRAIN）；雨水立管 TG_Y 短线仅地面图 3 处（x6750/45300/98250，见 SUP-RAIN-G），
   屋面无立管线；溢流口 r75 圆同层（后立面基部 22 处，spec 实测坐标）。雨水斗 6 处源位不规则（(7150/37200/82850/97850,8750)＋(52100/74375,4500)），位置表由 Phase 2 prompt-schema 给。
   排水沟画法（L1 闭环，Phase 4 源双处实测）：沟＝500mm 宽带，中心线＝雨水斗连线，落 A-ROOF-DRAIN
   （源沟线误置看线层，归并后正位）。檐沟：内侧新建线＋外侧借墙线为界
   （北沟 y8500 新建线＋y9000 墙线，斗 y8750 居中）；内天沟：双侧新建线为界
   （中区 y4250/y4750 双线，斗 y4500 居中）。屋面 Hatch 止于沟边线，不压沟带。
   沟段按 spec from_mm/to_mm 逐段画 `line`（直线沟；异形沟待 schema 扩展），多段沟拆多条目，
   遇伸缩缝/分区缝不断自连。斗沿墙向越出沟段 → 停并挂审（build_anchor.py A4 同口径）。
   spec 表达：檐沟 `along: south/north/east/west`（中心线＝墙基线 ± 宽/2）；内天沟 `along: center` ＋ `center_mm`
   （R7，中心线直接给定，双侧新建线为界，本版仅 X 向）。
   源异物：北沟 (6750/45300/98250,8750) 3 处 r112.5 无斗圆（用途不明，不复刻，Phase 5 若三联差异再议）。
   屋面构造条带（中区南沼泽地带 y-300–900 含 15 分格线、中区北纤维带 63150–73650×9000–9300）按 SUP-ROOF-STRIP 表绘制（降级画边界）。
3. 坡度文字（0.5%%%/5%%%）→ A-ANNO-TEXT 白字 525；坡度三角 SOLID → A-ANNO-SYMB。三角几何（源 20 例全量实测）：
   直角三角：竖坡 60×450（屋面 9＋地面图外 1）、横坡 450×60（10）；5% 配竖三角，0.5% 配横三角，1:1 配坡度字。
   朝向：竖 7 右下＋2 右上（右上二例字在三角上方）；横 5 右下＋5 左下（沿带交错镜像）；直角端朝字侧。
   定位：竖：三角左缘＝字插入点 X+97~98，底边＝字基线+1275（字在上二例：顶边＝基线-757）；
   横：三角顶边＝字基线-97，X 随坡段交错（± 不一，缺统一量，由 Phase 2 排水表定）。
   地面 1 例在 (69000,-2765~-2315) 图外注记区（竖 60×450，直角右上，无配对字，个例）。全表如下：

   | # | 三角 bbox（X/Y） | 朝向 | 坡度字 | 字位 |
   |---|---|---|---|---|
   | 1 | 78785..78845/4356..4806 | 右下 | 5% | (78687,3081) |
   | 2 | 10797..10857/4356..4806 | 右下 | 5% | (10700,3081) |
   | 3 | 26200..26260/4356..4806 | 右下 | 5% | (26103,3081) |
   | 4 | 41227..41287/4356..4806 | 右下 | 5% | (41130,3081) |
   | 5 | 93072..93132/4356..4806 | 右下 | 5% | (92975,3081) |
   | 6 | 59152..59212/2722..3172 | 右下 | 5% | (59055,1447) |
   | 7 | 70129..70189/2722..3172 | 右下 | 5% | (70032,1447) |
   | 8 | 59152..59212/5829..6279 | 右上 | 5% | (59055,7036)字在上 |
   | 9 | 70129..70189/5829..6279 | 右上 | 5% | (70032,7036)字在上 |
   | 10 | 9829..10279/8758..8818 | 右下 | 0.5% | (10629,8915) |
   | 11 | 3956..4406/8758..8818 | 左下 | 0.5% | (2682,8915) |
   | 12 | 40729..41179/8781..8841 | 右下 | 0.5% | (41529,8938) |
   | 13 | 34856..35306/8781..8841 | 左下 | 0.5% | (33582,8938) |
   | 14 | 54594..55044/4507..4567 | 右下 | 0.5% | (55393,4664) |
   | 15 | 71556..72006/4507..4567 | 左下 | 0.5% | (70282,4664) |
   | 16 | 85729..86179/8781..8841 | 右下 | 0.5% | (86529,8938) |
   | 17 | 79856..80306/8781..8841 | 左下 | 0.5% | (78582,8938) |
   | 18 | 101089..101539/8781..8841 | 右下 | 0.5% | (101889,8938) |
   | 19 | 95216..95666/8781..8841 | 左下 | 0.5% | (93942,8938) |

### 6.5 结构设备洁具（S-* / A-EQPM / A-FIXT）

1. 柱：钢柱包络矩形（200×250 标准 / 250×250 缝柱 / 194×150 山墙中柱横置，源工字细部亚像素取包络）按 SUP-COLS 表
   逐个画矩形 → S-COLS；构造柱 _FZH（spec columns 11 台，scale 200, rotation 90 统一，FZ3/FZ9 按 SUP-COLS 取 [200,500]）→ S-COLS；
   梁/支撑按需 → S-BEAM/S-BRAC。
2. VRF 外机 A-VRF-01 → A-EQPM（White），插入 rotation 按 spec（北排 180），垫座 200×650 矩形同层每台 2 个
   （机-local x−300/+320，经插入 net 变换；net-sx>0 取 (−300,+320)、<0 取 (−320,+300)，y9450），冷媒管/留洞叉同层。
   冷媒管 19 条按 spec 起止 verbatim；3 穿墙套管 X 矩（150×400 @24600/28150/29600）按 SUP-SLEEVE 表。
3. 洁具 A-FIXT-01~07 → A-FIXT（8），插入 rotation 按 spec（R8）；隔断线 61 条按 SUP-FIXT-LINES 表；台盆/管井框线同表。

### 6.6 标注注释（A-ANNO-*）

1. 尺寸：A-ANNO-DIMS（Green），`dimlinear` aligned，样式按 `drawing_scale` 取族内对应项（§5.2，画前 `dimstyle.current` 切换；斜线 _ArchTick 自动）。
   标注链按 SUP-DIMS 表逐条（def 点对＋dim 线位，88 条：山墙 8/12、后立面 42、正立面 26，屋面/地面 0）。
2. 标高：数值白字 525 → A-ANNO-ELEV（位置按 SUP-ANNO 表），三角符号线 → A-ANNO-SYMB（Green，同表）。
3. 做法说明白字 525 → A-ANNO-TEXT，引线/圈 → A-ANNO-SYMB。内容须与 SUP-ANNO 表逐字齐全；
   引线布局允许合理偏差（圈数一致、无压线、无重叠为合格，不要求逐点复刻）。
   图题栏：中文主字 1050（轴立面图）＋比例编号 750（1:150）；起止轴号注记按源尺寸（1 取 559.29、18 取 414.51，
   前后立面皆有；Phase 4 的 750 约定值作废）＋位置按 SUP-ANNO 表 verbatim。
4. 房间名/图名橙字 → A-ANNO-ROOM（Color 40，750/525），位置按 SUP-ROOM 表；门窗编号 → A-ANNO-SYMB（Green 收敛）。
5. 图框图签 → A-FRAM（`insert A-FRAM-STD {attribs:{PROJECT,TITLE,SCALE}}`，P3 标准块，外框 126150×89100，§4）；室外地坪线（宽 100 多段线，立面 Y=-150 通长）/散水/看线/台阶 → A-SITE（144）。
   散水线＋门廊坡道口＋台阶按 SUP-SITE 表 verbatim；各图 Y 偏移按 SUP-OFFSET 表
   （山墙2 −25760.4、山墙1 ＋200、正/后立面 0、平面 0）。

## 6.8 实例补充几何执行总纲（SUP 表，验收 prompt 载体）

SUP 表（`benchmarks/workshop-annex/acceptance-prompt.md` §B.4）是实例专属几何/注记数据的唯一载体，
与 anchor 表同等效力、互补分工：anchor 表给规格驱动坐标（轴网/标高/洞口/沟），SUP 表给实例实测坐标
（墙体分段/房名注记/线窗/条带/坡道/散水/标注链/样条/三角圈/块表）。执行规则：

1. 每行必含图层（标准 24 层内，零杂层）、几何（点/线/矩/圆/弧/样条控制点/hatch 边界环）、样式（字高/线宽/图案）。
2. hatch 缺真图案时只画精确边界（§5.4 口径）；真图案（ANSI 系/SOLID/LINE）直接画。
3. SUP 行须逐行打勾：生成数 == 表行数；inspect 图层归属 100%（P-COUNT 同口径）。
4. SUP 数据冲突 anchor/spec 时停手挂卡（同三者冲突规则）。

## 7 与 source-analysis 的差异（7 项，已取证）

- C1 报告 §12.4（0 层 52 线→钢柱层）误：52 条全是 VRF 区 200×650 垫座（坐标 + render 目检）→ A-EQPM，且红/ByBlock 重影去重。
- C2 报告 §8.2/§12.1 漏计 sink2（17415,-246314，246m 外）→ 远置引用实为 41 个，sink2 块丢弃。
- C3 AA-文字 132 = 124 文本（39 标高 + 35 房名 + 50 正文）+ 8 圈。
- C4 报告 §13 丢弃项撤销 3 项：HD2008 为现行轴号样式（_AXISO 定义驱动，§6.1 裁决）；TG_LINETYPE 与 DASH purge 拒绝且引用者未定位（排除矩阵见验证记录附录 B，其中 TG_Y 配字假说已证伪），保留。
- C5 Defpoints 为 CAD 系统层不可删，保留（报告 §13 误列）。
- C6 后立面建-轴线 7 个 Wipeout 是窗遮罩（1430 方，Y1035~2465），非轴号遮罩 → A-WIND。
- C7 新增 A-ANNO-ROOM（Color 40）承载橙字房名（TASK §3 框架 23 层 → 模板 24 层，依报告 §12.8 独立文字图层）。

## 8 模板元数据与验证

- 实体 0，skipped 0，readNotes 空；图层 26（24 标准 + 0/Defpoints）；图块 22（21＋A-FRAM-STD）；样式 7（ZYWK 当前；HD2008 现行轴号，_TCH_AXIS 保真）；标注 9（STANDARD＋4 ARCH＋4 LEADER，§5.2）；线型 5（+ ByBlock/ByLayer 伪项，引擎名单 7）；布局 `布局1`。版本 0.9.2（缺口：7 真图案待投放；见验证记录 L1-L5 与 §9）。
- 当前：图层 0，样式 ZYWK，标注 _TCH_ARCH&&150。地坪宽线 100、气泡 scale 1200、遮罩 1430 均源值。
- 验证：`cadcraft-cli info assets/template.dxf`（零跳过零警告）+ `audit {}` 0 错 + 块内图层普查 22/22 干净。

## 附录 A 轴网坐标（整数轴，mm）

数字轴 X：1=0，3=7500，4=15000，5=22500，6=30000，7=37500，8=45000，9=50550，10=52250，11=62700，12=73500，
13=75600，14=82500，15=90000，16=97500，18=105000（无 2/17 轴；后立面镜像含 2=100000/17=5000）。
字母轴 Y：A=0，B=2400，C=9000。墙体 Y：-300~9300。
无号附加轴：只画 A-AXIS 通线，不插气泡不编号。X=51150/51650/74100/75000（屋面/正立面），地面另加 X=18500/60000/Y=4500（X=60000 与 200 宽墙带重合；地面三条按 SUP-AXIS 分段绘制）。
立面 Y 向轴线：Y=-150/0/5300（正立面），Y=0/5300（后立面）。后立面缺 -150 轴线但地坪宽线存在（0 层宽 100 线），疑似源疏漏，按源绘制不补，Phase 5 三联核对。
后立面轴号镜像公式：rear_x(N) = 105000 − plan_x(N)（2→100000/17→5000 系镜像假想位）；内容 x 按 SUP 表 verbatim，不镜像。
山墙：A/C 在 X=0/9000（山墙2）与 X=9000/0（山墙1，镜像）。

## 9 变更记录

- 0.9.0（Phase 1）：初版；缺口 L1–L3（见 benchmarks/workshop-annex/validation-record.md）。
- 0.9.0 + Phase 4（本版，未升 1.0）：排水沟画法定稿（§6.4：双线 500 宽带 + 斗居中心线，
  源中区内沟 y4250/y4750 与北檐沟 y8500/y9000 双处实测）；门窗编号统一间距 390
  （§6.3：源 3 处基线 gap 390.1/388.5/388.5 众数）；图题起止轴号字高 750 约定值待哥确认
  （§6.6）；真图案名补 `ARCH_INSL`/`ARCH_WAVE` + `.pat` 投放接口写死（§5.4，
  穷尽记录见 pat-source-survey.md）。残缺口：7 种真图案待用户投放（已裁决，见 pat-source-survey.md §2），收齐后升 1.0。
- 0.9.0 + Phase 4 品味返工（T8）：缺图案生产口径改为只画精确边界（禁占位图案，
  错图案≈编造）；R4①②真图案到位前皆不判通过。
- 0.9.1（Phase 5 源实测回修，未升 1.0：.pat 缺口依旧）：实例 rotation 插入（R8，§4 表＋§6.3/§6.5）；
  内天沟 center 表达（R7，§6.4）；气泡连线全长规则（§6.1，旧 600 作废）；墙体分段 verbatim（§6.2）；
  平面门洞叉删除（源无此物）；VRF 垫座 local 规则（§6.5）；起止轴号注记源尺寸 559.29/414.51
  （§6.6，750 约定作废）；新增 §6.8 SUP 执行总纲；后立面镜像公式（§6.1＋附录 A）。
- 0.9.2（P3，未升 1.0：.pat 缺口依旧）：标注族 _TCH_ARCH&&50/100/150/200＋引线族 _TCH_LEADER&&50/100/150/200（§5.2，scale 联动换算）；
  标准图框块 A-FRAM-STD（§4，外框＋PROJECT/TITLE/SCALE）；§1.3/§6.6 改按 scale 取族内项。
