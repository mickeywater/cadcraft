# Phase 1 验证卡核验记录（MCP 绘制 + render 目检）

- 卡片：`validation-card.dxf`（93 实体，全经 CADCraft MCP 在 template 副本上绘制，chunks A/B/C 三段落盘）
- 渲染：`validation-card.png`（MCP render 白底全幅）+ `validation-crop-C1~C4.png`（窗口细检，窗口见附录 D）+ `validation-crop-warm.png`（近景：DOTE/TG_Y 点划）
- 模板零污染：绘制前后 `assets/template.dxf` SHA256 均为 `a423255b…024529`（卡片只画在副本上）
- 卡片自检：`info` 93 实体 / skipped 0 / readNotes 空；图层分布 24/24 标准层全覆盖、0/Defpoints 零实体
- 口径声明：本记录“通过”＝卡片条件下的分项验证；0.9.0 缺口与已知局限见 L1-L5；不宣称 TASK“均准确生效”在全条件成立。
- 决策口径：纠偏 C1-C7（7 项，见 mapping-schema §7）＋ 验证发现 D1-D7（7 项，本记录）＝ 14 项有据决策（distinct 计数，D5 旧条目与 D6 首项复述已去重）。

## checklist（对照 TASK Phase 1 退出门禁，分项口径）

| 项 | 结果 | 证据 |
|---|---|---|
| 24 图层颜色 | 通过 | 全幅渲染 24 色齐现（红/绿/青/黄/C134/C140/C21/144/9/252/40/8 等） |
| 线型 CENTER | 通过 | R01 红轴线通长点划（LTSCALE 100 生效） |
| 线型 TG_Y/DASH | 通过 | R12 青色雨水线 / R24 虚线全卡可辨（实体覆盖，颜色仍 ByLayer） |
| 线型 DOTE | 近景通过 | 圆点 2mm 在全卡比例下不可见；warm 近景已验点状，见 D6 |
| 中文字体 ZYWK | 通过 | C1 标题、C3 做法/图题/坡度清晰无乱码（Noto CJK 回退） |
| 标注斜线 | 通过 | C3 7500 绿标注两端 _ArchTick 斜线 + 白字 525 |
| 轴号 | 通过 | C1 绿圈 + 黑“5”（白字在白底渲染为黑）；样式 HD2008（定义驱动），落 A-ANNO-TEXT |
| 图块 21/21 | 通过 | 20 插入 + _ArchTick 经标注样式生效；ENTRY-01 百线入口组合色彩正确 |
| 门窗编号 | 图形通过 | M1024/C1313/MQ1 独立 TEXT 位置正确；样式误用 ZYWK（应为 _TCH_WINDOW），渲染无差，见 D5 |
| %%P / %%% | 通过 | C3 “±0.000”“坡度 5%” |
| 零直接色 | 通过 | 93 实体颜色全 ByLayer（线型覆盖 3 处为 schema 允许） |
| 地坪宽线/遮罩/填充 | 条件通过 | R13 宽 100 青线；R10/R25 1430 遮罩框；R14 ANSI37 通过，R15 层色通过、图案占位（L1） |

## 绘制中发现（D1-D7，已同步回 mapping-schema）

- D1 门窗编号改独立 TEXT：insert attribs 在无 attdef 块上被报 unknownTags（A-DOR/WIN 全系）；源图 AA-WINDOW_TEXT 本就有独立 TEXT 先例 → schema 改为“编号用 h446.25 _TCH_WINDOW TEXT 画在 A-ANNO-SYMB”。
- D2 自定义填充需 .pat 加载：多孔材料/碎沙等非内置（hatch 报 unknown pattern）；卡片 A-INSL 暂用 ANSI32 s100 占位，最终保温图案 Phase 4 定。
- D3 轴号字高 840：引擎取 attdef 定义高 0.7×1200（源 TCH 为 fit 压缩 637~683），气泡内仍清晰；样式取定义 HD2008、落 A-ANNO-TEXT 白字，渲染无差（§6.1 裁决）。
- D4 Wipeout 显示边框：遮罩在渲染中现框（CAD 默认行为），不影响遮罩功能。
- D5 卡片排版/程序类（4，皆非模板缺陷）：R20 标签与值交叠；R21 三层互压（标题 h1050 上沿 -87950 压说明基线 -88000）；R26 FIXT-01 与行标签交叠；编号 TEXT 样式误用 ZYWK（应为 _TCH_WINDOW，渲染无差，下次重卡纠正）。
- D6 比例类（2，非缺陷）：R24 DOTE 圆点（2mm）在全卡比例下不可见，warm 近景已验点状；R03 _FZH 在全卡仅呈青点，几何经 query 核验正确（柱框 8000~12000/-12000~-14000），细节待近景。
- D7 R26-R27 判定（无缺陷）：所谓 stray 蓝线＝A-CUR-01 定义（X-65~0/Y-4200~0）@[-1,1] 的 65×4200 蓝色竖板照实渲染；散符＝小洁具定义（≤700mm）照实渲染；竖板视觉跨 R25/R26 两行（行距 4000＜板高 4200），实体无交叠（band query 定位清晰）。

## 已知局限（L1-L5）

- L1 功能缺口（2 项，Phase 4 必收）：A-INSL 真图案（层色/间距已验，图案占位）；排水沟画法（源层空，画法待定）。
- L2 参数待定（2 项，Phase 4 定）：门窗编号统一间距（源 3 处无规律）；图题起止轴号字高（源 559/414 不一，拟 750）。
- L3 自定义 .pat 未交付（5 种）：MUDST/碎沙/纤维材料/多孔材料/沼泽地非引擎内置，Phase 4 交付。
- L4 卡片比例局限：全卡尺度下 DOTE 圆点、_FZH 细节不可见（近景/warm/query 已验，见 D6）。
- L5 卡片排版交叠：R20/R21/R26 共 4 处（见 D5），模板本身不受影响；卡片不重排。

## 附录A C1 坐标证据（地面 0 层 52 垫座普查，全 Y9450~10100＝VRF 区）

| 颜色 | 数量 | Y 范围 | X 中心清单 |
|---|---|---|---|
| Red | 38 | 9450~9450 | [7270, 7890, 8590, 9210, 9910, 10530, 11230, 11850, 24196, 24816, 27756, 28376, 29076, 29696, 37800, 38420, 39120, 39738, 42770, 43390, 44090, 44710, 50130, 50750, 58080, 58700, 82900, 83520, 84220, 84840, 87660, 88280, 88980, 89600, 95160, 95780, 96480, 97100] |
| ByBlock | 14 | 9450~9450 | [24196, 24816, 27756, 28376, 29076, 29696, 37800, 38420, 39120, 39740, 50130, 50750, 58080, 58700] |
| 尺寸核对 | — | 全体 200x650 | Red/ByBlock 位置重叠 13 处(去重依据) |
方法：`drawing.inspect entities:true` 全量 7020 过滤 layer==0（另 2 墙线 X=17000/18300 Y9100~9300→A-WALL）。Red/ByBlock 位置重叠即去重只画一次的依据。

## 附录B DASH / TG_LINETYPE 排除矩阵（引用者未定位，模板不动）

| 排除项 | 方法 | 结果 |
|---|---|---|
| 26 图层 | layer 表 linetype 列 | 无 DASH 用户 |
| 21 块定义子实体 | wblock＋inspect 全普查 | 全 ByLayer/Continuous |
| dimstyles | DIMLTYPE/LTEX vars | STANDARD 与 _TCH_ARCH 皆空 |
| mlinestyle | mlstyle | 仅 STANDARD，元素 ByLayer |
| groups/mleader/tablestyle/dimstyle | 定向 purge 后重测 | DASH 仍在 |
| layerstate | list | 无保存状态 |
| paperspace | 切布局 inspect | 0 实体 |
| 匿名块 | blockspalette | 无 |
| zerolength/emptytext | purge | 无 |
| CELTYPE | getvar | ByLayer |
| audit fix | audit{fix} | 0 issues，未释放 |
| purge names 过滤器本身 | purge DOTE 对照 | DOTE 可删，过滤器正常 |
| purge linetypes（全） | 副本 | 删 DOTE+TG_Y，DASH 留存→确被引用 |
| purge all | 副本 | DASH 消失（与大部同亡） |

结论：引用者超出引擎内省范围（疑为 TCH 扩展字典/XRECORD 残留反应器），点名“引擎内部残留引用”；TG_Y 配字假说已证伪（TG_Y 删后 TG_LINETYPE 仍在）。
处置：DASH 与 TG_LINETYPE 保留（亦合 TASK §3 留 DASH），模板不回退。

## 附录C dimstyle 69/69 差分（源＝正立面，模板重建值逐项相等）

方法：`dimstyle.list {name:_TCH_ARCH&&150}` 取 variables，69 键交差全等（current 故变为 _TCH_ARCH&&150，源为 STANDARD）。

| 变量 | 源值(正立面) |
|---|---|
| DIMADEC | `2` |
| DIMALT | `false` |
| DIMALTD | `2` |
| DIMALTF | `25.4` |
| DIMALTRND | `0.0` |
| DIMALTU | `2` |
| DIMALTZ | `0` |
| DIMAPOST | `""` |
| DIMARCSYM | `0` |
| DIMASZ | `150.0` |
| DIMATFIT | `3` |
| DIMAUNIT | `0` |
| DIMAZIN | `2` |
| DIMBLK | `"_ArchTick"` |
| DIMBLK1 | `""` |
| DIMBLK2 | `""` |
| DIMCEN | `0.09` |
| DIMCLRD | `{"kind": "byBlock"}` |
| DIMCLRE | `{"kind": "byBlock"}` |
| DIMCLRT | `{"kind": "index", "value": 7}` |
| DIMDEC | `0` |
| DIMDLE | `0.0` |
| DIMDLI | `0.0` |
| DIMDSEP | `"."` |
| DIMEXE | `375.0` |
| DIMEXO | `450.0` |
| DIMFRAC | `0` |
| DIMFXL | `1.0` |
| DIMFXLON | `false` |
| DIMGAP | `150.0` |
| DIMJOGANG | `45.0` |
| DIMJUST | `0` |
| DIMLDRBLK | `""` |
| DIMLFAC | `1.0` |
| DIMLIM | `false` |
| DIMLTEX1 | `""` |
| DIMLTEX2 | `""` |
| DIMLTYPE | `""` |
| DIMLUNIT | `2` |
| DIMLWD | `-2` |
| DIMLWE | `-2` |
| DIMPOST | `""` |
| DIMRND | `0.0` |
| DIMSCALE | `1.0` |
| DIMSD1 | `false` |
| DIMSD2 | `false` |
| DIMSE1 | `false` |
| DIMSE2 | `false` |
| DIMSOXD | `false` |
| DIMTAD | `1` |
| DIMTDEC | `0` |
| DIMTFAC | `1.0` |
| DIMTFILL | `0` |
| DIMTFILLCLR | `{"kind": "byBlock"}` |
| DIMTIH | `false` |
| DIMTIX | `true` |
| DIMTM | `0.0` |
| DIMTMOVE | `2` |
| DIMTOFL | `true` |
| DIMTOH | `false` |
| DIMTOL | `false` |
| DIMTOLJ | `1` |
| DIMTP | `0.0` |
| DIMTSZ | `0.0` |
| DIMTVP | `0.0` |
| DIMTXSTY | `"ZYWK_T3"` |
| DIMTXT | `525.0` |
| DIMTZIN | `0` |
| DIMZIN | `0` |

## 附录D 块内普查＋干净定义＋遮罩清单＋audit＋crop 窗口

块定义子实体图层普查（21/21，wblock＋inspect，模板终态）：

| 图块 | n | 子实体图层分布 |
|---|---|---|
| A-CUR-01 | 2 | Hatch@A-HATCHx1, Polyline@A-CURTx1 |
| A-CUR-MULL-01 | 4 | Polyline@A-CURTx3, Wipeout@0x1 |
| A-CUR-MULL-02 | 4 | Polyline@A-CURTx3, Wipeout@A-CURTx1 |
| A-DOR-01 | 5 | Arc@0x1, Line@0x4 |
| A-DOR-02 | 10 | Arc@0x2, Line@0x8 |
| A-DRAIN-01 | 3 | Circle@A-ROOF-DRAINx1, Line@A-ROOF-DRAINx2 |
| A-ENTRY-01 | 100 | Hatch@A-HATCHx1, Line@A-CURTx4, Line@A-DETLx14, Line@A-WINDx3, Line@S-BEAMx10, Polyline@0x2, Polyline@A-CURTx10, Polyline@A-DETLx35, Polyline@A-DOORx1, Polyline@A-ROOFx2, Polyline@A-ROOF-DRAINx2, Polyline@A-WINDx11, Polyline@S-BEAMx5 |
| A-FIXT-01 | 2 | Arc@0x1, Line@0x1 |
| A-FIXT-02 | 73 | Arc@A-FIXTx35, Circle@A-FIXTx1, Line@A-FIXTx36, Polyline@A-FIXTx1 |
| A-FIXT-03 | 5 | Arc@A-FIXTx2, Line@A-FIXTx2, Polyline@A-FIXTx1 |
| A-FIXT-04 | 7 | Circle@A-FIXTx1, Line@A-FIXTx5, Point@A-FIXTx1 |
| A-FIXT-05 | 18 | Arc@0x1, Circle@0x6, Ellipse@0x3, Line@0x4, Point@0x2, Spline@0x2 |
| A-FIXT-06 | 9 | Circle@A-FIXTx1, Line@A-FIXTx4, Point@A-FIXTx2, Polyline@A-FIXTx2 |
| A-FIXT-07 | 11 | Arc@A-FIXTx3, Circle@A-FIXTx2, Line@A-FIXTx3, Point@A-FIXTx2, Polyline@A-FIXTx1 |
| A-VRF-01 | 38 | Arc@0x9, Line@0x21, Polyline@0x8 |
| A-WIN-01 | 6 | Polyline@0x6 |
| A-WIN-02 | 4 | Polyline@0x4 |
| A-WIN-03 | 4 | Polyline@A-WINDx3, Wipeout@A-WINDx1 |
| _AXISO | 2 | Attribute Definition@A-ANNO-TEXTx1, Circle@0x1 |
| _ArchTick | 1 | Polyline@0x1 |
| _FZH | 2 | 2D Solid@S-COLSx1, Polyline@0x1 |

干净定义（模板交付谓词）：模型 0 实体 ＋ 图层恰为 24 标准＋0/Defpoints ＋ 块定义子实体图层 ∈{0, 标准24} ＋
线型 5＋伪 2 ＋ 样式 7（当前 ZYWK）＋ 标注 2（当前 _TCH_ARCH&&150）＋ Wipeout 仅存于 3 个含遮罩块定义内 ＋
info 零跳过零警告 ＋ audit 0 错。

Wipeout 清单：A-CUR-MULL-01 内 1（65×335，层 0，随插入继承）；A-CUR-MULL-02 内 1（65×300，A-CURT）；
A-WIN-03 内 1（1300×1300，A-WIND）；卡片模型 R10 1（1430 方，A-WIND）。模板模型空间零 Wipeout。

audit：`audit {}` → `{"errors":0,"fixed":0,"issues":[]}`（终态模板实测）。

crop 窗口（MCP render background white）：全幅 fit；C1 [-3000,-15000]-[34000,3000]；C2 [4000,-43000]-[22000,-34000]；
C3 [4000,-94000]-[26000,-78000]；C4 [4000,-122000]-[34000,-98000]。warm 近景（validation-crop-warm.png，已入仓）：DOTE/TG_Y 点划已验。
