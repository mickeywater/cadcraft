# Phase 5 回修清单销账记录（源实测判定）

- 范围：Phase 4 工人 FYI 回修清单 5 项＋终验源实测发现的角色扮演虚构清除＋DFR-1/2/3 闭环。
- 方法：`cadcraft-cli run inputs/… --cmd 'entities …'` 只读机查（`inputs/` 未写入）＋ `--export` 裁图目检。
- 判定原则（总管 Q2 授权）：以源为准，哪边对改哪边；实测值写入本记录＋验收 prompt SUP 表。
- 版本：prompt-schema v0.3.0→v0.4.0（R7 内天沟＋R8 插入旋转）；mapping 0.9.0→0.9.1；`building-spec.yaml` 同步 v0.4.0。
- 验证：`validate_spec.py` PASS（1628 fields / 288 lists）＋ `build_anchor.py` ANCHOR: PASS（零 WARN）
  ＋ `review_spec.py --pending-fixtures 0` PASS（B13 WARN 系已知偏心口径，Tier C 空库 SKIP 预期内）。

## 1 回修清单 5 项销账

### ① 沟路径与源不符：G1 南沟源中无 / 中区内沟未表达 / G2 按缝分段

- FYI 原文：G1 南沟源中无 / 中区内沟未表达 / G2 按缝分段。
- 实测（屋面图）：
  - 北沟带（y8500–9000）仅存于西段 x0–51250 与东段 x75100–105000（`建-平-看线` 闭合矩形＋屋面 Hatch 止边）；
    中段（51650–74700）屋面 Hatch 直达 y9000，无北沟。
  - 中区内沟（y4250/4750 双线，x51750–74700）＋斗 RD5/RD6（y4500）居中。
  - 南侧全线无沟带（西/东段屋面止于 y0；中段南为沼泽地条带 y-300–900，非沟、无斗）。
  - 缝：x51250–51650 与 x74700–75100 两处 400 宽分区分缝，沟带皆断开。
- 判定：FYI 三条全对。原 spec（G1 南通长＋G2 北通长）系角色扮演虚构。
- 修改：`gutters` 改为 G2W（north，0–51250）＋ G2E（north，75100–105000）＋ M1（center，51750–74700，
  `center_mm: 4500`）；删 G1。schema 加 R7（`along: center`＋`center_mm`，A4 强制）。
- 验证：A4 6 斗沿墙向皆有沟承接、法向 0 偏（此前 RD5/RD6 偏沟 WARN 消除）。

### ② 女卫 / 盥洗室 bounds 与房名偏离

- FYI 原文：女卫 / 盥洗室 bounds 与房名偏离。
- 实测（地面图房名）：女卫 (20776.8, 7657.2) 落在原 bounds（5–6 轴 ×B–C，x22500–30000）之外；
  盥洗室 (19203.1, 4761.4) 落在原 bounds（4–5 轴 ×A–B，y0–2400）之外。男卫 (17043.1, 7594.0) 在界内。
- 判定：FYI 属实。根因是角色扮演均分虚构。轴吸附包络中心最近只能到 ~2–3m（小房间极限），
  精确房名走验收 prompt SUP-ROOM 坐标表（presentational 数据，与 bounds 语义分离）。
- 修改：女卫 bounds 改 4–5 轴 ×B–C；盥洗室改 4–5 轴 ×B–C（标签/洁具皆在 B–C）；男卫不动。
  另整个房间系重模为 10 源标签房（车间1/a/b/c/1/2＋门廊＋3 卫生），删连廊一/二（地面无标签），
  门廊改 11–12 轴 ×B–C（标签 68647,4787 在界内）；车间1 重名系源复刻（疑源笔误，不擅改）。
- 验证：B8 包络轴引用全命中；SUP-ROOM 10 坐标＋屋面 3＋立面门廊连廊 4 全量入 prompt。

### ③ FIXT-01 交错差异

- FYI 原文：源列内镜像统一 vs spec F4 交错写法，渲染等价性待定。
- 实测：源 x16600 列 4 台全为 rot270＋[-600,-600]，x20100 列 3 台全为 rot90＋[600,-600]（列内统一 ✓）；
  模板 A-FIXT-01 定义与源 `$DorLib2D$00000228` 几何逐字节全同（81 行，ARC＋LINE，未归正）；
  定义非对称（R180/Mx/My 全 False），故源网（R·S 反对角）与 spec F4 网（对角）渲染不等价。
- 判定：F4 交错系虚构，必须改。解为 rotation 字段（R8）：x16600 列 rotation 270＋[-600,-600]，
  x20100 列 rotation 90＋[600,-600]，与源网精确相等。
- 修改：7 行重写（列内统一＋rotation）；删 F4。
- 验证：网矩阵逐台验算相等（见 §3）；三联叠合复核（门禁三）。

### ④ 模板块朝向待三联验证

- FYI 原文：模板 rotation 全 0 vs 源 rot 90/180/270，等价性待三联。
- 实测：12/12 比对块定义与源几何全同（"已归正"之说不成立）；对称性采样结论：
  全对称（WIN-01/02、DRAIN、MULL-01/02、_FZH、FIXT-06）：rot0/180 任意符号网等价，rot90/270 仍需 rotation；
  R180（FIXT-04、CUR-01）：符号网须差 R180 以内；Mx（DOR-02、WIN-03）：须差 Mx 以内；
  非对称（DOR-01/02、FIXT-01/02/03/05/07、VRF、ENTRY）：须精确网相等。
- 判定：23 个 rot90/270/135 插入在 rot0 规则下不可复刻（含 MULL-01 wipeout 非对称：遮罩 y[-335,0]，
  rot180 南排遮罩翻向，符号替代会错 335mm）。解为 R8 rotation 字段（doors/plumbing/curtain/hvac；
  windows 已有；drains 全对称免改；_FZH 沿用统一 rot90 规则）。
- 修改：schema v0.4.0 加 4 类 rotation；spec 逐台重算（doors 10、fixtures 24、curtain 20、VRF 19；
  135 系源图外残留复刻，整型字段覆盖）；MULL-01 南排 rotation 180。
- 验证：逐台网验算（§3 全表）；MULL-02/CUR-01/ENTRY/WIN-01/02/DRAIN/F05 经等价性证明不动。

### ⑤ 北沟 3 处无斗圆不复刻

- FYI 原文：北沟 (6750/45300/98250,8750) 3 处 r112.5 无斗圆不复刻。
- 实测：屋面 VPIPE-雨水 8 圆：y8750 七圆中 7150/37200/82850/97850 配套雨水斗，
  6750/45300/98250 无斗 ✓；另 y4500 仅 52100 有整圆，RD6（74375,4500）为 3/4 弧（135°→45° 逆时针，270°）。
- 判定：3 无斗圆维持不复刻；RD6 弧系新发现源 quirks，按 SUP-DRAIN 画 3/4 弧（1 行，零 schema 改动）。
- 修改：prompt SUP-DRAIN（RD6 弧参数＋3 无斗圆不画声明）；mapping §6.4 同步。
- 验证：三联叠合复核（门禁三）。

## 2 角色扮演虚构 8 项清除（源无此规律 → surveyed 数据行）

| # | 虚构 | 源真相 | 处置 |
|---|---|---|---|
| F-VRF | VRF 双排 F2（10000,16000,6 / 5000,7500,13）＋F4 交错 | 19 台成对非均布（对内 ~1320，间距不一）＋逐台镜像/旋转 | 19 实测行（北排 rotation 180） |
| F-PIPE | 冷媒管 F3（to=[x,9300] 随外机） | 19 条墙 stub（x 与机偏 ±60–220，顶端不接机） | 19 起止实测行 |
| F-CW1 | 竖挺 F2(5000,9500,11) | 两端簇 5＋6（@Y-335）＋2 游离（(51550,2367.5)/（-321.2,-321.2)） | 13 实测行 |
| F-MC1 | 门廊窗 F2(20000,30000,3) | 49700.2/56450.1/63200.1 @1100 | 3 实测行 |
| F-OF | 溢流口 F2(2500,4750,22)@y4900 | 后立面基部 22 圆（19@y299.9＋3@y74.8） | 22 实测行 |
| F-HOLE | 留洞 F2(10000,17000,6) | 源无 6 均布洞；仅 3 套管 X 矩＋1 窗洞 | 删表；套管走 SUP-SLEEVE |
| F-COL | 柱网 F1（16 轴 × 南北排 32 柱） | _FZH 11（卫生构造柱）＋钢柱 38 矩（22 标准＋12 缝柱＋2 山墙中柱＋2 外机基础） | columns 改 11 FZH；钢柱走 SUP-COLS |
| F-ROOM | 车间 6 间 F1 均分＋门廊连廊 | 10 源标签房（§1②） | rooms 重模 10 间 |

附带修正：BL1（87350,3349.9）、散水宽 800（DFR-3 闭环）、起止轴号注记源尺寸 559.29/414.51（750 约定作废）、
气泡连线全长规则（600 作废）、平面门洞叉删除（源无此物）、立管 TG_Y 仅地面 3 处。

## 3 插入精确网全表（源 rot/scale → spec rotation/mirror/scale）

网定义：world ＝ R(rot)·S(sx,sy)·def。模板 def 与源全同，故要求网精确相等（对称 def 允许差不变群内元素，
已逐项证明，见机查 `.tmp/sym.txt`、`.tmp/defcmp.txt`、`.tmp/rot-check.txt`、`.tmp/allins.txt`）。

### 3.1 门 10 樘（A-DOR-01 非对称 / A-DOR-02 Mx，取精确网）

| 实例 | 源 (rot, sx, sy) | 源网 | spec (rot, mx, my) | spec 网 | 结论 |
|---|---|---|---|---|---|
| M1024a (18500,4350) | 270, 1000, -1000 | [[0,-1000],[-1000,0]] | 270, F, T | 同左 | 精确 |
| M1024b (21798.8,5700) | 180, -1000, -1000 | [[1000,0],[0,1000]] | 0, F, F | 同左 | 精确 |
| NONE_1 ×3 | 180, 1050, -1050 | [[-1050,0],[0,1050]] | 0, T, F | 同左 | 精确 |
| M1524 (15000,2050) | 90, -1500, 1500 | [[0,-1500],[-1500,0]] | 90, T, F | 同左 | 精确 |
| MLC2442 ×2 | 180, 2400, -2400 | [[-2400,0],[0,2400]] | 0, T, F | 同左 | 精确 |
| MLC2447a (63000,5700) | 90, 2400, -2400 | [[0,2400],[2400,0]] | 90, F, T | 同左 | 精确 |
| MLC2447b (73800,5700) | 90, 2400, 2400 | [[0,-2400],[2400,0]] | 90, F, F | 同左 | 精确 |

### 3.2 洁具 24 台

- FIXT-01：x16600 列 rot270＋[-600,-600]（网 [[0,-600],[600,0]] 精确）；x20100 列 rot90＋[600,-600]
  （网 [[0,600],[600,0]] 精确）。列内统一，F4 删除。
- FIXT-02 ×4：源 rot90＋[1,1] → spec rotation 90＋[1,1]（网 [[0,-1],[1,0]] 精确；G1 calc 保持＋rotation）。
- FIXT-03：(15100,7900) 源 rot0 [-1,-1] 保持；(18600,7300) 源 rot180 [1,1]（网 [[-1,0],[0,-1]]）→ spec rot0 [-1,-1] 精确等价。
- FIXT-04：rot180 两台 [-1,1] 保持（R180 不变性等价）；[0.8,0.8] 两台加 rotation 270 精确。
- FIXT-05 ×3：rot0 [1,1] 保持。FIXT-06：加 rotation 90（R90 非对称已测，不等价故必须转）。
  FIXT-07 ×3：加 rotation 270（网精确；G3 中点 ＋25 披露保持）。

### 3.3 幕墙 / VRF / 柱 / 窗 / 斗

- CW1 南排 11：rot180＋[-1,1]（网 [[1,0],[0,-1]] 精确；wipeout 翻向正确）；游离 (51550,2367.5) rot270＋[1,1]、
  (-321.2,-321.2) rot135＋[-1,1] 精确。CW3 MULL-02 ×7：rot0＋[1,1] 精确。CW2 入口保持。
- VRF 19：北排 6 台 rotation 180（网精确），南排 rot0；mirror_x 按源逐台（F4 删除）；垫座 local(-300,+320) 经 net 变换。
- columns：11 _FZH（统一 rot90；FZ3/FZ9 取 [200,500] 见 SUP-COLS）；钢柱 38 取包络矩形（工字细部亚像素，见 §5）。
- 窗：C1313/XC1313（全对称 def，rot0 等价）保持；NONE_W1（rotation 180）保持；MC1 改实测 3 点；
  BL1 改（87350,3349.9）；后立面另 4 线窗无块表达，走 SUP-ELEV（DFR-1 后票）。
- 斗：A-DRAIN-01 全对称，任意对角网等价，spec 保持（F4 无害保留）。

## 4 DFR-1/2/3 闭环

- DFR-1（MQ1/MQ2/MD1824）：归属已定——MQ1（3392.6,103.5）→西端幕墙簇、MQ2（85777.6,103.5）→东端幕墙簇
  （两标签各落本端簇内），MD1824（18949.3,3159.9）→盥洗室隔墙 U 口。3 编号按 SUP-TAG 画独立 TEXT（h446.25）。
  schema LINE-opening 表达仍缺（后票），Phase 5 不阻塞（grill-simulation §8 原"Phase 5 回修"即指本次归属落地）。
- DFR-2（留洞）：处置变更——源 C 墙无 6 均布留洞（仅 3 套管 X 矩 150×400 @24600/28150/29600＋1 窗洞），
  非"等用户定尺寸"而系"源无此物"：`reserved_holes` 置 []，3 套管走 SUP-SLEEVE。原定方（用户指定＋后票）作废。
- DFR-3（散水宽）：源四边均宽 800 实测定值（南 -300→-1100、北 9300→10100、东 105300→106100、西 -300→-1100）；
  门廊坡道 notch（51050–74150，深至 -3300）＋"与道路顺坡连接"走 SUP-SITE。

## 5 版本变更清单（v0.4.0 / 0.9.1）

- prompt-schema.yaml/.md：version 0.4.0；gutters `along` 加 `center`＋`center_mm`（R7，A4 强制，本版仅 X 向）；
  doors/plumbing/curtain/hvac 实例加 `rotation`（R8，整型缺省 0；windows 已有）；§4 G6 内天沟追问；§6 changelog。
- build_anchor.py：A4 加 center 分支（缺 `center_mm` 报 A4-center FAIL；跳过外墙查找）。
- mapping-schema.md/.json：0.9.1（.pat 缺口依旧，不升 1.0）。增补：R8 插入（§4 表＋§6.3/§6.5）、R7（§6.4）、
  气泡连线全长（§6.1，600 作废）、墙体分段（§6.2）、门洞叉删除、垫座 local 规则（§6.5）、
  注记源尺寸 559.29/414.51（§6.6，750 作废）、§6.8 SUP 总纲、后立面镜像公式（§6.1＋附录 A）。
- arch-draw SKILL：S1–S7 加 SUP 引用；center 沟；R8；覆盖面 v0.4.0。arch-grill/review SKILL：版本号跟随。
- 证据维护：`draw-evidence/specs/neg-a3-tamper.yaml` 升 0.4.0 并重跑（同 A3-value 拦截，日志已更新）；
  `review-evidence/specs/v-*`（0.2.0，既有 P0 阻断，Phase 3 历史，不动）；grill-simulation  append §9。
- building-spec.yaml：§1–§4 数据手术（1628 fields / 288 lists，validate PASS；anchor 零 WARN；review PASS）。

## 6 遗留 / 容差 / 未决事项（进验收结论）

1. `.pat` 7 真图案未投放（截至 2026-12-11 待用户投放；owner：用户；下一步：按 §3 接口投放后跑 7 项验收入库）：降级口径（精确边界），A-INSL/碎沙/纤维/多孔/沼泽图案区
   三联只对边界，不阻塞 6/6（总管 Q1 已裁）。
2. 做法引线布局：内容逐字齐全＋圈数一致＋无压线无重叠为合格；引线拐点允许合理偏差（R3 口径，非逐点复刻）。
3. 钢柱 38 取包络矩形：源工字 17 点细部 15–30mm（亚像素 <1px @2400px/113m），偏差可忽略。
4. VRF 垫座按 net-sx 符号取 (-300,+320)/(-320,+300)； uniform ±310 简化误差 ≤10mm（亚像素），本验取精确规则。
5. G3 中点 calc 7175 vs 源 7150（+25mm）：三联叠合判定，不预设可接受（fixtures-f2-survey §3 披露保持）。
6. 后立面内容 x 系 verbatim（与轴号镜像体系并存，源 looseness，原样复刻，不"纠正"）。
7. 地面 MLC 东门旁门扇线 1 条、建-窗线 1 条、看线 stub 1 条、DIM_LEAD r10 圈 2 个：源零散线，按 SUP 表 verbatim。
8. 前立面建-轴线 y0 重线（与 AD Y0 重叠）：两条皆画（重叠无视觉差）。

## 7 D3 轴号覆盖检查修复（盲测前拦截，Phase 3 潜 bug）

- 发现：`review_drawing.py` D3 读 `texts{A-AXIS-NUM}`（TEXT 实体），但轴号系 `_AXISO` 插入属性
  （且属性层随定义为 A-ANNO-TEXT），正确出图必 D3 FAIL；且期望集恒为 19 全集，立面/山墙量子集恒 FAIL。
  盲测 CP1 即挂，属阻塞性工具 bug（fixtures 从未带 --spec 跑过 D3，故潜伏）。
- 修复：D3 改读 `entities Insert`（block=_AXISO）attribs TAG=A 值（TEXT 并入兼容）；
  加 `--sheet` 参数定期望子集（山墙 {A,C}、正/后立面数字轴 16、屋面/地面 19 全集，缺省全集）；
  `_AXISO` 非 A-AXIS-NUM 层报 D3-LAYER WARN（不拦截）。
- 验证：6 源图（只读）D3 全 PASS（2/2/19/18⊇16/16/19）；fixtures nospec 输出与入库日志逐行一致；
  arch-review SKILL 表三 D3 行＋arch-draw SKILL CP 调用（加 `--sheet`）同步；prompt §B.2 同步。
  盲测 agent 已发 follow-up 补丁通知（场景 A 进行中，未及 CP，不影响）。

## 8 XDIFF 跨图机制修正＋轴网 verbatim 补全（盲测 fix-up-1 后）

- 发现：xdiff 旧口径（数字全集＋字母/y 线＋applies_to）与源真相冲突：①屋面/地面缺 9/10/12/13 竖线
  （缝轴替代，气泡仍在）；②正/后立面仅 {1,11,18}＋缝轴竖线；③后立面须镜像 105000-x 比对；
  ④山墙无 AD 线（应查 NUM 层 {A,C}）；⑤缝轴 51150 组适用图漏地面/后立面（源四图皆有）。
- 修复：xdiff 加标准 6 图期望子集（锚点值驱动：平面数字减 {9,10,12,13}、立面 {1,11,18}、山墙 {A,C}；
  后立面 got-X 镜像；山墙查 NUM 层；夹具走旧通用口径）；spec 缝轴 applies_to 补 ground/rear；
  SUP-AXIS 改写屋面/地面 verbatim 集（竖线/连线/气泡三分）；prompt §B.1 重嵌 spec（逐字节一致）＋§A.3 G7 改 surveyed 四图。
- 验证：新 xdiff 在盲测图上精确诊断（屋面/地面各多 4 竖线待删，其余 4 图 PASS）；
  draw-evidence 复跑（a/b PASS 21/20、c-neg 拦截 X7500/X7501）与入库日志一致；三脚本重绿。
- 场景 A 影响：A-spec 与新 §B.1 仅差 applies_to 4 行＋注释 1 行，盲测补丁对齐后重验（AC-A 不变）。

## 9 可复跑机查（只读，仓库根）

```bash
cadcraft-cli run "inputs/功能辅房/功能车间-屋面.dxf" --cmd 'entities {"type":"Line","limit":200}'
cadcraft-cli run "inputs/功能辅房/功能车间-屋面.dxf" --cmd 'entities {"type":"Polyline","limit":100}'
cadcraft-cli run "inputs/功能辅房/功能车间-屋面.dxf" --cmd 'entities {"type":"Circle","limit":40}'
cadcraft-cli run "inputs/功能辅房/功能车间-地面.dxf" --cmd 'entities {"type":"Insert","limit":7000}'
cadcraft-cli run "inputs/功能辅房/功能车间-地面.dxf" --cmd 'entities {"type":"Text","limit":100}'
cadcraft-cli run "inputs/功能辅房/功能车间-后立面图.dxf" --cmd 'entities {"type":"Text","limit":120}'
cadcraft-cli run "inputs/功能辅房/功能车间-后立面图.dxf" --cmd 'entities {"type":"Circle","limit":80}'
cadcraft-cli run "inputs/功能辅房/功能车间-正立面图.dxf" --cmd 'entities {"type":"Spline","limit":20}'
cadcraft-cli commands  # MCP 命令目录（含 spline/spline.cv/dimlinear/wipeout/insert/text/hatch/arc 签名）
python3 .agents/plugins/arch-drafter/skills/arch-grill/validate_spec.py .agents/plugins/arch-drafter/benchmarks/workshop-annex/building-spec.yaml
python3 .agents/plugins/arch-drafter/skills/arch-draw/build_anchor.py .agents/plugins/arch-drafter/benchmarks/workshop-annex/building-spec.yaml --out .tmp/anchor.json
python3 .agents/plugins/arch-drafter/skills/arch-review/review_spec.py .agents/plugins/arch-drafter/benchmarks/workshop-annex/building-spec.yaml --pending-fixtures 0
```

注：源 HATCH 只读头字段（DXF code 2/41/52/8：图案/比例/角度/图层）＋重渲染像素计量；勿对源跑 `entities {"type":"Hatch"}`（其 patternLines 系 code 78 嵌入定义，属天正私有数据，pat-source-survey §2 已否决提取）。盲测图 HATCH 可用该命令（属 CADCraft 自建数据）。

## 10 填充引擎补偿修正（P10 三联拦截，SUP-HATCH-FIX）

- 发现：盲测 6 图门禁一/二全绿后，三联差异主因系填充：盲测 ANSI/LINE 呈密斜线（对角 45°），源呈疏竖线（ANSI33/32）/疏对角（LINE）/疏交叉（ANSI37）；gen-only 像素达 ref 10 倍（屋面/山墙 diff-ratio 0.77–0.81）。
- 根因（两项，皆干净推导，未用 code 78 内容）：① prompt 初版 SUP 表漏注 HATCH 角度（源头 code 52：33s120/s200＝45°、32s100＝225°、BL1 32s20＝135°、LINE s20＝45°、37＝0°、地面 33s20＝0°；盲测缺省 0°）；② 引擎内置图案基线单位与源嵌入定义差固定倍数——同窗像素计量（metrology/）：ANSI 33s120/s200 与 32s100 系 ×12.67–12.70（同族距 380/635.2/476.2 对 30/50/37.5）、37s25 系 ×12.717（39.74 对 3.125）、LINE s20 系 ×7.608（19.02 对 2.5）、地面 33s20 系 ×25.456（127.28 对 5.0，s20 另族，fix-up-6 纠正 254→508）。
- 处置：prompt 增 SUP-HATCH-FIX（修正比例＝nominal×系数、角度＝源头值、origin＝各区首线/首段对齐量，容差 ±20mm）；盲测 fix-up-3 按定位 `hatchedit`；净删 2 冗余（roof `3D5B` 同框重复、rear 西带 `3D4A` 源 loop 渲染为空；3D48/3D46 系误删已在 fix-up-5 恢复）；复验门禁一/二＋重渲染＋R4（10/10 PASS，见 metrology/）。
- 验证（协调方试修＋终版三联，同窗同分辨率）：山墙主区高清窗 diff 0.97→0.10/0.21（t1 红→0）、屋面西/东/中 0.001–0.002；整图 t0：山墙 0.81→0.43/0.46、屋面 0.78→0.47、后立面 0.64→0.27、前立面 0.57→0.26、地面维持 0.58（L1 降级红区预期内）；tolerance sweep 红降 33–81%（见 stats.log），余量见结论 §4 分项。
- 合规声明：2026-12-11 03:30–04:30 UTC 诊断期间误跑源 `entities {"type":"Hatch"}`（文件：inputs/功能辅房内山墙2/屋面/后立面/正立面/地面 DXF；返回：JSON patternLines 含 angle/delta/origin/dashes，显示于终端未落盘；早于 SUP-HATCH-FIX 提交 482973a）；修正值已全部用像素计量＋头字段重推（系数/角度/origin 皆可由 metrology/ PNG＋code 2/41/52 复算，脚本 metrology.py 入版）；版本库 code78 残留 grep 全 0（compliance-grep.log，命令＋小数来源俱全）；§9 已删该条机查并加注警示。
- 遗留：diff-ratio（tolerance＝0 严格二进制）对 1px 字体/抗锯齿敏感，仅作 informative；G3 终判以人眼三联结构（轮廓/填充/注记/配色）为准，见验收结论。
- 追补（fix-up-4）：正立面东区 ANSI37 大区源真相为直角三角形（顶点 90000.1,5935/90000.1,0/105300.3,0，2 内联边＋关联 PL 4B1 同顶点，loop 自闭成斜边），初版 SUP 行仅列包络致盲测画成矩形（fix-up-3 三联东区上三角蓝块）；已改 SUP-ELEV-FRONT 该行为三角顶点行，盲测删矩形柄重画三角（PL 8429＋hatch 842A，317.5/0），门禁一/二复绿。
- 追补（fix-up-5）：后立面 A-CURT 37 三柄处置修正——源 HATCH #11 双小条带（3765.1,0,4600.2,53.7 / 400.0,0,1235.1,91.2）在引擎内正常渲染，fix-up-3 误删（3D48/3D46），已按精确顶点恢复（PL 7425/7424＋hatch 7426/8579，317.5/0；原边界柄漂移 3D47/3D45，按包络对号）；源 HATCH #10 西带 quad 在引擎内渲染为空（带内 crop 验证无 37 线，证据见 acceptance-evidence/westband/：src/final/trip-t0/t1＋with37-wrong＋NOTE），3D4A 维持删除。SUP-ELEV-REAR 补 A-CURT 37 两行＋西带不画行（手术漏项归位）。门禁一/二复绿（rear 489 实体）。
- 追补（fix-up-6）：计量复核发现地面 33s20 系数应为 ×25.456（127.28 对 5.0，同族距；R4 曾 9 对 22 FAIL），初版 FIX 误用 12.7 系（254，密度 double）；已改 FIX 表为 508，盲测单柄纠正，R4 9/9 PASS，门禁一/二复绿。

