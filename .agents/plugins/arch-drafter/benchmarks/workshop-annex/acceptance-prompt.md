# acceptance-prompt.md — workshop-annex 验收提示词（Phase 5 终验）

> 版本：v0.4.0 数据版（prompt-schema v0.4.0 / mapping 0.9.1 / building-spec v0.4.0）。
> 自包含：本文件含场景 B 结构化 Spec 全文（§B.1）＋实例补充表（§B.4 SUP），不外链 benchmarks 答案文件。
> 配套：`acceptance-checklist.md`（6 图逐图质量清单＋门禁＋场景 A 一致项清单 AC-A）。

## 0 通用规则（双场景共用，违反整轮作废）

1. **盲测红线**：全程严禁读取 `inputs/` 原始 DXF（含其任何渲染/导出/拷贝）；严禁读取插件内源衍生答案文件
   （`benchmarks/workshop-annex/` 下除本文件、`acceptance-checklist.md` 外的一切：`building-spec.yaml`、
   `source-analysis.md`、`fixtures-f2-survey.md`、`pat-source-survey.md`、`grill-simulation.md`、
   `reference-renders/`、`validation-card*`、`review-*`、`draw-evidence/`）。
   违者整轮作废（门禁四）。
2. **可读**：本文件、`acceptance-checklist.md`、`assets/template.dxf`、`assets/mapping-schema.*`、
   `assets/prompt-schema.*`、`skills/*`、`rules/*`、`library/*`、`plugin.json`、`mcp_config.json`。
3. **绘图纪律**：100% 经 CADCraft MCP/CLI 在 `template.dxf` 上执行（open→绘制→inspect→render→save）；
   严禁离线伪造 DXF；`inputs/` 只读（本场景不读）；一次性脚本只放 `.tmp/`。
4. **出图顺序**（由简到繁）：`gable-elevation-2` → `gable-elevation-1` → `roof-plan` →
   `rear-elevation` → `front-elevation` → `ground-floor-plan`；输出 `outputs/<英文图名>.dxf`。
5. **记录**：每图运行记录 `run-<英文图名>.log`（脚本输出全文＋检查点＋WARN 逐条）；场景 A 另交 Grill 记录。
6. **.pat 降级**：真图案未投放，一律只画精确边界（闭合环，落对应图层），严禁套用近似图案或编造 `.pat`；
   逐项在运行记录声明待投放（见 arch-draw SKILL §.pat）。
7. **挂审**：验收 prompt 已完备，预期零挂审；若遇 spec/SUP/anchor 冲突，记入运行记录挂审项，
   按最保守口径继续（缺口跳过画其余），最终汇总，不擅改口径。

---
# 场景 A：Grill 口头需求访谈收敛验收（止于 spec，不画图）

## A.1 一句话需求（用户原话，逐字）

> "建一栋105米长、9米进深的单层功能车间，1:150出全套6张图，常规做法就行。"

## A.2 双角色执行协议

1. 你自演两角：Grill（按 `skills/arch-grill/SKILL.md`＋`prompt-schema.md` §4 三轮追问，不可跳轮）
   与用户（只能按 §A.3 剧本作答，不许自由发挥编答案，不许抄 §B.1 全文——用户只知剧本行）。
2. 三轮追问必须真实发生：每轮开场复述已确认项（≤5 行）再问本轮问题；用户答"按常规/你定"即用 §3 默认并标记。
3. provenance 标注：用户亲口值标 `# user`，默认标 `# Dn`，公式展开标 `# calc Fn`，源实测复刻标 `# surveyed`
   （剧本中凡注"实测"者一律 `# surveyed`，不得标 `# user`）。
4. 交付：`building-spec.yaml`（顶层键序 schema/spec_version/域 1→7）＋ Grill 运行记录
   （33 问答摘要＋默认使用清单＋校验输出全文）。
5. 通过标准：① `validate_spec.py` RESULT: PASS；② 与 §B.1 spec 实质一致（一致项清单见 checklist AC-A：
   数据值一致，calc 组连续紧邻，provenance 标签一致；注释措辞可异）。

## A.3 用户应答剧本（33 问答案，v0.4.0 数据；Grill 按 §4 话术提问，用户按下行作答）

### 第 1 轮：骨架与标高（G1–G11）

- G1 项目/单体/层数 → U1「功能辅房，单体叫功能车间，单层。」（`# user`）
- G2 类别/耐火 → U2「按常规。」→ Grill 告知戊类/二级（建议值，建议待规范确认）→ U2「行。」（D1/D2）
- G3 比例 → U3「1:150。」（`# user`，亲口指定，未触发 D3；Grill 告知配 `_TCH_ARCH&&150` 样式族）
- G4 出图 → U4「全套 6 张：山墙2（A~C 轴立面图）、山墙1（C~A 轴立面图）、屋面（屋面平面图）、
  后立面（后立面图）、正立面（1~18 轴立面图）、地面（一层平面图），顺序即验收顺序。」（`# user`）
- G5 数字轴 → U5「16 条：1@0、3@7500、4@15000、5@22500、6@30000、7@37500、8@45000、9@50550、10@52250、
  11@62700、12@73500、13@75600、14@82500、15@90000、16@97500、18@105000；就缺 2 和 17 号。」（`# user`；
  Grill 复核"缺号按原样画，不脑补"，用户确认）
- G6 字母轴 → U6「A@0、B@2400、C@9000。」（`# user`）
- G7 无号轴 → U7「X=51150/51650/74100/75000 四条，屋面、地面、正面（正形）与后立面（镜像，见 SUP-AXIS）四图皆有；
  地面再加 X=18500/60000、Y=4500（仅地面）。」（`# surveyed`，未触发 D4；缝轴适用图按源实测四图）
- G8 柱子 → U8「构造柱 _FZH 11 台，实测点位逐条报：(15000,3650) 混凝土、(15000,6100) 混凝土、(15150,8500)、
  (15300,8900)、(18500,3650)、(18500,5700)、(18500,8900)、(22200,8900)、(22350,8500)、(22500,3650) 混凝土、
  (22500,5700)；符号 200 常规；钢柱 38 个包络矩形见验收补充表 SUP-COLS（Grill 记备注，不入 spec）。」
  → columns 11 行 `# surveyed`（D5 符号 200；15150/22350 两台 Y 拉伸 500 见 SUP-COLS 例外行）。
- G9 钢梁/支撑 → U9「没有。」→ `beams=[]`、`bracings=[]`（`# user`）
- G10 标高 → U10「室外 -0.150，室内 ±0（存 0.000），卫生区 -0.020 和 -0.008，连廊栏杆 4.700，
  正后立面檐口 5.300，山墙檐口 5.400，女儿墙顶 6.000。」（`# user`，3 位小数）
- G11 立面轴线 → U11「后立面 -0.150 那条轴线图上没有，按图绘制，不补；其余自动生成。」→ `facade_axis_lines={}`（`# user`）

### 第 2 轮：围护与门窗（G1–G10）

- G1 房间 → U1「10 间，实测逐条报：车间1（1–4×A–C）、车间a（4–6×B–C）、车间b（5–6×B–C）、
  车间c（5–7×B–C）、车间1（6–9×A–C，与首间重名按源复刻）、车间2（14–18×A–C）、门廊（11–12×B–C）、
  男卫/女卫（4–5×B–C，降板 -0.020）、盥洗室（4–5×B–C，降板 -0.008）。」（`# surveyed`；
  楼面默认室内地坪 D6；卫生间字高 525 其余 750；防火 REF：车间1西/中、车间2、车间b 四间，
  戊类注记对位置见 SUP-ROOM）
- G2 外墙 → U2「四面通长：南墙 Y=0、北墙 Y=9000 从 0 到 105600，西墙 X=0、东墙 X=105000 从 0 到 9000。」（`# user`）
- G3 保温 → U3「岩棉，常规。」→ Grill：间距 51.4（源众数，建议待规范确认）；图案待投放不影响字段 → U3「行。」（D7）
- G4 隔墙 → U4「3 条：PW1（15000–30000 @3600）、PW3（X18500，B–C）、PW4（X22500，B–C）。
  另 Y5700 x60–75k 无横墙（仅 MLC2447 两门框竖桩，见补充表），不立 PW2。」（`# surveyed`；真分段见 SUP-WALLS）
- G5 幕墙 → U5「南墙竖挺东西两端簇，实测逐条报：西簇 1500/3000/4500/6000/7467.5（@Y-335，rot180，[-1,1]）、
  东簇 82532.5/84000/85500/87000/88500/89967.5（同）；游离 2 台：(51550,2367.5) rot270、(-321.2,-321.2) rot135；
  块 A-CUR-MULL-01。缝柱 MULL-02 七台实测：(51517.5,9300)、(51682.5,2400)、(51682.5,9300)、(74667.5,0)、
  (74667.5,9300)、(74832.5,0)、(74832.5,9300)，rot0。两端入口各 1：(7150,0)、(107150,0)，块 A-ENTRY-01。」
  （`# surveyed`；MQ1/MQ2 系东西簇幕墙编号见 SUP-TAG）
- G6 做法 → U6（逐条口述 6 条，见 §B.1 `finish_notes` 全文；Grill 按墙面归纳拼合，用户逐条确认原文。）（`# user`）
- G7 门 → U7「5 组 10 樘，实测逐条报（含 rotation/镜像）：M1024（18500,4350）rot270＋(21798.8,5700)rot0；
  无编号三樘 (25825/23225/29425,3600) rot0 镜像 X；M1524（15000,2050）rot90；MLC2442 北墙 2500/102500 rot0 镜像 X；
  MLC2447（63000/73800,5700）rot90。具体见 §B.1 doors 全文。」（`# surveyed`；隔墙门 INTERIOR 经确认）
- G8 窗 → U8「C1313 五樘北墙（11250/17650/33750/41250/54750 @9150，rot0）、XC1313 两樘（26250/48000 @9150）、
  无编号一樘（17650,8900）rot180；后立面门廊窗 3 樘实测：49700.2/56450.1/63200.1 @1100（FACADE，A-WIN-03）；
  后立面百叶 1 处实测：中心（87350,3349.9），洞口 1300×400，louver/NONE/paint ANSI32 s20（FACADE）。」
  （`# surveyed`；百叶结构化 E5，换算请用户确认改为实测直报）
- G9 编号规则（告知）→ U9「知道了。」（固定值＋`offset_mm: 390` D11，源实测众数）
- G10 R6 → 门 10 樘＋窗 12 樘，非空通过，无需豁免。
### 第 3 轮：屋面细部与设备（G1–G12）

- G1 屋面 → U1「不上人。」→ `roof_type=inaccessible`（`# user`，无默认必问）
- G2 坡度 → U2「5% 九处配竖三角，0.5% 十处配横三角，注记位置 19 对逐条报（见 §B.1 slopes 全文）。」
  （`# surveyed`；图面 `%%%` 写法已告知；5% 字 rotation 90°）
- G3 雨水斗 → U3「6 处实测：(7150/37200/82850/97850,8750)＋(52100/74375,4500)，镜像交错。」（`# surveyed`；A-DRAIN-01 scale 1.5）
- G4 立管 → U4「3 根，随前 3 处雨水斗。」（`# surveyed`；TG_Y 自动处理已告知；地面真管位见 SUP-RAIN-G）
- G5 溢流口 → U5「后立面基部 22 个 r75 圆，实测逐条报（19 处 y299.9＋3 处 y74.8 贴地，洞径常规）。」
  → 洞径 150（D8）；22 点位见 §B.1 overflows 全文（`# surveyed`）。
- G6 排水沟 → U6「北沟两段：西段 0–51250、东段 75100–105000；中区内天沟一条：51750–74700，中心线 Y4500；
  南沟没有；沟宽常规。」→ G2W/G2E（north）＋M1（center＋`center_mm: 4500`，R7；X 向沟给 Y）＋宽 500（D10）。
  （`# surveyed`；Grill 告知缝处断开拆条目已满足）
- G7 VRF → U7「19 台实测逐条报（含镜像/旋转）：南排 13 台 @9668.4（7570.2/8890.1/10229.9/11549.8/24497.2/28057.2/
  29377.2/38119.8/39439.8/43068.0/44390.4/50430.2/58380.2，rot0，镜像见 §B.1）；北排 6 台 @9881.4
  （83198.2/84520.4/87979.9/89302.2/95479.9/96802.2，rot180）。冷媒管 19 条实测起止逐条报（墙 stub，见 §B.1）。」
  （`# surveyed`；垫座 local(-300,+320) 规则已告知）
- G8 洁具 → U8「FIXT-01 七台实测：x16600 列 4 台（8150/6950/5750/4550）rot270 [-600,-600]、
  x20100 列 3 台（8300/7400/6400）rot90 [600,-600]；FIXT-06 一台（18600,8500）rot90 [-1,1]；
  均布三组授权公式：G1 F2(4349.4,1200,3)@x15350 rot90（A-FIXT-02）、G2 F2(19148.4,700,3)@y5580（A-FIXT-05）、
  G3 F2(6250,925,3)@x18400 rot270（A-FIXT-07，中点 calc 7175 与源 7150 差 +25 已披露，公式输入与首末值经确认）；
  另 7 台无均布结构实测单点逐条报（F02 东单台/F03 对角两台/F04 散点四台，rot/缩放见 §B.1）。」
  （calc 三组 `# calc F2`＋rotation；其余 `# surveyed`；`--pending-fixtures 0`）
- G9 消防/留洞 → U9「消防没有；C 墙 6 均布留洞没有（源无此物）；仅 3 穿墙套管 X 矩见补充表 SUP-SLEEVE。」
  → `fire_equipment=[]`（`# user`）；`reserved_holes=[]`（`# surveyed`；DFR-2 源无删表）。
- G10 散水/地坪/台阶 → U10「散水 800（源四边实测值）；地坪线画；台阶后立面 1 条（100100–104901 @y0，
  地面无表达，见 SUP-SITE-ELEV；spec 记 at [102500,0]）。」→ `apron_width_mm: 800`（`# surveyed`）、
  `ground_line: true`（D9）、`steps` 1 条（`# surveyed`）。
- G11 图题/说明 → U11「轴号注记 1~18；说明 4 条：与道路顺坡连接、水泥找平层平整度正负差相加小于 20mm、
  LOGO 及背后骨架由总包单位二次深化、具体位置由业主确定后再施工。」（`# user` 原文抄录）
- G12 告知 → U12「知道了。」（图题字高 1050/750；起止轴号注记按源尺寸 1 取 559.29/18 取 414.51，位置见 SUP-ANNO）

### 默认使用清单（9/11）

D1 戊类、D2 二级、D5 柱符号 200、D6 楼面室内地坪、D7 保温间距 51.4、D8 溢流洞径 150、D9 地坪线画、
D10 沟宽 500、D11 编号间距 390——每条已声明"常规工业建筑建议值，建议待规范确认"。
未触发 2 项：D3（用户亲口指定 1:150）、D4（无号轴适用图用户逐条指定）。
待定 null 0 项（DFR-2 删表、DFR-3 定值 800 后无待定）。

## A.4 场景 A 通过标准

1. `validate_spec.py` RESULT: PASS（含 R7/R8）。
2. 与 §B.1 spec 实质一致：checklist AC-A 一致项清单逐项对过（数据值一致；calc 组连续紧邻；
   provenance 标签一致；G3 中点 ＋25 披露在记录中）。
3. 运行记录含 33 问答摘要＋默认清单＋校验输出全文。
4. 场景 A 止于 spec，不画图（出图归场景 B）。

---
# 场景 B：结构化 Spec 全套出图验收（6 图 MCP 出图）

## B.1 输入：building-spec.yaml 全文（v0.4.0，与 benchmarks 同版 spec 逐字节一致，盲测唯一 spec 来源）

```yaml
# =============================================================================
# building-spec.yaml — workshop-annex 实例（Grill 模拟产出）
# ---------------------------------------------------------------------------
# 口头需求（一句白话，用户原话）：
#   "建一栋105米长、9米进深的单层功能车间，1:150出全套6张图，常规做法就行。"
# 收敛过程：benchmarks/workshop-annex/grill-simulation.md（三轮追问实录，v0.2.0 复验；
#   Phase 4 回填见该记录 §8：洁具 F2 9 台 + D10/D11 默认落地；
#   Phase 5 源实测重模见该记录 §9：gutters/rooms/doors/curtain/OF/VRF/pipes/fixtures/columns 全量源复刻）。
# 注释标记：# user=用户亲口确认，# Dn=默认建议（§3编号），# calc Fn=§7 公式展开（可重算），
#   # surveyed=源图实测复刻（Phase 4 16 台中无均布结构 7 台专用 + Phase 5 非均布全量改实测，见 fixtures-f2-survey.md §4 与 acceptance-evidence/repair-closeout.md）。
# 通过 skills/arch-grill/validate_spec.py R1-R6+R5b/R5c+R7/R8 校验（输出全文见运行记录）。
# =============================================================================

schema: prompt-schema
spec_version: "0.4.0"

project:
  project_name: 功能辅房  # user
  building_name: 功能车间  # user
  building_class: 戊类  # D1
  fire_rating: 二级  # D2
  floors_above_ground: 1  # user
  drawing_scale: "1:150"  # user（亲口指定，未触发 D3 默认，E3）
  sheet_set:  # user（6 张全套，顺序即验收顺序）
    - drawing: gable-elevation-2
      title: A~C 轴立面图
    - drawing: gable-elevation-1
      title: C~A 轴立面图
    - drawing: roof-plan
      title: 屋面平面图
    - drawing: rear-elevation
      title: 后立面图
    - drawing: front-elevation
      title: 1~18 轴立面图
    - drawing: ground-floor-plan
      title: 一层平面图
  length_unit: mm
  elevation_unit: m

axes_structure:
  origin:
    at_numbered_axis: "1"
    at_lettered_axis: "A"
  numbered_axes:  # user（轴网表逐条报，无 2/17 轴，用户强调"就缺这两号"）
    - id: "1"
      position_mm: 0
    - id: "3"
      position_mm: 7500
    - id: "4"
      position_mm: 15000
    - id: "5"
      position_mm: 22500
    - id: "6"
      position_mm: 30000
    - id: "7"
      position_mm: 37500
    - id: "8"
      position_mm: 45000
    - id: "9"
      position_mm: 50550
    - id: "10"
      position_mm: 52250
    - id: "11"
      position_mm: 62700
    - id: "12"
      position_mm: 73500
    - id: "13"
      position_mm: 75600
    - id: "14"
      position_mm: 82500
    - id: "15"
      position_mm: 90000
    - id: "16"
      position_mm: 97500
    - id: "18"
      position_mm: 105000
  lettered_axes:  # user
    - id: "A"
      position_mm: 0
    - id: "B"
      position_mm: 2400
    - id: "C"
      position_mm: 9000
  unnumbered_axes:  # surveyed（4 缝轴见于屋面/地面/正立面（正形）与后立面（镜像），3 轴仅地面）
    - direction: X
      position_mm: 51150
      applies_to: [roof-plan, ground-floor-plan, front-elevation, rear-elevation]
    - direction: X
      position_mm: 51650
      applies_to: [roof-plan, ground-floor-plan, front-elevation, rear-elevation]
    - direction: X
      position_mm: 74100
      applies_to: [roof-plan, ground-floor-plan, front-elevation, rear-elevation]
    - direction: X
      position_mm: 75000
      applies_to: [roof-plan, ground-floor-plan, front-elevation, rear-elevation]
    - direction: X
      position_mm: 18500
      applies_to: [ground-floor-plan]
    - direction: X
      position_mm: 60000
      applies_to: [ground-floor-plan]
    - direction: Y
      position_mm: 4500
      applies_to: [ground-floor-plan]
  columns:  # surveyed（Phase 5：源 _FZH 11 台卫生区构造柱实测；原 32 网格钢柱系角色扮演虚构，
    #   真实钢柱 38 矩见验收 prompt SUP-COLS 补充表；_FZH 插入统一 rotation 90，见 mapping §6.5；
    #   FZ3/FZ9 两台 Y 向拉伸 500 见 SUP-COLS 例外行）
    - id: FZ1
      at: [15000, 3650]
      column_type: concrete
      symbol_scale: 200
    - id: FZ2
      at: [15000, 6100]
      column_type: concrete
      symbol_scale: 200
    - id: FZ3
      at: [15150, 8500]
      column_type: steel
      symbol_scale: 200
    - id: FZ4
      at: [15300, 8900]
      column_type: steel
      symbol_scale: 200
    - id: FZ5
      at: [18500, 3650]
      column_type: steel
      symbol_scale: 200
    - id: FZ6
      at: [18500, 5700]
      column_type: steel
      symbol_scale: 200
    - id: FZ7
      at: [18500, 8900]
      column_type: steel
      symbol_scale: 200
    - id: FZ8
      at: [22200, 8900]
      column_type: steel
      symbol_scale: 200
    - id: FZ9
      at: [22350, 8500]
      column_type: steel
      symbol_scale: 200
    - id: FZ10
      at: [22500, 3650]
      column_type: concrete
      symbol_scale: 200
    - id: FZ11
      at: [22500, 5700]
      column_type: steel
      symbol_scale: 200
  beams: []  # user（无）
  bracings: []  # user（无）

elevations:
  levels:  # user（逐条报；后立面缺 -0.150 用户确认"按图绘制不补"）
    - key: outdoor_ground
      value_m: -0.150
      label: 室外地坪
    - key: indoor_floor
      value_m: 0.000
      label: 室内地坪
    - key: sanitary_low1
      value_m: -0.020
      label: 卫生间降板一
    - key: sanitary_low2
      value_m: -0.008
      label: 卫生间降板二
    - key: rail_4700
      value_m: 4.700
      label: 连廊栏杆
    - key: eaves_front
      value_m: 5.300
      label: 檐口（正/后立面）
    - key: eaves_gable
      value_m: 5.400
      label: 檐口（山墙）
    - key: parapet_top
      value_m: 6.000
      label: 女儿墙顶
  facade_axis_lines: {}  # user（自动生成）

zones_envelope:
  rooms:  # surveyed（Phase 5 源房名标签实测重模：6 车间 + 门廊 + 3 卫生 = 10 间；
    #   名称/位置按地面图房名原文复刻；连廊地面无标签故删；房名精确坐标见验收 prompt SUP-ROOM）
    - name: 车间1  # surveyed 地面房名 (6448.7, 6119.5)+1 (7498.7, 6119.5)
      bounds: {from_numbered_axis: "1", to_numbered_axis: "4", from_lettered_axis: A, to_lettered_axis: C}
      floor_level_key: indoor_floor
      fire_note: REF
      label_height: 750
    - name: 车间a  # surveyed 地面房名 (23101.0, 6090.6)+a (24151.0, 6090.6)
      bounds: {from_numbered_axis: "4", to_numbered_axis: "6", from_lettered_axis: B, to_lettered_axis: C}
      floor_level_key: indoor_floor
      fire_note: ""
      label_height: 750
    - name: 车间b  # surveyed 地面房名 (26127.2, 6090.6)+b (27177.2, 6090.6)
      bounds: {from_numbered_axis: "5", to_numbered_axis: "6", from_lettered_axis: B, to_lettered_axis: C}
      floor_level_key: indoor_floor
      fire_note: REF
      label_height: 750
    - name: 车间c  # surveyed 地面房名 (29912.5, 6090.6)+c (30962.5, 6090.6)
      bounds: {from_numbered_axis: "5", to_numbered_axis: "7", from_lettered_axis: B, to_lettered_axis: C}
      floor_level_key: indoor_floor
      fire_note: ""
      label_height: 750
    - name: 车间1  # surveyed 地面房名 (40680.6, 6119.5)+1 (41730.6, 6119.5)；与首间重名系源复刻（疑源笔误，不擅改）
      bounds: {from_numbered_axis: "6", to_numbered_axis: "9", from_lettered_axis: A, to_lettered_axis: C}
      floor_level_key: indoor_floor
      fire_note: REF
      label_height: 750
    - name: 车间2  # surveyed 地面房名 (92241.7, 5439.2)+2 (93291.7, 5439.2)
      bounds: {from_numbered_axis: "14", to_numbered_axis: "18", from_lettered_axis: A, to_lettered_axis: C}
      floor_level_key: indoor_floor
      fire_note: REF
      label_height: 750
    - name: 门廊  # surveyed 地面房名 (68647.2, 4787.5)
      bounds: {from_numbered_axis: "11", to_numbered_axis: "12", from_lettered_axis: B, to_lettered_axis: C}
      floor_level_key: indoor_floor
      fire_note: ""
      label_height: 750
    - name: 男卫  # surveyed 地面房名 (17043.1, 7594.0)
      bounds: {from_numbered_axis: "4", to_numbered_axis: "5", from_lettered_axis: B, to_lettered_axis: C}
      floor_level_key: sanitary_low1
      fire_note: ""
      label_height: 525
    - name: 女卫  # surveyed 地面房名 (20776.8, 7657.2)（标签在 4–5 轴内，原 5–6 错）
      bounds: {from_numbered_axis: "4", to_numbered_axis: "5", from_lettered_axis: B, to_lettered_axis: C}
      floor_level_key: sanitary_low1
      fire_note: ""
      label_height: 525
    - name: 盥洗室  # surveyed 地面房名 (19203.1, 4761.4)（标签/洁具在 B–C，原 A–B 错）
      bounds: {from_numbered_axis: "4", to_numbered_axis: "5", from_lettered_axis: B, to_lettered_axis: C}
      floor_level_key: sanitary_low2
      fire_note: ""
      label_height: 525
  exterior_walls:  # user（4 段通长 + 保温岩棉 D7）
    - id: W-S1
      along: south
      from_mm: 0
      to_mm: 105600
      base_line_mm: 0
      insulation: {material: 岩棉板, hatch_spacing_mm: 51.4}
    - id: W-N1
      along: north
      from_mm: 0
      to_mm: 105600
      base_line_mm: 9000
      insulation: {material: 岩棉板, hatch_spacing_mm: 51.4}
    - id: W-W1
      along: west
      from_mm: 0
      to_mm: 9000
      base_line_mm: 0
      insulation: {material: 岩棉板, hatch_spacing_mm: 51.4}
    - id: W-E1
      along: east
      from_mm: 0
      to_mm: 9000
      base_line_mm: 105000
      insulation: {material: 岩棉板, hatch_spacing_mm: 51.4}
  partition_walls:  # surveyed（Phase 5：PW1/PW3/PW4 三条实测；PW2（Y5700 x60–75k 横墙）源中无此墙
    #   （仅 MLC2447 两门框竖桩），原 PW2 系虚构删除；隔墙真分段见 SUP-WALLS，spec 存语义中线）
    - id: PW1
      from: [15000, 3600]
      to: [30000, 3600]
    - id: PW3
      from: [18500, 2400]
      to: [18500, 9000]
    - id: PW4
      from: [22500, 2400]
      to: [22500, 9000]
  curtain_walls:  # surveyed（Phase 5：南侧竖挺系东西两端簇 5+6 @Y-335 + 2 游离，
    #   原 F2(5000,9500,11) 均布虚构删除；南排 rotation 180；135 系源图外残留复刻；
    #   MULL-02 缝柱 7 台补入 CW3；MQ1/MQ2 系东西簇幕墙编号见 SUP-TAG）
    - id: CW1
      kind: mullion_row
      block: A-CUR-MULL-01
      instances:
        - {at: [1500, -335], scale: [-1, 1], rotation: 180}
        - {at: [3000, -335], scale: [-1, 1], rotation: 180}
        - {at: [4500, -335], scale: [-1, 1], rotation: 180}
        - {at: [6000, -335], scale: [-1, 1], rotation: 180}
        - {at: [7467.5, -335], scale: [-1, 1], rotation: 180}
        - {at: [82532.5, -335], scale: [-1, 1], rotation: 180}
        - {at: [84000, -335], scale: [-1, 1], rotation: 180}
        - {at: [85500, -335], scale: [-1, 1], rotation: 180}
        - {at: [87000, -335], scale: [-1, 1], rotation: 180}
        - {at: [88500, -335], scale: [-1, 1], rotation: 180}
        - {at: [89967.5, -335], scale: [-1, 1], rotation: 180}
        - {at: [51550, 2367.5], scale: [1, 1], rotation: 270}
        - {at: [-321.2, -321.2], scale: [-1, 1], rotation: 135}
    - id: CW2
      kind: entry
      block: A-ENTRY-01
      instances:
        - {at: [7150, 0], scale: [1, 1]}
        - {at: [107150, 0], scale: [1, 1]}
    - id: CW3
      kind: mullion_row
      block: A-CUR-MULL-02
      instances:  # surveyed 伸缩缝缝柱 7 台（rot0）
        - {at: [51517.5, 9300], scale: [1, 1]}
        - {at: [51682.5, 2400], scale: [1, 1]}
        - {at: [51682.5, 9300], scale: [1, 1]}
        - {at: [74667.5, 0], scale: [1, 1]}
        - {at: [74667.5, 9300], scale: [1, 1]}
        - {at: [74832.5, 0], scale: [1, 1]}
        - {at: [74832.5, 9300], scale: [1, 1]}
  finish_notes:  # user（6 条原文，Grill 按墙面归纳拼合经确认）
    - text: 0.6mm厚750型闪银色压型钢板+预辊涂氟碳漆金属粉
      applies_to: all
    - text: 65mm宽厚闪银色彩钢板收边
      applies_to: all
    - text: 2.5mm厚深灰彩钢板收边RAL7024
      applies_to: all
    - text: 厚深灰色铝板边框，厚深灰色铝板合金扣盖（金属盖板、上下框）
      applies_to: CW1
    - text: 灰蓝色中空钢化LOW-E玻璃
      applies_to: CW1
    - text: 3mm厚深灰色铝单板
      applies_to: all

openings:
  doors:  # surveyed（Phase 5：10 樘插入 (rot,scale) 源实测重算精确网，见 repair-closeout G8；
    #   DFR-1 闭环：MQ1/MQ2 系东西端幕墙编号（归属 CW1-west/east），MD1824 系盥洗室隔墙 U 口编号，
    #   3 编号按 SUP-TAG 画独立 TEXT（线洞口 schema 表达仍缺，后票扩展，Phase 5 不阻塞））
    - mark: M1024
      width_mm: 1000
      block: A-DOR-01
      instances:
        - {at: [18500, 4350], mirror_x: false, mirror_y: true, rotation: 270, wall_ref: INTERIOR}
        - {at: [21798.8, 5700], mirror_x: false, mirror_y: false, rotation: 0, wall_ref: INTERIOR}
    - mark: NONE_1
      width_mm: 1050
      block: A-DOR-01
      instances:
        - {at: [25825, 3600], mirror_x: true, mirror_y: false, rotation: 0, wall_ref: INTERIOR}
        - {at: [23225, 3600], mirror_x: true, mirror_y: false, rotation: 0, wall_ref: INTERIOR}
        - {at: [29425, 3600], mirror_x: true, mirror_y: false, rotation: 0, wall_ref: INTERIOR}
    - mark: M1524
      width_mm: 1500
      block: A-DOR-02
      instances:
        - {at: [15000, 2050], mirror_x: true, mirror_y: false, rotation: 90, wall_ref: INTERIOR}
    - mark: MLC2442
      width_mm: 2400
      block: A-DOR-02
      instances:
        - {at: [2500, 9150], mirror_x: true, mirror_y: false, rotation: 0, wall_ref: W-N1}
        - {at: [102500, 9150], mirror_x: true, mirror_y: false, rotation: 0, wall_ref: W-N1}
    - mark: MLC2447
      width_mm: 2400
      block: A-DOR-02
      instances:
        - {at: [63000, 5700], mirror_x: false, mirror_y: true, rotation: 90, wall_ref: INTERIOR}
        - {at: [73800, 5700], mirror_x: false, mirror_y: false, rotation: 90, wall_ref: INTERIOR}
  windows:  # user（5 组 12 樘；BL1 百叶 E5 结构化：louver/NONE/paint_spec，R5b）
    - mark: C1313
      width_mm: 1300
      kind: casement
      block: A-WIN-01
      instances:
        - {at: [11250, 9150], rotation: 0, wall_ref: W-N1}
        - {at: [17650, 9150], rotation: 0, wall_ref: W-N1}
        - {at: [33750, 9150], rotation: 0, wall_ref: W-N1}
        - {at: [41250, 9150], rotation: 0, wall_ref: W-N1}
        - {at: [54750, 9150], rotation: 0, wall_ref: W-N1}
    - mark: XC1313
      width_mm: 1300
      kind: casement
      block: A-WIN-01
      instances:
        - {at: [26250, 9150], rotation: 0, wall_ref: W-N1}
        - {at: [48000, 9150], rotation: 0, wall_ref: W-N1}
    - mark: NONE_W1
      width_mm: 1300
      kind: casement
      block: A-WIN-02
      instances:
        - {at: [17650, 8900], rotation: 180, wall_ref: W-N1}
    - mark: MC1
      width_mm: 1300
      kind: curtain_window
      block: A-WIN-03
      instances:  # surveyed 后立面 3 樘实测（原 F2(20000,30000,3) 均布虚构删除）
        - {at: [49700.2, 1100], rotation: 0, wall_ref: FACADE}
        - {at: [56450.1, 1100], rotation: 0, wall_ref: FACADE}
        - {at: [63200.1, 1100], rotation: 0, wall_ref: FACADE}
    - mark: BL1  # surveyed 后立面百叶实测洞口中心（外框 86700–88000 × 3149.9–3549.9；原 10~11 轴换算虚构删除）
      width_mm: 1300
      kind: louver
      block: NONE
      paint_spec: {pattern: ANSI32, scale: 20}  # surveyed（源 A-百叶 ANSI32 s20 实测值）
      instances:
        - {at: [87350, 3349.9], rotation: 0, wall_ref: FACADE}
  label_rule:
    style: _TCH_WINDOW
    height: 446.25
    placement: above_opening_centered
    offset_mm: 390  # D11（源 3 处众数 390，编号基线至洞口上沿）

roof_drainage:
  roof_type: inaccessible  # user（不上人屋面）
  slopes:  # user（19 对逐条报：5% 竖三角 ×9 + 0.5% 横三角 ×10）
    - {value_percent: 5, triangle_orientation: vertical, label_at: [78687, 3081]}
    - {value_percent: 5, triangle_orientation: vertical, label_at: [10700, 3081]}
    - {value_percent: 5, triangle_orientation: vertical, label_at: [26103, 3081]}
    - {value_percent: 5, triangle_orientation: vertical, label_at: [41130, 3081]}
    - {value_percent: 5, triangle_orientation: vertical, label_at: [92975, 3081]}
    - {value_percent: 5, triangle_orientation: vertical, label_at: [59055, 1447]}
    - {value_percent: 5, triangle_orientation: vertical, label_at: [70032, 1447]}
    - {value_percent: 5, triangle_orientation: vertical, label_at: [59055, 7036]}
    - {value_percent: 5, triangle_orientation: vertical, label_at: [70032, 7036]}
    - {value_percent: 0.5, triangle_orientation: horizontal, label_at: [10629, 8915]}
    - {value_percent: 0.5, triangle_orientation: horizontal, label_at: [2682, 8915]}
    - {value_percent: 0.5, triangle_orientation: horizontal, label_at: [41529, 8938]}
    - {value_percent: 0.5, triangle_orientation: horizontal, label_at: [33582, 8938]}
    - {value_percent: 0.5, triangle_orientation: horizontal, label_at: [55393, 4664]}
    - {value_percent: 0.5, triangle_orientation: horizontal, label_at: [70282, 4664]}
    - {value_percent: 0.5, triangle_orientation: horizontal, label_at: [86529, 8938]}
    - {value_percent: 0.5, triangle_orientation: horizontal, label_at: [78582, 8938]}
    - {value_percent: 0.5, triangle_orientation: horizontal, label_at: [101889, 8938]}
    - {value_percent: 0.5, triangle_orientation: horizontal, label_at: [93942, 8938]}
  drains:  # user（6 处逐条报；镜像 F4 奇偶交错经确认）
    - {id: RD1, at: [7150, 8750], mirror_y: false}
    - {id: RD2, at: [37200, 8750], mirror_y: true}
    - {id: RD3, at: [82850, 8750], mirror_y: false}
    - {id: RD4, at: [97850, 8750], mirror_y: true}
    - {id: RD5, at: [52100, 4500], mirror_y: false}
    - {id: RD6, at: [74375, 4500], mirror_y: true}
  downspouts:  # user（3 根，随前 3 处雨水斗）
    - {id: DP1, at: [7150, 8750]}
    - {id: DP2, at: [37200, 8750]}
    - {id: DP3, at: [82850, 8750]}
  overflows:  # surveyed（Phase 5：后立面基部 22 圆 r75 实测，19 处 y299.9 + 3 处 y74.8（贴地）；
    #   原 F2(2500,4750,22)@y4900 檐口均布虚构删除；洞径 150 保持 D8）
    - {id: OF1, at: [6750.3, 74.8], diameter_mm: 150}
    - {id: OF2, at: [8300.1, 299.9], diameter_mm: 150}
    - {id: OF3, at: [9600.1, 299.9], diameter_mm: 150}
    - {id: OF4, at: [15800.1, 299.9], diameter_mm: 150}
    - {id: OF5, at: [17100.1, 299.9], diameter_mm: 150}
    - {id: OF6, at: [20400.1, 299.9], diameter_mm: 150}
    - {id: OF7, at: [21700.1, 299.9], diameter_mm: 150}
    - {id: OF8, at: [46540.2, 299.9], diameter_mm: 150}
    - {id: OF9, at: [54490.2, 299.9], diameter_mm: 150}
    - {id: OF10, at: [59700.3, 74.8], diameter_mm: 150}
    - {id: OF11, at: [60529.9, 299.9], diameter_mm: 150}
    - {id: OF12, at: [61779.9, 299.9], diameter_mm: 150}
    - {id: OF13, at: [65710.0, 299.9], diameter_mm: 150}
    - {id: OF14, at: [66960.0, 299.9], diameter_mm: 150}
    - {id: OF15, at: [75400.1, 299.9], diameter_mm: 150}
    - {id: OF16, at: [76850.1, 299.9], diameter_mm: 150}
    - {id: OF17, at: [80400.1, 299.9], diameter_mm: 150}
    - {id: OF18, at: [93580.1, 299.9], diameter_mm: 150}
    - {id: OF19, at: [94830.1, 299.9], diameter_mm: 150}
    - {id: OF20, at: [96030.1, 299.9], diameter_mm: 150}
    - {id: OF21, at: [97280.1, 299.9], diameter_mm: 150}
    - {id: OF22, at: [98250.3, 74.8], diameter_mm: 150}
  gutters:  # surveyed（Phase 5 屋面沟真相：南沟源中无（删 G1）；北沟仅东西两段（缝处断开）；
    #   中区内天沟（y4250/4750，斗 y4500 居中）补 M1；D10 沟宽 500 保持）
    - {id: G2W, along: north, from_mm: 0, to_mm: 51250, width_mm: 500}
    - {id: G2E, along: north, from_mm: 75100, to_mm: 105000, width_mm: 500}
    - {id: M1, along: center, center_mm: 4500, from_mm: 51750, to_mm: 74700, width_mm: 500}

equipment_annotations:
  hvac_outdoor_units:  # surveyed（Phase 5：19 台成对非均布实测，原双排 F2 均布虚构删除；
    #   北排 6 台 rotation 180；mirror_x 按源逐台；垫座规则见 mapping §6.5）
    - {at: [7570.2, 9668.4], mirror_x: false}
    - {at: [8890.1, 9668.4], mirror_x: false}
    - {at: [10229.9, 9668.4], mirror_x: true}
    - {at: [11549.8, 9668.4], mirror_x: true}
    - {at: [24497.2, 9668.4], mirror_x: false}
    - {at: [28057.2, 9668.4], mirror_x: false}
    - {at: [29377.2, 9668.4], mirror_x: false}
    - {at: [38119.8, 9668.4], mirror_x: true}
    - {at: [39439.8, 9668.4], mirror_x: true}
    - {at: [43068.0, 9668.4], mirror_x: false}
    - {at: [44390.4, 9668.4], mirror_x: false}
    - {at: [50430.2, 9668.4], mirror_x: false}
    - {at: [58380.2, 9668.4], mirror_x: false}
    - {at: [83198.2, 9881.4], mirror_x: true, rotation: 180}
    - {at: [84520.4, 9881.4], mirror_x: true, rotation: 180}
    - {at: [87979.9, 9881.4], mirror_x: false, rotation: 180}
    - {at: [89302.2, 9881.4], mirror_x: false, rotation: 180}
    - {at: [95479.9, 9881.4], mirror_x: false, rotation: 180}
    - {at: [96802.2, 9881.4], mirror_x: false, rotation: 180}
  hvac_pipes:  # surveyed（Phase 5：19 条墙 stub 实测（起止 verbatim），原 F3 随外机虚构删除；
    #   管位与外机不同 x（±60~220 偏）且顶端不接机；24600/28150/29600 三管穿墙配套管 X 矩见 SUP-SLEEVE）
    - {from: [7720, 8979.9], to: [7720, 9588.4]}
    - {from: [8970, 8979.9], to: [8970, 9573.4]}
    - {from: [10170, 8979.9], to: [10170, 9573.4]}
    - {from: [11420, 8979.9], to: [11420, 9588.4]}
    - {from: [24600, 9573.4], to: [24600, 8840.1]}
    - {from: [28150, 9573.4], to: [28150, 8840.1]}
    - {from: [29600, 9588.4], to: [29600, 8840.1]}
    - {from: [38040.1, 8979.9], to: [38040.1, 9573.4]}
    - {from: [39290.1, 8979.9], to: [39290.1, 9588.4]}
    - {from: [43220.2, 8979.9], to: [43220.2, 9588.4]}
    - {from: [44470.2, 8979.9], to: [44470.2, 9588.4]}
    - {from: [50509.9, 8929.9], to: [50509.9, 9588.4]}
    - {from: [58459.9, 8929.9], to: [58459.9, 9588.4]}
    - {from: [83300, 9591.4], to: [83300, 8982.9]}
    - {from: [84600, 9591.4], to: [84600, 8997.9]}
    - {from: [87900, 9591.4], to: [87900, 8997.9]}
    - {from: [89200, 9591.4], to: [89200, 8982.9]}
    - {from: [95400, 9591.4], to: [95400, 8997.9]}
    - {from: [96700, 9591.4], to: [96700, 8982.9]}
  plumbing_fixtures:  # surveyed（Phase 5：24 台插入 (rot,scale) 源实测重算；FIXT-01 列内统一（x16600 全 rot270 [-600,-600]，
    #   x20100 全 rot90 [600,-600]），原 F4 交错虚构删除；F02/F07/G3 中点 +25 披露保持；PENDING 0）
    - {block: A-FIXT-01, at: [16600, 8150], scale: [-600, -600], rotation: 270}
    - {block: A-FIXT-01, at: [16600, 6950], scale: [-600, -600], rotation: 270}
    - {block: A-FIXT-01, at: [16600, 5750], scale: [-600, -600], rotation: 270}
    - {block: A-FIXT-01, at: [16600, 4550], scale: [-600, -600], rotation: 270}
    - {block: A-FIXT-01, at: [20100, 8300], scale: [600, -600], rotation: 90}
    - {block: A-FIXT-01, at: [20100, 7400], scale: [600, -600], rotation: 90}
    - {block: A-FIXT-01, at: [20100, 6400], scale: [600, -600], rotation: 90}
    - {block: A-FIXT-06, at: [18600, 8500], scale: [-1, 1], rotation: 90}
    # calc F2(4349.4,1200,3) G1 西列蹲位 x=15350（首末实测 .35 取 1 位，舍入 0.05；源 rot90）
    - {block: A-FIXT-02, at: [15350, 4349.4], scale: [1, 1], rotation: 90}
    - {block: A-FIXT-02, at: [15350, 5549.4], scale: [1, 1], rotation: 90}
    - {block: A-FIXT-02, at: [15350, 6749.4], scale: [1, 1], rotation: 90}
    # calc F2(19148.4,700,3) G2 盥洗小便排 y=5580（首末实测 .37 取 1 位，舍入 0.03）
    - {block: A-FIXT-05, at: [19148.4, 5580], scale: [1, 1]}
    - {block: A-FIXT-05, at: [19848.4, 5580], scale: [1, 1]}
    - {block: A-FIXT-05, at: [20548.4, 5580], scale: [1, 1]}
    # calc F2(6250,925,3) G3 中列蹲位 x=18400（首末实测；中点 calc 7175 与源 7150 差 +25，见 survey §3；源 rot270）
    - {block: A-FIXT-07, at: [18400, 6250], scale: [1, 1], rotation: 270}
    - {block: A-FIXT-07, at: [18400, 7175], scale: [1, 1], rotation: 270}
    - {block: A-FIXT-07, at: [18400, 8100], scale: [1, 1], rotation: 270}
    # surveyed 实测单点 7 台（无均布结构，与上 9 台 calc 均布位区分；来源见 fixtures-f2-survey.md §2/§4）
    - {block: A-FIXT-02, at: [18850, 6299.4], scale: [1, 1], rotation: 90}  # surveyed 地面.dxf/建-洁具/$plan$00002878（东单台，量取 6299.35 取 1 位；源 rot90）
    - {block: A-FIXT-03, at: [15100, 7900], scale: [-1, -1]}  # surveyed 地面.dxf/建-洁具/$plan$00002826（西列顶格；源 rot0）
    - {block: A-FIXT-03, at: [18600, 7300], scale: [-1, -1]}  # surveyed 地面.dxf/建-洁具/$plan$00002826（东区；源 rot180 [1,1]，等价网 rot0 [-1,-1]）
    - {block: A-FIXT-04, at: [32500, 4873.7], scale: [0.8, 0.8], rotation: 270}  # surveyed 地面.dxf/建-洁具/JC$lvtry$00000171（车间二管井孤台，量取 4873.67 取 1 位；源 rot270）
    - {block: A-FIXT-04, at: [20300, 8650], scale: [-1, 1]}  # surveyed 地面.dxf/建-洁具/JC$lvtry$00000171（东顶；源 rot180）
    - {block: A-FIXT-04, at: [19850, 5075], scale: [0.8, 0.8], rotation: 270}  # surveyed 地面.dxf/建-洁具/JC$lvtry$00000171（盥洗区；源 rot270）
    - {block: A-FIXT-04, at: [18300, 8500], scale: [-1, 1]}  # surveyed 地面.dxf/建-洁具/JC$lvtry$00000171（中顶；源 rot180）
  fire_equipment: []  # user（无）
  reserved_holes:  # surveyed（Phase 5：源 C 墙无 6 均布留洞，原 F2(10000,17000,6) 虚构删除；
    #   真实洞口仅 3 穿墙套管 X 矩（24600/28150/29600，150×400）见 SUP-SLEEVE 补充表；
    #   DFR-2 闭环方式变更：非"等用户定尺寸"，系"源无此物"删表（见 repair-closeout G4））
    []
  site:
    apron_width_mm: 800  # surveyed（Phase 5：散水四边均宽 800 实测：南 -300→-1100、北 9300→10100、东 105300→106100、西 -300→-1100；DFR-3 闭环）
    ground_line: true  # D9
    steps:  # user（后立面台阶 1 条；地面图无表达，后立面按 SUP-STAIR 画 100100.4–104900.5 @y0）
      - {at: [102500, 0]}
  title_rule:
    main_height: 1050
    scale_height: 750
    axis_range_note: 1~18  # user
  general_notes:  # user（4 条原文抄录；E5：百叶已回 windows 结构化，不再放注记）
    - text: 与道路顺坡连接
      sheet: ground-floor-plan
    - text: 水泥找平层平整度正负差相加小于20mm
      sheet: ground-floor-plan
    - text: LOGO及背后骨架由总包单位二次深化
      sheet: front-elevation
    - text: 具体位置由业主确定后再施工
      sheet: front-elevation
```

```

## B.2 出图指令（arch-draw 标准作业＋验收补充）

1. 读约束：`prompt-schema.*`、`mapping-schema.*`、`arch-review/SKILL.md`、`rules/AGENTS.md`、本文件 §B.1＋§B.4。
2. 提 spec（先于一切脚本）：`sed -n '147,707p' acceptance-prompt.md > outputs/blind-tmp/spec-from-prompt.yaml`
   （§B.1 fence 行 146/708 之内 561 行）；校验 `sha256sum` 须为
   `094885c4a978a6fb5991cbbfa71e5ed5353be8cba9bf1f7ae0aaaca59e91e277`（不符即停）；
   嗣后三脚本与 `--spec` 一律读此文件（禁读 benchmarks 内 yaml；协调方 byte-diff 日志见
   `acceptance-evidence/spec-extract-diff.log`）。
3. 按 arch-draw SKILL 五步执行：①三脚本（validate/anchor/review_spec）全 PASS（WARN/SKIP 入记录），
   `anchor.json` 落盘（以上读步骤 2 文件）；② MCP `open template.dxf` 按 S1–S7 分层绘制（坐标源＝anchor 表＋§B.4 SUP 表，
   不得心算坐标；S4 填充按各 SUP 表 nominal 图案/比例/角度初画）；③高密度图元 `script` 批量（生成数＝表项数，差一即停）；④ CP1–CP4 联动 arch-review
   （inspect＋render＋`review_drawing.py --spec <步骤2文件> --sheet <英文图名>`，FAIL 即停修图）；⑤ `gate1.py` 自查＋`save outputs/<英文>.dxf`；
   ⑥ 填充补偿（SUP-HATCH-FIX）：save 后按表定位→`hatchedit`→复跑 gate1＋info＋xdiff（仍 PASS）→按 render-windows 重渲染。
   全图顺序：初画→save→定位→hatchedit→复验→重渲染（FIX 在 save 后、与 S4 初画分离）。
4. 六图按 §0.4 顺序逐图出，每图独立 `open template.dxf` 新起（余图同此）。
5. SUP 表执行：逐行打勾（生成数＝行数）；SUP 与 anchor/spec 冲突 → 停并挂审（记入记录，按 §0.7 保守继续）。
6. 特殊口径：①后立面轴号按镜像公式，内容 x verbatim；②各图 Y 偏移按 SUP-OFFSET；
   ③ 5%%% 字 rotation 90°、0.5%%% rotation 0°；④ BL1 线框按 SUP-ELEV-REAR，hatch 按 spec paint_spec 打在框内；
   ⑤ MC1 块按 spec，7 窗线套按 SUP-ELEV-REAR（含 MC1 三处）；⑥ spec partitions/exterior 为语义中线，
   真分段按 SUP-WALLS；⑦ FACADE/无 mark 不编号；⑧ R5 图面复核时 S-COLS 矩形/隔墙分段以 SUP 表为准（非 spec 行）。
7. 边画边校记录、WARN 聚合、`run-<图>.log` 落盘要求见 arch-draw/review SKILL。

## B.3 场景 B 通过标准

1. 门禁一：6 图 `gate1.py` 全 PASS＋`info` 零跳过零警告＋跨图 xdiff `XDIFF: PASS`（见 arch-draw SKILL P-0MM 命令）。
2. 门禁二：6 图边画边校记录完整（画前参数校核＋画中画后校核＋Render 自检 R1–R6）。
3. 门禁三：三联视觉对比（§B.4 同视口渲染＋`assets/scripts/` 三联脚本）逐项达标（见 checklist 逐图清单）。
4. 门禁四：本场景执行全程遵守 §0.1 红线（记录备查）。

## B.4 实例补充表 SUP（与 anchor 表同等效力；逐行打勾；单位 mm，字高详见各表）

> 来源：源实测（方法见 `acceptance-evidence/repair-closeout.md` §9 可复跑机查；命令→SUP 对照：屋面 Line/Polyline/Circle→SUP-ROOF/ROOF-RAIN/ROOF-STRIP/SUP-AXIS，地面 Insert→SUP-WALLS/COLS/COLS-CAP/TAG/FIXT-LINES/CW/VRF/SLEEVE/SITE-G/G-MISC，地面 Text→SUP-ROOM/TAG/ANNO-GROUND，后立面 Text/Circle→SUP-ELEV-REAR/ANNO-REAR/DIMS，前立面 Spline→SUP-SPLINE/ELEV-FRONT，三脚本→§B.1 spec）。图层均为标准英文层。
> SUP-AXIS / SUP-OFFSET / SUP-ROOM 先行（全图共用），余下按图分组。

### SUP-OFFSET 各图 Y 偏移（高程→图面 Y：图面Y ＝ 高程mm ＋ 偏移）

| 图 | 偏移 | 说明 |
|---|---|---|
| gable-elevation-2 | −25760.4 | ±0.000 落 y−25760.4（源 verbatim） |
| gable-elevation-1 | ＋200 | ±0.000 落 y200（源 verbatim） |
| roof-plan | 0（平面坐标） | — |
| rear-elevation | 0（高程直读） | 后立面缺 −150 轴线，按源不补 |
| front-elevation | 0（高程直读） | — |
| ground-floor-plan | 0（平面坐标） | — |


### SUP-AXIS 气泡/连线/分段轴（S1 执行）

| 图 | 气泡（id@中心，Ø1200，A-AXIS-NUM，attribs A=号） | 连线（A-AXIS-NUM，网格→泡边全长） |
|---|---|---|
| gable-elevation-2 | A@(0,-30936.3)、C@(9000,-30936.3) | A：(0,-27612.5)→(0,-30336.3)；C：(9000,-27612.5)→(9000,-30336.3)；A 长轴线 (0,-18397.8)→(0,-28960.4)（源 DOTE，画 Continuous 落 A-AXIS-NUM）；C 无长线（源如此） |
| gable-elevation-1 | C@(0,-4975.9)、A@(9000,-4975.9) | (9000.0,-1652.2)->(9000.0,-4375.9)；(-0.0,-1652.2)->(-0.0,-4375.9)；无 DOTE 长线（与山墙2不同，源如此） |
| roof-plan | 数字 1/3–16/18@(x,-4089.5)（16 气泡全有，含 9/10/12/13）；字母 A/B/C@(-3323.7,0/2400/9000) | AD 竖线 16：数字 12（x0/7500/15000/22500/30000/37500/45000/62700/82500/90000/97500/105000，无 50550/52250/73500/75600！Y0–9000）＋无号 4（51150/51650/74100/75000，Y0–9000）；连线 12＋4＋4 stub（(50974.3,-3665.2)→(51150,-3489.5)、(51825.7,-3665.2)→(51650,-3489.5)、(73924.3,-3665.2)→(74100,-3489.5)、(75175.7,-3665.2)→(75000,-3489.5)；9/10/12/13 无连线，源如此）＋字母 3（(0,y)→(-2723.7,y)） |
| ground-floor-plan | 数字 16@(x,-4089.5)（全有）；字母 3@(x=-3323.8) | AD 竖线 18：上之 12＋4＋X18500（y2799.1–9000）＋X60000（y4300–9000）；连线 11（缺 x0/50550/52250/73500/75600 五条，源如此不补）＋4 无号＋4 stub（同屋面坐标）＋3 字母（(0,y)→(-2723.8,y)，A 轴(y0)连线有！） |
| front-elevation | 16 数字@(x,-5818.1)（x=轴表，无 2/17） | (x,-1728.6)→(x,-5218.1)（16 条）＋无号 stub 4（(50974.3,-5393.8)→(51150,-5218.1)、(51825.7,-5393.8)→(51650,-5218.1)、(73924.3,-5393.8)→(74100,-5218.1)、(75175.7,-5393.8)→(75000,-5218.1)） |
| rear-elevation | 18 个@(mirror_x,-5855.3)（7 轴@(67500.1,-5712.7) 特例）；mirror_x=105000-plan_x：18@0.1、17@5000.1、16@7500.1、15@15000.1、14@22500.1、13@29400.1、12@31500.1、11@42300.1、10@52750.1、9@54450.1、8@60000.1、7@67500.1、6@75000.1、5@82500.1、4@90000.1、3@97500.1、2@100000.1、1@105000.1 | (x,-1765.8)→(x,-5255.3)（18 条）＋斜 stub 4 组（(29824.4,-5431)→(30000.1,-5255.3)、(31075.8,-5431)→(30900.1,-5255.3)、(53174.4,-5431)→(53350.1,-5255.3)、(54025.8,-5431)→(53850.1,-5255.3)） |

轴线跨度（逐字执行，不得外延；分段轴不通长）：屋面数字竖线 12（x0/7500/15000/22500/30000/37500/45000/62700/82500/90000/
97500/105000，无 50550/52250/73500/75600！Y0–9000）＋无号 4（Y0–9000）、字母横线 Y0/2400/9000 ×X0–105000；
地面上之 12＋4＋X18500（y2799.1–9000）＋X60000（y4300–9000）、横线 Y0/2400/9000 ×X0–105000＋Y4500 两段
（x0–7500 与 x97500–105000）；
正立面横线 Y-150/0/5300 ×x0–105000.3、竖线 x0/51150/51650/62700/74100/75000/105000 ×Y-150–5300；
后立面横线 Y0/Y5300 ×x0–105000.3、竖线 x0/30000/30900/42300/53350/53850/105000 ×Y0–5300；
山墙无 AD 轴线。


### SUP-ROOM 房名/图名坐标（S6 执行，A-ANNO-ROOM Color40，字高注记）

地面（10 间，橙字；戊类/耐火注记 4 对白字 525 落 A-ANNO-TEXT 同步绘制）：
| 房名 | 首字坐标 | 字高 | 戊类/耐火对 |
|---|---|---|---|
| 车间＋1（西） | 车间@(6448.7,6119.5)、1@(7498.7,6119.5) | 750 | （戊类@(5312.2,5380.0)、耐火等级二级）@(6700.5,5380.0) |
| 车间＋a | 车间@(23101.0,6090.6)、a@(24151.0,6090.6) | 750 | — |
| 车间＋b | 车间@(26127.2,6090.6)、b@(27177.2,6090.6) | 750 | （戊类@(24999.6,5397.8)、耐火等级二级）@(26388.0,5397.8) |
| 车间＋c | 车间@(29912.5,6090.6)、c@(30962.5,6090.6) | 750 | — |
| 车间＋1（中） | 车间@(40680.6,6119.5)、1@(41730.6,6119.5) | 750 | （戊类@(39544.1,5380.0)、耐火等级二级）@(40932.5,5380.0) |
| 车间＋2 | 车间@(92241.7,5439.2)、2@(93291.7,5439.2) | 750 | （戊类@(91105.2,4699.7)、耐火等级二级）@(92493.5,4699.7) |
| 门廊 | @(68647.2,4787.5) | 750 | — |
| 男卫 | @(17043.1,7594.0) | 525 | — |
| 女卫 | @(20776.8,7657.2) | 525 | — |
| 盥洗室 | @(19203.1,4761.4) | 525 | — |

屋面（3 处，750）：屋面（不上人）@(16607.3,4139.6)、@(63592.8,5950.2)、@(84464.5,4139.6)。
后立面（750）：门廊@(35781.5,1457.4)、连廊@(1581.5,1184.4)＋-2@(2631.5,1184.4)、连廊@(101806.5,1184.4)＋-1@(102856.5,1184.4)。
正立面（750）：门廊@(68264.7,964.4)。山墙：无房名。


### SUP-TAG 门窗编号 TEXT（S3/S6 执行，`_TCH_WINDOW` h446.25，A-ANNO-SYMB，居中）

| 编号 | 文字 | 基线中心坐标 | 说明 |
|---|---|---|---|
| MQ1 | MQ1 | (3392.6,103.5) | 源独立 TEXT 原样（西端幕墙簇） |
| MQ2 | MQ2 | (85777.6,103.5) | 源独立 TEXT 原样（东端幕墙簇） |
| MD1824 | MD1824 | (18949.3,3159.9) | 源独立 TEXT 原样（盥洗室隔墙 U 口） |
| M1024a | M1024 | (18990,4350) | 洞口 (18500,4350)：PW3 竖墙洞外侧居中 |
| M1024b | M1024 | (21798.8,6190) | 洞口 (21798.8,5700)：洞上沿 5800＋390 |
| M1524 | M1524 | (15490,2050) | 洞口 (15000,2050)：竖墙洞外侧居中 |
| MLC2442w | MLC2442 | (2500,9690) | 洞口 (2500,9150)：北墙上沿 9300＋390 |
| MLC2442e | MLC2442 | (102500,9690) | 洞口 (102500,9150)：同上 |
| MLC2447a | MLC2447 | (63540,5700) | 洞口 (63000,5700)：门框桩外侧居中 |
| MLC2447b | MLC2447 | (74040,5700) | 洞口 (73800,5700)：同上 |
| C1313-1 | C1313 | (11250,9690) | 洞口 (11250,9150)：北墙上沿＋390 |
| C1313-2 | C1313 | (17650,9690) | 洞口 (17650,9150)：同上 |
| C1313-3 | C1313 | (33750,9690) | 洞口 (33750,9150)：同上 |
| C1313-4 | C1313 | (41250,9690) | 洞口 (41250,9150)：同上 |
| C1313-5 | C1313 | (54750,9690) | 洞口 (54750,9150)：同上 |
| XC1313-1 | XC1313 | (26250,9690) | 洞口 (26250,9150)：同上 |
| XC1313-2 | XC1313 | (48000,9690) | 洞口 (48000,9150)：同上 |

不编号：NONE_1 ×3、NONE_W1（源空属性）、FACADE 实例（MC1/BL1，后立面源无编号）。


### SUP-DIMS 标注链 88 条（S6 执行，`dimlinear {p1, p2, at}`，样式 _TCH_ARCH&&150，A-ANNO-DIMS）
（p1/p2=被标点，at=尺寸线位；测量值供复核，须与几何一致）

#### gable-elevation-2（8 条）
| # | p1 | p2 | at | 测量 |
|---|---|---|---|---:|
| 1 | (-300.0,-27149.9) | (9300.0,-27149.9) | (9300.0,-29287.4) | 9600.0 |
| 2 | (-300.0,-26395.0) | (-0.0,-26395.0) | (-0.0,-28087.4) | 300.0 |
| 3 | (-0.0,-26395.0) | (9000.0,-26395.0) | (9000.0,-28087.4) | 9000.0 |
| 4 | (9000.0,-26395.0) | (9300.0,-26395.0) | (9300.0,-28087.4) | 300.0 |
| 5 | (-1463.1,-25910.4) | (-1463.1,-25760.4) | (-2189.8,-25760.4) | 150.0 |
| 6 | (-1463.1,-25760.4) | (-1463.1,-20360.4) | (-2189.8,-20360.4) | 5400.0 |
| 7 | (-1463.1,-20360.4) | (-1463.1,-19760.4) | (-2189.8,-19760.4) | 600.0 |
| 8 | (-2663.1,-25910.4) | (-2663.1,-19760.4) | (-3389.8,-19760.4) | 6150.0 |

#### gable-elevation-1（12 条）
| # | p1 | p2 | at | 测量 |
|---|---|---|---|---:|
| 1 | (-300.0,-1189.6) | (9300.0,-1189.6) | (9300.0,-3327.1) | 9600.0 |
| 2 | (9000.0,-434.7) | (9300.0,-434.7) | (9300.0,-2127.1) | 300.0 |
| 3 | (0.0,-434.7) | (9000.0,-434.7) | (9000.0,-2127.1) | 9000.0 |
| 4 | (10463.1,50.0) | (10463.1,200.0) | (11189.8,200.0) | 150.0 |
| 5 | (10463.1,200.0) | (10463.1,5600.0) | (11189.8,5600.0) | 5400.0 |
| 6 | (10463.1,5600.0) | (10463.1,6200.0) | (11189.8,6200.0) | 600.0 |
| 7 | (11663.1,50.0) | (11663.1,6200.0) | (12389.8,6200.0) | 6150.0 |
| 8 | (-1463.1,50.0) | (-1463.1,200.0) | (-2189.8,200.0) | 150.0 |
| 9 | (-1463.1,200.0) | (-1463.1,5600.0) | (-2189.8,5600.0) | 5400.0 |
| 10 | (-1463.1,5600.0) | (-1463.1,6200.0) | (-2189.8,6200.0) | 600.0 |
| 11 | (-2663.1,50.0) | (-2663.1,6200.0) | (-3389.8,6200.0) | 6150.0 |
| 12 | (0.0,-434.7) | (-300.0,-434.7) | (-300.0,-2127.1) | 300.0 |

#### rear-elevation（42 条）
| # | p1 | p2 | at | 测量 |
|---|---|---|---|---:|
| 1 | (-299.9,-1677.1) | (0.1,-1677.1) | (0.1,-3350.0) | 300.0 |
| 2 | (0.1,-1677.1) | (5000.1,-1677.1) | (5000.1,-3350.0) | 5000.0 |
| 3 | (5000.1,-1677.1) | (7500.1,-1677.1) | (7500.1,-3350.0) | 2500.0 |
| 4 | (7500.1,-1677.1) | (15000.1,-1677.1) | (15000.1,-3350.0) | 7500.0 |
| 5 | (15000.1,-1677.1) | (22500.1,-1677.1) | (22500.1,-3350.0) | 7500.0 |
| 6 | (22500.1,-1677.1) | (30000.1,-1677.1) | (30000.1,-3350.0) | 7500.0 |
| 7 | (30000.1,-1677.1) | (30900.1,-1677.1) | (30900.1,-3350.0) | 900.0 |
| 8 | (30900.1,-1677.1) | (42300.1,-1677.1) | (42300.1,-3350.0) | 11400.0 |
| 9 | (42300.1,-1677.1) | (53350.1,-1677.1) | (53350.1,-3350.0) | 11050.0 |
| 10 | (53350.1,-1677.1) | (53850.1,-1677.1) | (53850.1,-3350.0) | 500.0 |
| 11 | (53850.1,-1677.1) | (60000.1,-1677.1) | (60000.1,-3350.0) | 6150.0 |
| 12 | (60000.1,-1677.1) | (67500.1,-1677.1) | (67500.1,-3350.0) | 7500.0 |
| 13 | (67500.1,-1677.1) | (75000.1,-1677.1) | (75000.1,-3350.0) | 7500.0 |
| 14 | (75000.1,-1677.1) | (82500.1,-1677.1) | (82500.1,-3350.0) | 7500.0 |
| 15 | (82500.1,-1677.1) | (90000.1,-1677.1) | (90000.1,-3350.0) | 7500.0 |
| 16 | (90000.1,-1677.1) | (97500.1,-1677.1) | (97500.1,-3350.0) | 7500.0 |
| 17 | (97500.1,-1677.1) | (100000.1,-1677.1) | (100000.1,-3350.0) | 2500.0 |
| 18 | (100000.1,-1677.1) | (105000.1,-1677.1) | (105000.1,-3350.0) | 5000.0 |
| 19 | (105000.1,-1677.1) | (105300.1,-1677.1) | (105300.1,-3350.0) | 300.0 |
| 20 | (-299.9,-1450.0) | (105300.1,-1450.0) | (105300.1,-4550.0) | 105600.0 |
| 21 | (-1478.8,-150.0) | (-1478.8,-0.0) | (-2917.9,-0.0) | 150.0 |
| 22 | (-1478.8,-0.0) | (-1478.8,5300.0) | (-2917.9,5300.0) | 5300.0 |
| 23 | (-1478.8,5300.0) | (-1478.8,6000.0) | (-2917.9,6000.0) | 700.0 |
| 24 | (-3391.2,-150.0) | (-3391.2,6000.0) | (-4117.9,6000.0) | 6150.0 |
| 25 | (106085.7,-150.0) | (106085.7,-0.0) | (108135.7,-0.0) | 150.0 |
| 26 | (106085.7,-0.0) | (106085.7,5300.0) | (108135.7,5300.0) | 5300.0 |
| 27 | (106085.7,5300.0) | (106085.7,6000.0) | (108135.7,6000.0) | 700.0 |
| 28 | (106785.7,-150.0) | (106785.7,6000.0) | (109335.7,6000.0) | 6150.0 |
| 29 | (86871.3,3149.9) | (86871.3,3549.9) | (85889.8,3549.9) | 400.0 |
| 30 | (86871.3,-0.0) | (86871.3,3149.9) | (85889.8,3149.9) | 3149.9 |
| 31 | (49594.2,-0.0) | (49594.2,1100.0) | (48704.9,1100.0) | 1100.0 |
| 32 | (49594.2,1100.0) | (49594.2,2400.0) | (48704.9,2400.0) | 1300.0 |
| 33 | (94184.7,-0.0) | (94184.7,1100.0) | (95445.5,1100.0) | 1100.0 |
| 34 | (94184.7,1100.0) | (94184.7,2400.0) | (95445.5,2400.0) | 1300.0 |
| 35 | (40350.1,5709.0) | (41850.1,5709.0) | (41850.1,6790.6) | 1500.0 |
| 36 | (38850.1,5709.0) | (40350.1,5709.0) | (40350.1,6790.6) | 1500.0 |
| 37 | (37350.1,5709.0) | (38850.1,5709.0) | (38850.1,6790.6) | 1500.0 |
| 38 | (35850.1,5709.0) | (37350.1,5709.0) | (37350.1,6790.6) | 1500.0 |
| 39 | (34350.1,5709.0) | (35850.1,5709.0) | (35850.1,6790.6) | 1500.0 |
| 40 | (32850.1,5709.0) | (34350.1,5709.0) | (34350.1,6790.6) | 1500.0 |
| 41 | (31350.1,5709.0) | (32850.1,5709.0) | (32850.1,6790.6) | 1500.0 |
| 42 | (30900.3,5709.0) | (31350.1,5709.0) | (31350.1,6790.6) | 449.9 |

#### front-elevation（26 条）
| # | p1 | p2 | at | 测量 |
|---|---|---|---|---:|
| 1 | (105000.0,-1050.0) | (105300.0,-1050.0) | (105300.0,-3350.0) | 300.0 |
| 2 | (97500.0,-1050.0) | (105000.0,-1050.0) | (105000.0,-3350.0) | 7500.0 |
| 3 | (90000.0,-1050.0) | (97500.0,-1050.0) | (97500.0,-3350.0) | 7500.0 |
| 4 | (82500.0,-1050.0) | (90000.0,-1050.0) | (90000.0,-3350.0) | 7500.0 |
| 5 | (75000.0,-1050.0) | (82500.0,-1050.0) | (82500.0,-3350.0) | 7500.0 |
| 6 | (74100.0,-1050.0) | (75000.0,-1050.0) | (75000.0,-3350.0) | 900.0 |
| 7 | (62700.0,-1050.0) | (74100.0,-1050.0) | (74100.0,-3350.0) | 11400.0 |
| 8 | (51650.0,-1050.0) | (62700.0,-1050.0) | (62700.0,-3350.0) | 11050.0 |
| 9 | (51150.0,-1050.0) | (51650.0,-1050.0) | (51650.0,-3350.0) | 500.0 |
| 10 | (45000.0,-1050.0) | (51150.0,-1050.0) | (51150.0,-3350.0) | 6150.0 |
| 11 | (37500.0,-1050.0) | (45000.0,-1050.0) | (45000.0,-3350.0) | 7500.0 |
| 12 | (30000.0,-1050.0) | (37500.0,-1050.0) | (37500.0,-3350.0) | 7500.0 |
| 13 | (22500.0,-1050.0) | (30000.0,-1050.0) | (30000.0,-3350.0) | 7500.0 |
| 14 | (15000.0,-1050.0) | (22500.0,-1050.0) | (22500.0,-3350.0) | 7500.0 |
| 15 | (7500.0,-1050.0) | (15000.0,-1050.0) | (15000.0,-3350.0) | 7500.0 |
| 16 | (0.0,-1050.0) | (7500.0,-1050.0) | (7500.0,-3350.0) | 7500.0 |
| 17 | (-300.0,-1050.0) | (0.0,-1050.0) | (0.0,-3350.0) | 300.0 |
| 18 | (-300.0,-1450.0) | (105300.0,-1450.0) | (105300.0,-4550.0) | 105600.0 |
| 19 | (105561.6,-150.0) | (105561.6,-0.0) | (107611.6,-0.0) | 150.0 |
| 20 | (105561.6,-0.0) | (105561.6,5300.0) | (107611.6,5300.0) | 5300.0 |
| 21 | (105561.6,5300.0) | (105561.6,6000.0) | (107611.6,6000.0) | 700.0 |
| 22 | (106261.6,-150.0) | (106261.6,6000.0) | (108811.6,6000.0) | 6150.0 |
| 23 | (-868.0,-150.0) | (-868.0,-0.0) | (-2918.0,-0.0) | 150.0 |
| 24 | (-868.0,-0.0) | (-868.0,5300.0) | (-2918.0,5300.0) | 5300.0 |
| 25 | (-868.0,5300.0) | (-868.0,6000.0) | (-2918.0,6000.0) | 700.0 |
| 26 | (-3391.3,-150.0) | (-3391.3,6000.0) | (-4118.0,6000.0) | 6150.0 |

合计 88 条（屋面/地面 0 条）。


### SUP-ANNO-GABLE2（S6）

| 文字 | 坐标 | 字高 | 样式 | 图层 |
|---|---|---|---|---|
| 预辊涂氟碳漆 | (-1253.2,-18961.7) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (951.8,-18961.7) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (1305.7,-18961.7) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (-1259.8,-18221.0) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚 | (237.5,-18221.0) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 750 | (605.0,-18221.0) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 型闪银色压型钢板 | (1421.6,-18221.0) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (1.3,-16226.6) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (2206.3,-16226.6) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (2560.2,-16226.6) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 65mm | (30.8,-15452.3) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 宽 | (1391.9,-15452.3) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (1759.4,-15452.3) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚闪银色彩钢板收边 | (3256.6,-15452.3) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| A | (1702.5,-32964.7) | 500.294 | ZYWK | AA-文字→A-ANNO-TEXT |
| ~ | (2360.9,-33134.6) | 1050 | ZYWK | AA-文字→A-ANNO-TEXT |
| C | (3481.0,-32974.7) | 520.254 | ZYWK | AA-文字→A-ANNO-TEXT |
| 轴立面图 | (4118.7,-33134.6) | 1050 | ZYWK | AA-文字→A-ANNO-TEXT |
| 1:150 | (7509.3,-33134.6) | 750 | ZYWK | AA-文字→A-ANNO-TEXT |
| 5.400 | (-5621.0,-21381.3) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| 6.000 | (-5623.0,-19264.4) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| -0.150 | (-5582.2,-26931.3) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| %%P0.000 | (-5561.8,-25264.4) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |

引线/圈/三角（30 行）：
| 图元 | 参数 |
|---|---|
| Circle | Circle   AA-DIM_LEAD  c=(4691.2,-22997.9) r=30.0 |
| Circle | Circle   AA-DIM_LEAD  c=(6556.6,-19825.4) r=30.0 |
| Circle | Circle   AA-DIM_LEAD  c=(6556.6,-25819.1) r=30.0 |
| Circle | Circle   AA-DIM_LEAD  c=(9260.5,-20961.1) r=30.0 |
| Circle | Circle   AA-文字        c=(1835.9,-32714.6) r=472.5 |
| Circle | Circle   AA-文字        c=(3593.7,-32714.6) r=472.5 |
| Line | Line     AA-DIM_LEAD  (4691.2,-22997.9)->(4691.2,-18338.2) |
| Line | Line     AA-DIM_LEAD  (4691.2,-18338.2)->(-1381.5,-18338.2) |
| Line | Line     AA-DIM_LEAD  (6556.6,-25819.1)->(6556.6,-15565.6) |
| Line | Line     AA-DIM_LEAD  (6556.6,-19825.4)->(6556.6,-15565.6) |
| Line | Line     AA-DIM_LEAD  (9260.5,-20961.1)->(6556.6,-15565.6) |
| Line | Line     AA-DIM_LEAD  (6556.6,-15565.6)->(-0.0,-15565.6) |
| Line | Line     AA-DIM_LEAD  (6556.6,-15565.6)->(-300.0,-21057.5) |
| Line | Line     AA-DIM_SYMB  (-4189.8,-20360.4)->(-3739.8,-20810.4) |
| Line | Line     AA-DIM_SYMB  (-4189.8,-20360.4)->(-4639.8,-20810.4) |
| Line | Line     AA-DIM_SYMB  (-1695.3,-20360.4)->(-4639.8,-20360.4) |
| Line | Line     AA-DIM_SYMB  (-3739.8,-20810.4)->(-5747.5,-20810.4) |
| Line | Line     AA-DIM_SYMB  (-4189.8,-19760.4)->(-3739.8,-19310.4) |
| Line | Line     AA-DIM_SYMB  (-4189.8,-19760.4)->(-4639.8,-19310.4) |
| Line | Line     AA-DIM_SYMB  (-1695.3,-19760.4)->(-4639.8,-19760.4) |
| Line | Line     AA-DIM_SYMB  (-3739.8,-19310.4)->(-5747.5,-19310.4) |
| Line | Line     AA-DIM_SYMB  (-4189.8,-25910.4)->(-3739.8,-26360.4) |
| Line | Line     AA-DIM_SYMB  (-4189.8,-25910.4)->(-4639.8,-26360.4) |
| Line | Line     AA-DIM_SYMB  (-1695.3,-25910.4)->(-4639.8,-25910.4) |
| Line | Line     AA-DIM_SYMB  (-3739.8,-26360.4)->(-5747.5,-26360.4) |
| Line | Line     AA-DIM_SYMB  (-4189.8,-25760.4)->(-3739.8,-25310.4) |
| Line | Line     AA-DIM_SYMB  (-4189.8,-25760.4)->(-4639.8,-25310.4) |
| Line | Line     AA-DIM_SYMB  (-1695.3,-25760.4)->(-4639.8,-25760.4) |
| Line | Line     AA-DIM_SYMB  (-3739.8,-25310.4)->(-5747.5,-25310.4) |
| Polyline | Polyline AA-DIM_SYMB  closed=False [(1310.9, -33397.1), (7089.3, -33397.1)] |


### SUP-ANNO-GABLE1（S6）

| 文字 | 坐标 | 字高 | 样式 | 图层 |
|---|---|---|---|---|
| 预辊涂氟碳漆 | (4648.6,8770.4) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (6853.6,8770.4) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (7207.5,8770.4) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 65mm | (2599.3,9561.0) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 宽 | (3960.5,9561.0) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (4328.0,9561.0) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚闪银色彩钢板收边 | (5825.2,9561.0) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (5165.9,6987.1) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (7370.9,6987.1) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (7724.8,6987.1) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (3643.8,7727.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚 | (5141.1,7727.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 750 | (5508.6,7727.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 型闪银色压型钢板 | (6325.2,7727.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| C | (1301.5,-7014.3) | 520.254 | ZYWK | AA-文字→A-ANNO-TEXT |
| ~ | (1939.2,-7174.2) | 1050 | ZYWK | AA-文字→A-ANNO-TEXT |
| A | (3038.6,-7004.3) | 500.294 | ZYWK | AA-文字→A-ANNO-TEXT |
| 轴立面图 | (3697.0,-7174.2) | 1050 | ZYWK | AA-文字→A-ANNO-TEXT |
| 1:150 | (7087.6,-7174.2) | 750 | ZYWK | AA-文字→A-ANNO-TEXT |
| 5.400 | (13559.2,4579.0) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| 6.000 | (13572.8,6696.0) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| -0.150 | (13300.5,-971.0) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| %%P0.000 | (13164.4,696.0) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| 5.400 | (-6029.2,4579.0) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| 6.000 | (-6042.8,6696.0) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| -0.150 | (-6155.5,-971.0) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| %%P0.000 | (-6089.4,696.0) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |

引线/圈/三角（45 行）：
| 图元 | 参数 |
|---|---|
| Circle | Circle   AA-DIM_LEAD  c=(-260.5,4999.3) r=30.0 |
| Circle | Circle   AA-DIM_LEAD  c=(2443.4,6135.0) r=30.0 |
| Circle | Circle   AA-DIM_LEAD  c=(2443.5,171.3) r=30.0 |
| Circle | Circle   AA-DIM_LEAD  c=(3419.8,2962.5) r=30.0 |
| Circle | Circle   AA-文字        c=(1414.2,-6754.2) r=472.5 |
| Circle | Circle   AA-文字        c=(3172.0,-6754.2) r=472.5 |
| Line | Line     AA-DIM_LEAD  (3419.8,2962.5)->(3419.8,7622.1) |
| Line | Line     AA-DIM_LEAD  (3419.8,7622.1)->(9399.7,7622.1) |
| Line | Line     AA-DIM_LEAD  (2443.5,171.3)->(2443.4,9423.8) |
| Line | Line     AA-DIM_LEAD  (2443.4,6135.0)->(2443.4,9423.8) |
| Line | Line     AA-DIM_LEAD  (-260.5,4999.3)->(2443.4,9423.8) |
| Line | Line     AA-DIM_LEAD  (2443.4,9423.8)->(9208.2,9423.8) |
| Line | Line     AA-DIM_SYMB  (13189.8,5600.0)->(12739.8,5150.0) |
| Line | Line     AA-DIM_SYMB  (13189.8,5600.0)->(13639.8,5150.0) |
| Line | Line     AA-DIM_SYMB  (10695.3,5600.0)->(13639.8,5600.0) |
| Line | Line     AA-DIM_SYMB  (12739.8,5150.0)->(14747.5,5150.0) |
| Line | Line     AA-DIM_SYMB  (13189.8,6200.0)->(12739.8,6650.0) |
| Line | Line     AA-DIM_SYMB  (13189.8,6200.0)->(13639.8,6650.0) |
| Line | Line     AA-DIM_SYMB  (10695.3,6200.0)->(13639.8,6200.0) |
| Line | Line     AA-DIM_SYMB  (12739.8,6650.0)->(14747.5,6650.0) |
| Line | Line     AA-DIM_SYMB  (13189.8,50.0)->(12739.8,-400.0) |
| Line | Line     AA-DIM_SYMB  (13189.8,50.0)->(13639.8,-400.0) |
| Line | Line     AA-DIM_SYMB  (10695.3,50.0)->(13639.8,50.0) |
| Line | Line     AA-DIM_SYMB  (12739.8,-400.0)->(14747.5,-400.0) |
| Line | Line     AA-DIM_SYMB  (13189.8,200.0)->(12739.8,650.0) |
| Line | Line     AA-DIM_SYMB  (13189.8,200.0)->(13639.8,650.0) |
| Line | Line     AA-DIM_SYMB  (10695.3,200.0)->(13639.8,200.0) |
| Line | Line     AA-DIM_SYMB  (12739.8,650.0)->(14747.5,650.0) |
| Line | Line     AA-DIM_SYMB  (-4189.8,5600.0)->(-3739.8,5150.0) |
| Line | Line     AA-DIM_SYMB  (-4189.8,5600.0)->(-4639.8,5150.0) |
| Line | Line     AA-DIM_SYMB  (-1695.3,5600.0)->(-4639.8,5600.0) |
| Line | Line     AA-DIM_SYMB  (-3739.8,5150.0)->(-5747.5,5150.0) |
| Line | Line     AA-DIM_SYMB  (-4189.8,6200.0)->(-3739.8,6650.0) |
| Line | Line     AA-DIM_SYMB  (-4189.8,6200.0)->(-4639.8,6650.0) |
| Line | Line     AA-DIM_SYMB  (-1695.3,6200.0)->(-4639.8,6200.0) |
| Line | Line     AA-DIM_SYMB  (-3739.8,6650.0)->(-5747.5,6650.0) |
| Line | Line     AA-DIM_SYMB  (-4189.8,50.0)->(-3739.8,-400.0) |
| Line | Line     AA-DIM_SYMB  (-4189.8,50.0)->(-4639.8,-400.0) |
| Line | Line     AA-DIM_SYMB  (-1695.3,50.0)->(-4639.8,50.0) |
| Line | Line     AA-DIM_SYMB  (-3739.8,-400.0)->(-5747.5,-400.0) |
| Line | Line     AA-DIM_SYMB  (-4189.8,200.0)->(-3739.8,650.0) |
| Line | Line     AA-DIM_SYMB  (-4189.8,200.0)->(-4639.8,650.0) |
| Line | Line     AA-DIM_SYMB  (-1695.3,200.0)->(-4639.8,200.0) |
| Line | Line     AA-DIM_SYMB  (-3739.8,650.0)->(-5747.5,650.0) |
| Polyline | Polyline AA-DIM_SYMB  closed=False [(889.2, -7436.7), (6667.6, -7436.7)] |


### SUP-ANNO-ROOF（S6；坡度 19 对按 spec label_at＋mapping 三角表，屋面名见 SUP-ROOM）

| 文字 | 坐标 | 字高 | 图层 |
|---|---|---|---|
| ( | (92778.1,9780.0) | 525 | AA-文字→A-ANNO-TEXT |
| ( | (18776.1,9780.0) | 525 | AA-文字→A-ANNO-TEXT |
| ) | (94411.4,9780.0) | 525 | AA-文字→A-ANNO-TEXT |
| ) | (20409.4,9780.0) | 525 | AA-文字→A-ANNO-TEXT |
| 6.000 | (64128.4,307.5) | 525 | AA-文字→A-ANNO-TEXT |
| 6.000 | (91453.4,9780.0) | 525 | AA-文字→A-ANNO-TEXT |
| 6.000 | (17451.4,9780.0) | 525 | AA-文字→A-ANNO-TEXT |
| 女儿墙顶 | (92941.4,9780.0) | 525 | AA-文字→A-ANNO-TEXT |
| 女儿墙顶 | (18939.4,9780.0) | 525 | AA-文字→A-ANNO-TEXT |

注：5%%% 字 rotation 90°（竖坡），0.5%%% rotation 0°（横坡）；三角 SOLID 按 mapping §6.4 全表 19 组。


### SUP-ANNO-REAR（S6，后立面注记全量）

| 文字 | 坐标 | 字高 | 样式 | 图层 |
|---|---|---|---|---|
| + | (5734.2,7486.1) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (37151.7,7628.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (-2848.1,-2507.7) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (15287.1,7582.4) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (46906.6,7601.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (109929.2,7583.2) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (107708.6,-2495.7) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (28438.0,7599.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (63296.5,7616.6) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6 | (52500.5,8336.0) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-ELEV |
| 0.6mm | (3618.2,8326.1) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (12101.6,8349.1) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (43928.0,8302.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (107537.0,8306.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (25730.1,8364.6) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (60485.5,8383.8) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 150mm | (9659.1,-1462.8) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 150mm | (62609.1,-1462.8) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 150mm | (95440.3,-1462.8) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 2.5mm | (-4447.5,-1766.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 2.5mm | (105712.2,-1754.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 2.5mm | (34223.6,8318.3) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 300 | (19612.8,-2204.7) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 65 | (51588.6,8336.0) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 65 | (2706.2,8326.1) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 65mm | (42199.4,8302.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 65mm | (105808.4,8306.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 65mm | (24001.5,8364.6) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 750 | (13966.3,8349.1) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 750 | (62350.2,8383.8) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| DN150 | (17791.1,-1479.5) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| RAL7024 | (34198.1,7628.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| RAL7024 | (42564.7,7601.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| RAL7024 | (24096.0,7599.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 中心距室内地面 | (17040.3,-2204.7) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 余同 | (11496.6,-1462.8) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 余同 | (64446.6,-1462.8) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 余同 | (97277.8,-1462.8) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚 | (13598.8,8349.1) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚 | (61982.7,8383.8) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚彩钢板边框（余同） | (53181.1,8336.0) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚深灰彩钢板收边 | (45425.2,8302.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚深灰彩钢板收边 | (27227.3,8364.6) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚深灰色铝单板 | (36006.6,8318.3) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚闪银色彩钢板收边 | (5115.4,8326.1) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚闪银色彩钢板收边 | (109034.2,8306.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚闪银色铝板 | (-2950.2,-1766.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚闪银色铝板 | (107209.4,-1754.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 型闪银色压型钢板 | (14783.0,8349.1) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 型闪银色压型钢板 | (63166.8,8383.8) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 宽 | (52133.0,8336.0) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 宽 | (3250.7,8326.1) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 宽 | (43560.5,8302.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 宽 | (107169.5,8306.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 宽 | (25362.6,8364.6) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 应急照明灯具 | (1788.5,-1457.2) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 应急照明灯具 | (101043.1,-1481.7) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 氟碳漆 | (36049.2,7628.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 氟碳漆 | (-3950.6,-2507.7) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 氟碳漆 | (106606.1,-2495.7) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 溢流口，洞直径 | (7086.6,-1462.8) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 溢流口，洞直径 | (60036.6,-1462.8) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 溢流口，洞直径 | (92867.8,-1462.8) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (6088.1,7486.1) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (37505.6,7628.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (-2494.2,-2507.7) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (15641.0,7582.4) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (47260.5,7601.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (110283.0,7583.2) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (108062.5,-2495.7) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (28791.9,7599.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (63650.3,7616.6) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 钢套管 | (16688.6,-1479.5) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 闪银色 | (50486.1,8336.0) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (3529.2,7486.1) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (13082.1,7582.4) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (44701.6,7601.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (107724.2,7583.2) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (26233.0,7599.9) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (61091.5,7616.6) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| （余同） | (19111.4,-1479.5) | 525 | ZYWK | AA-DIM_LEAD→A-ANNO-TEXT |
| %%P0.000 | (-6289.9,495.9) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| %%P0.000 | (110110.3,495.9) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| -0.150 | (-6310.3,-1171.0) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| -0.150 | (110246.4,-1171.0) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| 1 | (51414.7,-8149.8) | 559.285 | ZYWK | AA-文字→A-ANNO-TEXT |
| 18 | (49510.1,-8077.4) | 414.508 | ZYWK | AA-文字→A-ANNO-TEXT |
| 1:150 | (55376.9,-8290.1) | 750 | ZYWK | AA-文字→A-ANNO-TEXT |
| 4.700 | (37601.9,3567.5) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| 5.300 | (-6349.1,4279.0) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| 5.300 | (110505.0,4279.0) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| 6.000 | (-6351.1,6495.9) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| 6.000 | (110518.6,6495.9) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| ~ | (50228.5,-8290.1) | 1050 | ZYWK | AA-文字→A-ANNO-TEXT |
| 轴立面图 | (51986.3,-8290.1) | 1050 | ZYWK | AA-文字→A-ANNO-TEXT |

引线/圈/三角符号（92 行，AA-DIM_LEAD 线圈→A-ANNO-SYMB，AA-文字圈→A-ANNO-SYMB）：
| 图元 | 参数 |
|---|---|
| AA-DIM_LEAD | AA-DIM_LEAD C c=(74.2,2444.5) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(1589.7,5991.5) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(4999.5,2350.0) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(11905.3,3707.0) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(31300.7,3554.1) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(33728.6,5196.2) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(41867.8,3554.1) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(50380.2,2433.4) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(60260.0,3707.0) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(100000.7,2350.0) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(103410.5,5991.5) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(103765.2,3768.5) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(104926.0,2444.5) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(105261.0,5562.0) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD L (60260.0,3707.0)->(60260.0,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (60260.0,8217.6)->(66233.2,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (50380.2,8217.6)->(56807.7,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (41867.8,3554.1)->(41867.8,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (41867.8,8217.6)->(48488.7,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (31300.7,3554.1)->(31300.7,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (31300.7,8217.6)->(23880.2,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (11905.3,3707.0)->(11905.3,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (11905.3,8217.6)->(17881.6,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (-260.8,5562.0)->(2304.7,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (1589.7,5991.5)->(2304.7,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (2304.7,8217.6)->(8479.5,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (105261.0,5562.0)->(105693.6,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (103410.5,5991.5)->(105693.6,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (105693.6,8217.6)->(112459.7,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (104926.0,2444.5)->(105420.1,-1842.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (100000.7,2350.0)->(105420.1,-1842.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (105420.1,-1842.2)->(109507.2,-1842.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (74.2,2444.5)->(-314.9,-1842.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (4999.5,2350.0)->(-314.9,-1842.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (-314.9,-1842.2)->(-4614.8,-1842.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (33728.6,5196.2)->(33728.6,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (33728.6,8217.6)->(38844.2,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (34350.1,4700.0)->(34350.1,6000.0) |
| AA-DIM_LEAD | AA-DIM_LEAD L (15800.1,299.9)->(16309.7,-1564.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (16309.7,-1564.2)->(20561.8,-1564.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (98256.3,77.1)->(98256.3,-1564.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (98256.3,-1564.2)->(92719.7,-1564.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (100633.9,-1564.2)->(103381.2,-1564.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (100633.9,2940.1)->(100633.9,-1564.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (1637.6,-1564.2)->(4364.9,-1564.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (4364.9,2940.1)->(4364.9,-1564.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (50380.2,2433.4)->(50380.2,8217.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (59706.3,77.1)->(59706.3,-1564.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (59706.3,-1564.2)->(65242.8,-1564.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (6756.3,77.1)->(6756.3,-1564.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (6756.3,-1564.2)->(12292.8,-1564.2) |
| AA-DIM_LEAD | AA-DIM_LEAD PL0 bbox=(817.5,26.8,4182.6,8217.6) n=3 [(4182.6, 26.8), (2304.7, 8217.6), (817.5, 45.6)] |
| AA-DIM_LEAD | AA-DIM_LEAD PL0 bbox=(103765.2,65.0,105693.6,8217.6) n=3 [(103765.2, 3768.5), (105693.6, 8217.6), (103855.7, 65.0)] |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4917.9,5300.0)->(-4467.9,4850.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4917.9,5300.0)->(-5367.9,4850.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-2423.4,5300.0)->(-5367.9,5300.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4467.9,4850.0)->(-6475.6,4850.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4917.9,6000.0)->(-4467.9,6450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4917.9,6000.0)->(-5367.9,6450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-2423.4,6000.0)->(-5367.9,6000.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4467.9,6450.0)->(-6475.6,6450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4917.9,-150.0)->(-4467.9,-600.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4917.9,-150.0)->(-5367.9,-600.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-2423.4,-150.0)->(-5367.9,-150.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4467.9,-600.0)->(-6475.6,-600.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4917.9,-0.0)->(-4467.9,450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4917.9,-0.0)->(-5367.9,450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-2423.4,-0.0)->(-5367.9,-0.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4467.9,450.0)->(-6475.6,450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (110135.7,5300.0)->(109685.7,4850.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (110135.7,5300.0)->(110585.7,4850.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (107641.2,5300.0)->(110585.7,5300.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (109685.7,4850.0)->(111693.4,4850.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (110135.7,6000.0)->(109685.7,6450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (110135.7,6000.0)->(110585.7,6450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (107641.2,6000.0)->(110585.7,6000.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (109685.7,6450.0)->(111693.4,6450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (110135.7,-150.0)->(109685.7,-600.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (110135.7,-150.0)->(110585.7,-600.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (107641.2,-150.0)->(110585.7,-150.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (109685.7,-600.0)->(111693.4,-600.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (110135.7,-0.0)->(109685.7,450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (110135.7,-0.0)->(110585.7,450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (107641.2,-0.0)->(110585.7,-0.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (109685.7,450.0)->(111693.4,450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (37232.6,4700.0)->(36782.6,4250.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (37232.6,4700.0)->(37682.6,4250.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (36782.6,4250.0)->(38790.3,4250.0) |
| AA-DIM_SYMB | AA-DIM_SYMB PL0 bbox=(49178.5,-8552.6,54956.9,-8552.6) n=2 [(49178.5, -8552.6), (54956.9, -8552.6)] |
| AA-文字 | AA-文字 C c=(49703.5,-7870.1) r=472.5 |
| AA-文字 | AA-文字 C c=(51461.3,-7870.1) r=472.5 |
| 建-符号 | 建-符号 C c=(103855.7,65.0) r=30.0 |


### SUP-ANNO-FRONT（S6，正立面注记全量）

| 文字 | 坐标 | 字高 | 图层 |
|---|---|---|---|
| 2.5 | (90677.4,10723.7) | 525 | AA-DIM_LEAD→A-ANNO-ELEV |
| 厚深灰色铝板合金扣盖 | (91357.9,10723.7) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| （金属盖板、上下框） | (91173.9,9959.2) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 灰蓝色中空钢化 | (89397.7,-1365.9) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| LOW-E | (91970.2,-1365.9) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 玻璃 | (93440.2,-1365.9) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 灰蓝色中空钢化 | (-4589.4,8234.8) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| LOW-E | (-2016.9,8234.8) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 玻璃 | (-546.9,8234.8) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| （金属盖板、上下框） | (-3699.2,9617.5) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 2.5 | (-3996.7,10443.7) | 525 | AA-DIM_LEAD→A-ANNO-ELEV |
| 厚深灰色铝板合金扣盖 | (-3316.1,10443.7) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 氟碳漆 | (72192.6,11399.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (73295.1,11399.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (73649.0,11399.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 2.5mm | (3876.5,8267.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚深灰色铝板边框 | (5373.7,8267.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| RAL7024 | (3554.1,7543.4) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 氟碳漆 | (5405.2,7543.4) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (6507.7,7543.4) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (6861.6,7543.4) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| RAL7024 | (44053.9,7517.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (45905.0,7517.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (48110.0,7517.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (48463.9,7517.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 65mm | (43696.8,8262.8) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 宽 | (45057.9,8262.8) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (45425.4,8262.8) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚深灰彩钢板收边 | (46922.6,8262.8) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| RAL7024 | (63902.8,7980.8) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (65753.9,7980.8) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (67958.9,7980.8) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (68312.8,7980.8) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 65mm | (63387.6,8727.7) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 宽 | (64748.8,8727.7) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (65116.3,8727.7) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚深灰彩钢板收边 | (66613.5,8727.7) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (11995.1,7486.4) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (14200.1,7486.4) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (14554.0,7486.4) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 65mm | (11789.4,8271.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 宽 | (13150.5,8271.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (13518.0,8271.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚闪银色彩钢板收边 | (15015.2,8271.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 3mm | (71871.3,12103.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚深灰色铝单板 | (72960.1,12103.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (21027.0,7499.7) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (23232.0,7499.7) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (23585.9,7499.7) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (20902.1,8237.3) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚 | (22399.3,8237.3) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 750 | (22766.8,8237.3) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 型闪银色压型钢板 | (23583.4,8237.3) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (31238.0,7482.4) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (33443.0,7482.4) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (33796.9,7482.4) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 65mm | (30598.3,8258.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 宽 | (31959.4,8258.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (32326.9,8258.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚闪银色彩钢板收边 | (33824.2,8258.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (55066.6,8765.5) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚 | (56563.8,8765.5) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 750 | (56931.3,8765.5) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 型深灰色压型钢板 | (57747.9,8765.5) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| RAL7024 | (55200.4,8060.1) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (57051.5,8060.1) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (59256.5,8060.1) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (59610.4,8060.1) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| RAL7024 | (74947.3,9532.6) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (76798.4,9532.6) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (79003.4,9532.6) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (79357.3,9532.6) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (77817.1,8226.2) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚 | (79314.4,8226.2) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 750 | (79681.9,8226.2) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 型闪银色压型钢板 | (80498.5,8226.2) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| RAL7024 | (77853.7,7520.8) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (79704.8,7520.8) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (81909.8,7520.8) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (82263.7,7520.8) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 65mm | (74295.2,10288.9) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 宽 | (75656.3,10288.9) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (76023.8,10288.9) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚深灰彩钢板收边 | (77521.0,10288.9) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (98224.3,-2098.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (100429.3,-2098.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (100783.2,-2098.0) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (97186.8,-1358.2) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚 | (98684.1,-1358.2) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 750 | (99051.6,-1358.2) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 型闪银色压型钢板 | (99868.2,-1358.2) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 2.5mm | (85812.9,12320.7) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚深灰色铝板边框 | (87310.2,12320.7) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 预辊涂氟碳漆 | (103446.3,7509.6) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (105651.3,7509.6) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (106005.2,7509.6) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| RAL7024 | (85894.5,11609.7) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 氟碳漆 | (87745.6,11609.7) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| + | (88848.1,11609.7) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 金属粉 | (89202.0,11609.7) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 65mm | (101170.7,8258.5) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 宽 | (102531.8,8258.5) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 0.6mm | (102899.3,8258.5) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 厚闪银色彩钢板收边 | (104396.5,8258.5) | 525 | AA-DIM_LEAD→A-ANNO-TEXT |
| 闪银色 | (54344.7,-1282.7) | 525 | AA-文字→A-ANNO-TEXT |
| LOGO | (55447.2,-1282.7) | 525 | AA-文字→A-ANNO-TEXT |
| 及背后骨架由总包单位二次深化 | (56563.3,-1282.7) | 525 | AA-文字→A-ANNO-TEXT |
| 具体位置由业主确定后再施工 | (56951.1,-2122.7) | 525 | AA-文字→A-ANNO-TEXT |
| 1 | (49656.8,-8149.7) | 559.285 | AA-文字→A-ANNO-TEXT |
| ~ | (50228.4,-8290.1) | 1050 | AA-文字→A-ANNO-TEXT |
| 18 | (51267.8,-8077.3) | 414.508 | AA-文字→A-ANNO-TEXT |
| 轴立面图 | (51986.2,-8290.1) | 1050 | AA-文字→A-ANNO-TEXT |
| 1:150 | (55376.8,-8290.1) | 750 | AA-文字→A-ANNO-TEXT |
| 5.300 | (110169.6,4279.0) | 525 | AA-文字→A-ANNO-ELEV |
| 6.000 | (110183.2,6495.9) | 525 | AA-文字→A-ANNO-ELEV |
| -0.150 | (109911.0,-1171.0) | 525 | AA-文字→A-ANNO-ELEV |
| %%P0.000 | (109774.9,495.9) | 525 | AA-文字→A-ANNO-ELEV |
| 5.300 | (-6231.2,4279.0) | 525 | AA-文字→A-ANNO-ELEV |
| 6.000 | (-6233.2,6495.9) | 525 | AA-文字→A-ANNO-ELEV |
| -0.150 | (-6192.4,-1171.0) | 525 | AA-文字→A-ANNO-ELEV |
| %%P0.000 | (-6172.0,495.9) | 525 | AA-文字→A-ANNO-ELEV |
| 4.700 | (69483.1,3567.5) | 525 | AA-文字→A-ANNO-ELEV |

引线/圈/三角符号（112 行）：
| 图元 | 参数 |
|---|---|
| AA-DIM_LEAD | AA-DIM_LEAD C c=(-234.9,2967.5) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(460.3,3062.9) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(1203.2,3062.9) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(3344.4,-0.0) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(3344.4,6000.0) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(7135.1,3000.0) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(20716.4,3062.9) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(30571.0,5935.0) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(30571.0,-0.0) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(51485.5,2699.8) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(52820.5,29.1) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(54060.1,2523.8) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(54807.9,3484.8) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(63125.4,3062.9) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(71445.4,5426.8) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(73688.3,3062.9) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(74987.6,5970.3) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(77539.5,3062.9) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(82435.3,3000.0) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(82565.3,2215.8) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(83526.1,-31.4) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(83526.1,5973.5) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(88516.7,3062.9) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(88885.8,1538.3) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(89935.3,3612.5) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(90038.6,3221.8) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(96727.2,2456.8) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(100925.4,5935.0) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(100925.4,-35.3) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD C c=(105280.4,3587.5) r=30.0 |
| AA-DIM_LEAD | AA-DIM_LEAD L (54807.9,3484.8)->(54807.9,8636.1) |
| AA-DIM_LEAD | AA-DIM_LEAD L (54807.9,8636.1)->(60852.1,8636.1) |
| AA-DIM_LEAD | AA-DIM_LEAD L (63125.4,3062.9)->(63125.4,8636.1) |
| AA-DIM_LEAD | AA-DIM_LEAD L (63125.4,8636.1)->(69651.1,8636.1) |
| AA-DIM_LEAD | AA-DIM_LEAD L (52820.5,29.1)->(50058.4,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (51485.5,2699.8)->(50058.4,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (50058.4,8153.8)->(43621.1,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (20716.4,3062.9)->(20716.4,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (20716.4,8153.8)->(26625.6,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (1203.2,3062.9)->(1203.2,10312.4) |
| AA-DIM_LEAD | AA-DIM_LEAD L (1203.2,10312.4)->(-4091.9,10312.4) |
| AA-DIM_LEAD | AA-DIM_LEAD L (460.3,3062.9)->(460.3,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (460.3,8153.8)->(-4619.8,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (3344.4,-0.0)->(3344.4,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (3344.4,8153.8)->(8425.6,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (83526.1,5973.5)->(85640.6,12244.5) |
| AA-DIM_LEAD | AA-DIM_LEAD L (83526.1,-31.4)->(85640.6,12244.5) |
| AA-DIM_LEAD | AA-DIM_LEAD L (85640.6,12244.5)->(90356.0,12244.5) |
| AA-DIM_LEAD | AA-DIM_LEAD L (88516.7,3062.9)->(90362.7,10637.0) |
| AA-DIM_LEAD | AA-DIM_LEAD L (90362.7,10637.0)->(95135.1,10637.0) |
| AA-DIM_LEAD | AA-DIM_LEAD L (100925.4,-35.3)->(100925.4,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (100925.4,5935.0)->(100925.4,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (105280.4,3587.5)->(100925.4,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (100925.4,8153.8)->(107822.6,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (96727.2,-1440.2)->(102925.1,-1440.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (30571.0,-0.0)->(30571.0,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (30571.0,5935.0)->(30571.0,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (30571.0,8153.8)->(37247.6,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (73688.3,3062.9)->(73688.3,10183.3) |
| AA-DIM_LEAD | AA-DIM_LEAD L (73688.3,10183.3)->(80536.1,10183.3) |
| AA-DIM_LEAD | AA-DIM_LEAD L (71445.4,5426.8)->(71445.4,12012.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (71445.4,12012.6)->(75683.1,12012.6) |
| AA-DIM_LEAD | AA-DIM_LEAD L (7265.1,245.6)->(11596.3,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (11596.3,8153.8)->(18455.1,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (90362.7,10637.0)->(89935.3,3612.5) |
| AA-DIM_LEAD | AA-DIM_LEAD L (90362.7,10637.0)->(82565.3,2215.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (77539.5,8153.8)->(83526.1,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (90038.6,3221.8)->(100925.4,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (77539.5,3062.9)->(77539.5,8153.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (96727.2,-1440.2)->(96727.2,2456.8) |
| AA-DIM_LEAD | AA-DIM_LEAD L (54060.1,2523.8)->(54060.1,-1440.2) |
| AA-DIM_LEAD | AA-DIM_LEAD L (54060.1,-1440.2)->(61816.6,-1440.2) |
| AA-DIM_LEAD | AA-DIM_LEAD PL0 bbox=(88885.8,-1440.2,94312.6,1538.3) n=3 [(94312.6, -1440.2), (89135.8, -1440.2), (88885.8, 1538.3)] |
| AA-DIM_LEAD | AA-DIM_LEAD PL0 bbox=(-234.9,2967.5,7135.1,10312.4) n=3 [(7135.1, 3000.0), (1203.2, 10312.4), (-234.9, 2967.5)] |
| AA-DIM_SYMB | AA-DIM_SYMB L (109800.3,5300.0)->(109350.3,4850.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (109800.3,5300.0)->(110250.3,4850.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (107305.8,5300.0)->(110250.3,5300.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (109350.3,4850.0)->(111357.9,4850.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (109800.3,6000.0)->(109350.3,6450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (109800.3,6000.0)->(110250.3,6450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (107305.8,6000.0)->(110250.3,6000.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (109350.3,6450.0)->(111357.9,6450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (109800.3,-150.0)->(109350.3,-600.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (109800.3,-150.0)->(110250.3,-600.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (107305.8,-150.0)->(110250.3,-150.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (109350.3,-600.0)->(111357.9,-600.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (109800.3,-0.0)->(109350.3,450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (109800.3,-0.0)->(110250.3,450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (107305.8,-0.0)->(110250.3,-0.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (109350.3,450.0)->(111357.9,450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4800.0,5300.0)->(-4350.0,4850.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4800.0,5300.0)->(-5250.0,4850.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-2305.5,5300.0)->(-5250.0,5300.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4350.0,4850.0)->(-6357.7,4850.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4800.0,6000.0)->(-4350.0,6450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4800.0,6000.0)->(-5250.0,6450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-2305.5,6000.0)->(-5250.0,6000.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4350.0,6450.0)->(-6357.7,6450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4800.0,-150.0)->(-4350.0,-600.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4800.0,-150.0)->(-5250.0,-600.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-2305.5,-150.0)->(-5250.0,-150.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4350.0,-600.0)->(-6357.7,-600.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4800.0,-0.0)->(-4350.0,450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4800.0,-0.0)->(-5250.0,450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-2305.5,-0.0)->(-5250.0,-0.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (-4350.0,450.0)->(-6357.7,450.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (69113.8,4700.0)->(68663.8,4250.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (69113.8,4700.0)->(69563.8,4250.0) |
| AA-DIM_SYMB | AA-DIM_SYMB L (68663.8,4250.0)->(70671.5,4250.0) |
| AA-DIM_SYMB | AA-DIM_SYMB PL0 bbox=(49178.4,-8552.6,54956.8,-8552.6) n=2 [(49178.4, -8552.6), (54956.8, -8552.6)] |
| AA-文字 | AA-文字 C c=(49703.4,-7870.1) r=472.5 |
| AA-文字 | AA-文字 C c=(51461.2,-7870.1) r=472.5 |


### SUP-ANNO-GROUND（S6，做法/标高/说明＋符号）

| 文字 | 坐标 | 字高 | 样式 | 图层 |
|---|---|---|---|---|
| %%P0.000 | (40711.3,4637.0) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| %%P0.000 | (6468.3,4028.5) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| -0.008 | (92326.7,3389.7) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| -0.020 | (20746.1,5026.5) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| -0.020 | (68282.6,4070.0) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| -0.150 | (66261.9,-2323.8) | 525 | ZYWK | AA-文字→A-ANNO-ELEV |
| 20mm | (96617.7,3932.2) | 525 | ZYWK | AA-文字→A-ANNO-TEXT |
| 与道路顺坡连接 | (68902.7,-2428.2) | 525 | ZYWK | AA-文字→A-ANNO-TEXT |
| 水泥找平层平整度正负差相加小于 | (91105.2,3932.2) | 525 | ZYWK | AA-文字→A-ANNO-TEXT |

标高三角（A-ANNO-SYMB，逐线）＋坡度三角 SOLID（同层 hatch）＋门廊框线＋r10 圈：
| 图元 | 参数 |
|---|---|
| AA-DIM_SYMB | AA-DIM_SYMB                  H SOLID s=1.0 bbox=(69000.2,-2764.6,69060.2,-2314.6) n=3 |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (20845.2,4419.0)->(20395.2,4869.0) |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (20845.2,4419.0)->(21295.2,4869.0) |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (20395.2,4869.0)->(22274.7,4869.0) |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (66151.2,-2931.3)->(65701.2,-2481.3) |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (66151.2,-2931.3)->(66601.2,-2481.3) |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (65701.2,-2481.3)->(67708.8,-2481.3) |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (68253.5,3462.5)->(67803.5,3912.5) |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (68253.5,3462.5)->(68703.5,3912.5) |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (67803.5,3912.5)->(69811.2,3912.5) |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (92297.7,2782.2)->(91847.7,3232.2) |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (92297.7,2782.2)->(92747.7,3232.2) |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (91847.7,3232.2)->(93855.3,3232.2) |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (40736.7,4029.5)->(40286.7,4479.5) |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (40736.7,4029.5)->(41186.7,4479.5) |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (40286.7,4479.5)->(42294.3,4479.5) |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (6493.7,3421.0)->(6043.7,3871.0) |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (6493.7,3421.0)->(6943.7,3871.0) |
| AA-DIM_SYMB | AA-DIM_SYMB                  L (6043.7,3871.0)->(8051.3,3871.0) |
| AA-DIM_SYMB | 门廊框 PL0 开放 6 点：(50150.0,-3300.0)→(62431.2,-3300.0)→(62545.9,-2985.0)→(62657.0,-3615.0)→(62768.8,-3300.0)→(75050.0,-3300.0) |
| AA-DIM_SYMB | AA-DIM_SYMB                  PL0 bbox=(69060.2,-2764.6,69060.2,235.4) n=2 [(69060.2, 235.4), (69060.2, -2764.6)] |
| DIM_LEAD | DIM_LEAD                     C c=(11466.4,9757.1) r=10.0 |
| DIM_LEAD | DIM_LEAD                     C c=(89581.8,9947.4) r=10.0 |


### SUP-WALLS 地面墙体分段（S2 执行，逐线绘制，script 批量）

| 目标图层 | 源行（图层 几何） |
|---|---|
| A-WALL | `AA-WALL                      L (17000.0,9300.0)->(11900.0,9300.0)` |
| A-WALL | `AA-WALL                      L (11900.0,9300.0)->(11900.0,9000.0)` |
| A-WALL | `AA-WALL                      L (11900.0,9000.0)->(15200.0,9000.0)` |
| A-WALL | `AA-WALL                      L (-0.0,9000.0)->(1300.0,9000.0)` |
| A-WALL | `AA-WALL                      L (1300.0,9000.0)->(1300.0,9300.0)` |
| A-WALL | `AA-WALL                      L (1300.0,9300.0)->(-300.0,9300.0)` |
| A-WALL | `AA-WALL                      L (10600.0,9300.0)->(3700.0,9300.0)` |
| A-WALL | `AA-WALL                      L (3700.0,9300.0)->(3700.0,9000.0)` |
| A-WALL | `AA-WALL                      L (3700.0,9000.0)->(10600.0,9000.0)` |
| A-WALL | `AA-WALL                      L (10600.0,9000.0)->(10600.0,9300.0)` |
| A-WALL | `AA-WALL                      L (25600.0,9300.0)->(18300.0,9300.0)` |
| A-WALL | `AA-WALL                      L (15100.0,6000.0)->(15100.0,3750.0)` |
| A-WALL | `AA-WALL                      L (14900.0,6000.0)->(14900.0,3750.0)` |
| A-WALL | `AA-WALL                      L (15100.0,8400.0)->(15100.0,6200.0)` |
| A-WALL | `AA-WALL                      L (14900.0,8400.0)->(14900.0,6200.0)` |
| A-WALL | `AA-WALL                      L (18400.0,5600.0)->(18400.0,4850.0)` |
| A-WALL | `AA-WALL                      L (18400.0,4850.0)->(18600.0,4850.0)` |
| A-WALL | `AA-WALL                      L (18600.0,4850.0)->(18600.0,5600.0)` |
| A-WALL | `AA-WALL                      L (18600.0,3750.0)->(18600.0,3850.0)` |
| A-WALL | `AA-WALL                      L (18600.0,3850.0)->(18400.0,3850.0)` |
| A-WALL | `AA-WALL                      L (18400.0,3850.0)->(18400.0,3750.0)` |
| A-WALL | `AA-WALL                      L (18400.0,3550.0)->(15100.0,3550.0)` |
| A-WALL | `AA-WALL                      L (18400.0,3750.0)->(15100.0,3750.0)` |
| A-WALL | `AA-WALL                      L (22400.0,5800.0)->(22298.8,5800.0)` |
| A-WALL | `AA-WALL                      L (22298.8,5800.0)->(22298.8,5600.0)` |
| A-WALL | `AA-WALL                      L (22298.8,5600.0)->(22400.0,5600.0)` |
| A-WALL | `AA-WALL                      L (18600.0,5600.0)->(21298.8,5600.0)` |
| A-WALL | `AA-WALL                      L (21298.8,5600.0)->(21298.8,5800.0)` |
| A-WALL | `AA-WALL                      L (21298.8,5800.0)->(18600.0,5800.0)` |
| A-WALL | `AA-WALL                      L (22600.0,5600.0)->(22600.0,3750.0)` |
| A-WALL | `AA-WALL                      L (22400.0,5600.0)->(22400.0,3750.0)` |
| A-WALL | `AA-WALL                      L (22400.0,3750.0)->(20750.0,3750.0)` |
| A-WALL | `AA-WALL                      L (20750.0,3750.0)->(20750.0,3550.0)` |
| A-WALL | `AA-WALL                      L (20750.0,3550.0)->(22400.0,3550.0)` |
| A-WALL | `AA-WALL                      L (18600.0,3550.0)->(18950.0,3550.0)` |
| A-WALL | `AA-WALL                      L (18950.0,3550.0)->(18950.0,3750.0)` |
| A-WALL | `AA-WALL                      L (18950.0,3750.0)->(18600.0,3750.0)` |
| A-WALL | `AA-WALL                      L (22600.0,8400.0)->(22600.0,5800.0)` |
| A-WALL | `AA-WALL                      L (22400.0,8400.0)->(22400.0,5800.0)` |
| A-WALL | `AA-WALL                      L (18600.0,8800.0)->(18600.0,5800.0)` |
| A-WALL | `AA-WALL                      L (18400.0,8800.0)->(18400.0,5800.0)` |
| A-WALL | `AA-WALL                      L (15400.0,8800.0)->(15400.0,8600.0)` |
| A-WALL | `AA-WALL                      L (15200.0,8800.0)->(15200.0,8600.0)` |
| A-WALL | `AA-WALL                      L (18400.0,9000.0)->(18300.0,9000.0)` |
| A-WALL | `AA-WALL                      L (18300.0,9300.0)->(18300.0,8800.0)` |
| A-WALL | `AA-WALL                      L (18300.0,8800.0)->(18400.0,8800.0)` |
| A-WALL | `AA-WALL                      L (15400.0,8800.0)->(17000.0,8800.0)` |
| A-WALL | `AA-WALL                      L (17000.0,8800.0)->(17000.0,9300.0)` |
| A-WALL | `AA-WALL                      L (17000.0,9000.0)->(15400.0,9000.0)` |
| A-WALL | `AA-WALL                      L (22100.0,8800.0)->(18600.0,8800.0)` |
| A-WALL | `AA-WALL                      L (22100.0,9000.0)->(18600.0,9000.0)` |
| A-WALL | `AA-WALL                      L (22300.0,8800.0)->(22300.0,8600.0)` |
| A-WALL | `AA-WALL                      L (22100.0,8800.0)->(22100.0,8600.0)` |
| A-WALL | `AA-WALL                      L (-300.0,0.0)->(-300.0,9300.0)` |
| A-WALL | `AA-WALL                      L (-0.0,0.0)->(-0.0,9000.0)` |
| A-WALL | `AA-WALL                      L (-300.0,0.0)->(-0.0,0.0)` |
| A-WALL | `AA-WALL                      L (51550.0,-300.0)->(7500.0,-300.0)` |
| A-WALL | `AA-WALL                      L (51250.0,-0.0)->(7500.0,-0.0)` |
| A-WALL | `AA-WALL                      L (7500.0,-300.0)->(7500.0,-0.0)` |
| A-WALL | `AA-WALL                      L (51250.0,-0.0)->(51250.0,2335.0)` |
| A-WALL | `AA-WALL                      L (51550.0,-300.0)->(51550.0,2335.0)` |
| A-WALL | `AA-WALL                      L (51250.0,2335.0)->(51550.0,2335.0)` |
| A-WALL | `AA-WALL                      L (51485.0,9300.0)->(48650.0,9300.0)` |
| A-WALL | `AA-WALL                      L (48650.0,9300.0)->(48650.0,9000.0)` |
| A-WALL | `AA-WALL                      L (48650.0,9000.0)->(51485.0,9000.0)` |
| A-WALL | `AA-WALL                      L (51485.0,9000.0)->(51485.0,9300.0)` |
| A-WALL | `AA-WALL                      L (22300.0,9000.0)->(25600.0,9000.0)` |
| A-WALL | `AA-WALL                      L (25600.0,9000.0)->(25600.0,9300.0)` |
| A-WALL | `AA-WALL                      L (47350.0,9300.0)->(41900.0,9300.0)` |
| A-WALL | `AA-WALL                      L (41900.0,9300.0)->(41900.0,9000.0)` |
| A-WALL | `AA-WALL                      L (41900.0,9000.0)->(47350.0,9000.0)` |
| A-WALL | `AA-WALL                      L (47350.0,9000.0)->(47350.0,9300.0)` |
| A-WALL | `AA-WALL                      L (40600.0,9300.0)->(34400.0,9300.0)` |
| A-WALL | `AA-WALL                      L (34400.0,9300.0)->(34400.0,9000.0)` |
| A-WALL | `AA-WALL                      L (34400.0,9000.0)->(40600.0,9000.0)` |
| A-WALL | `AA-WALL                      L (40600.0,9000.0)->(40600.0,9300.0)` |
| A-WALL | `AA-WALL                      L (33100.0,9300.0)->(26900.0,9300.0)` |
| A-WALL | `AA-WALL                      L (26900.0,9300.0)->(26900.0,9000.0)` |
| A-WALL | `AA-WALL                      L (26900.0,9000.0)->(33100.0,9000.0)` |
| A-WALL | `AA-WALL                      L (33100.0,9000.0)->(33100.0,9300.0)` |
| A-WALL | `AA-WALL                      L (63150.0,9300.0)->(55400.0,9300.0)` |
| A-WALL | `AA-WALL                      L (55400.0,9300.0)->(55400.0,9000.0)` |
| A-WALL | `AA-WALL                      L (55400.0,9000.0)->(62850.0,9000.0)` |
| A-WALL | `AA-WALL                      L (51715.0,9000.0)->(54100.0,9000.0)` |
| A-WALL | `AA-WALL                      L (54100.0,9000.0)->(54100.0,9300.0)` |
| A-WALL | `AA-WALL                      L (54100.0,9300.0)->(51715.0,9300.0)` |
| A-WALL | `AA-WALL                      L (51715.0,9300.0)->(51715.0,9000.0)` |
| A-WALL | `AA-WALL                      L (63150.0,2100.0)->(51715.0,2100.0)` |
| A-WALL | `AA-WALL                      L (62850.0,2400.0)->(51715.0,2400.0)` |
| A-WALL | `AA-WALL                      L (51715.0,2100.0)->(51715.0,2400.0)` |
| A-WALL | `AA-WALL                      L (63150.0,2100.0)->(63150.0,4500.0)` |
| A-WALL | `AA-WALL                      L (63150.0,4500.0)->(62850.0,4500.0)` |
| A-WALL | `AA-WALL                      L (62850.0,4500.0)->(62850.0,2400.0)` |
| A-WALL | `AA-WALL                      L (62850.0,9000.0)->(62850.0,6900.0)` |
| A-WALL | `AA-WALL                      L (62850.0,6900.0)->(63150.0,6900.0)` |
| A-WALL | `AA-WALL                      L (63150.0,6900.0)->(63150.0,9300.0)` |
| A-WALL | `AA-WALL                      L (73950.0,0.0)->(73950.0,4500.0)` |
| A-WALL | `AA-WALL                      L (73950.0,4500.0)->(73650.0,4500.0)` |
| A-WALL | `AA-WALL                      L (73650.0,4500.0)->(73650.0,-300.0)` |
| A-WALL | `AA-WALL                      L (73650.0,9300.0)->(73650.0,6900.0)` |
| A-WALL | `AA-WALL                      L (73650.0,6900.0)->(73950.0,6900.0)` |
| A-WALL | `AA-WALL                      L (73950.0,6900.0)->(73950.0,9000.0)` |
| A-WALL | `AA-WALL                      L (74700.0,-300.0)->(73650.0,-300.0)` |
| A-WALL | `AA-WALL                      L (74700.0,-0.0)->(73950.0,0.0)` |
| A-WALL | `AA-WALL                      L (74700.0,-300.0)->(74700.0,-0.0)` |
| A-WALL | `AA-WALL                      L (82500.0,-300.0)->(74800.0,-300.0)` |
| A-WALL | `AA-WALL                      L (82500.0,-0.0)->(74800.0,-0.0)` |
| A-WALL | `AA-WALL                      L (82500.0,-300.0)->(82500.0,-0.0)` |
| A-WALL | `AA-WALL                      L (74800.0,-300.0)->(74800.0,-0.0)` |
| A-WALL | `AA-WALL                      L (74700.0,9000.0)->(73950.0,9000.0)` |
| A-WALL | `AA-WALL                      L (74700.0,9300.0)->(73650.0,9300.0)` |
| A-WALL | `AA-WALL                      L (74700.0,9000.0)->(74700.0,9300.0)` |
| A-WALL | `AA-WALL                      L (105300.0,9300.0)->(103700.0,9300.0)` |
| A-WALL | `AA-WALL                      L (103700.0,9300.0)->(103700.0,9000.0)` |
| A-WALL | `AA-WALL                      L (103700.0,9000.0)->(105000.0,9000.0)` |
| A-WALL | `AA-WALL                      L (74800.0,9000.0)->(101300.0,9000.0)` |
| A-WALL | `AA-WALL                      L (101300.0,9000.0)->(101300.0,9300.0)` |
| A-WALL | `AA-WALL                      L (101300.0,9300.0)->(74800.0,9300.0)` |
| A-WALL | `AA-WALL                      L (74800.0,9300.0)->(74800.0,9000.0)` |
| A-WALL | `AA-WALL                      L (105000.0,0.0)->(105000.0,9000.0)` |
| A-WALL | `AA-WALL                      L (105300.0,-300.0)->(105300.0,9300.0)` |
| A-WALL | `AA-WALL                      L (105300.0,-300.0)->(90000.0,-300.0)` |
| A-WALL | `AA-WALL                      L (105000.0,0.0)->(90000.0,-0.0)` |
| A-WALL | `AA-WALL                      L (90000.0,-300.0)->(90000.0,-0.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (15100.0,1300.0)->(15100.0,0.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (14900.0,1300.0)->(14900.0,-0.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (15100.0,1300.0)->(14900.0,1300.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (15100.0,0.0)->(14900.0,-0.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (14900.0,9000.0)->(14900.0,8400.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (14800.0,9000.0)->(14800.0,8400.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (14900.0,8400.0)->(14800.0,8400.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (22700.0,8900.0)->(22700.0,8400.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (22600.0,9000.0)->(22600.0,8400.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (22700.0,8400.0)->(22600.0,8400.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (25100.0,8900.0)->(22700.0,8900.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (25600.0,9000.0)->(22600.0,9000.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (25600.0,8900.0)->(25200.0,8900.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (25600.0,8900.0)->(25600.0,9000.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (28700.0,8900.0)->(26900.2,8900.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (29825.0,9000.0)->(26900.2,9000.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (26900.2,8900.0)->(26900.2,9000.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (29725.0,8900.0)->(28800.0,8900.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (29825.0,9000.0)->(29825.0,8750.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (29725.0,8900.0)->(29725.0,8650.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (30275.0,8650.0)->(29725.0,8650.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (30175.0,8750.0)->(29825.0,8750.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (30275.0,8900.0)->(30275.0,8650.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (30175.0,9000.0)->(30175.0,8750.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (32250.0,8900.0)->(30275.0,8900.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (32350.0,9000.0)->(30175.0,9000.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (28700.0,3650.0)->(26350.0,3650.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (26350.0,3650.0)->(26350.0,3550.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (26350.0,3550.0)->(28900.0,3550.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (25300.0,3550.0)->(25300.0,3650.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (25300.0,3650.0)->(25200.0,3650.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (32350.0,9000.0)->(32350.0,3550.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (32250.0,8900.0)->(32250.0,3650.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (25100.0,3650.0)->(23750.0,3650.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (23750.0,3650.0)->(23750.0,3550.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (23750.0,3550.0)->(25300.0,3550.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (22600.0,3550.0)->(22700.0,3550.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (22700.0,3550.0)->(22700.0,3650.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (22700.0,3650.0)->(22600.0,3650.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (25200.0,8900.0)->(25200.0,3650.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (25100.0,8900.0)->(25100.0,3650.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (28800.0,8900.0)->(28800.0,3650.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (28700.0,8900.0)->(28700.0,3650.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (15100.0,3550.0)->(15100.0,2800.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (14900.0,3550.0)->(14900.0,2800.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (15100.0,2800.0)->(14900.0,2800.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (32250.0,3650.0)->(29950.0,3650.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (29950.0,3650.0)->(29950.0,3550.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (29950.0,3550.0)->(32350.0,3550.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (28900.0,3550.0)->(28900.0,3650.0)` |
| A-WALL-PART | `建-墙-轻质墙                      L (28900.0,3650.0)->(28800.0,3650.0)` |
| A-WALL | `0层墙垛线 L (17000.0,9100.0)->(17000.0,9300.0) / L (18300.0,9100.0)->(18300.0,9300.0)` |

门窗附属线（A-WIND/A-DOOR）：

| 目标图层 | 源行 |
|---|---|
| A-WIND | `AA-WINDOW                    L (3700.0,9300.0)->(1300.0,9300.0)` |
| A-WIND | `AA-WINDOW                    L (18950.0,3550.0)->(20750.0,3550.0)` |
| A-WIND | `AA-WINDOW                    L (20750.0,3750.0)->(18950.0,3750.0)` |
| A-WIND | `AA-WINDOW                    L (63150.0,4500.0)->(63150.0,6900.0)` |
| A-WIND | `AA-WINDOW                    L (73650.0,4500.0)->(73650.0,6900.0)` |
| A-WIND | `AA-WINDOW                    L (103700.0,9300.0)->(101300.0,9300.0)` |
| A-WIND | `AA-WINDOW                    PL0 bbox=(82500.0,-335.0,90000.0,-335.0) n=2 [(82500.0, -335.0), (90000.0, -335.0)]` |
| A-WIND | `AA-WINDOW                    PL0 bbox=(82500.0,-285.0,90000.0,-285.0) n=2 [(82500.0, -285.0), (90000.0, -285.0)]` |
| A-WIND | `AA-WINDOW                    PL0 bbox=(-239.0,-285.0,7500.0,-285.0) n=2 [(-239.0, -285.0), (7500.0, -285.0)]` |
| A-WIND | `AA-WINDOW                    PL0 bbox=(-289.0,-335.0,7500.0,-335.0) n=2 [(-289.0, -335.0), (7500.0, -335.0)]` |
| A-WIND | `AA-WINDOW                    PL0 bbox=(-300.0,-254.0,-46.0,0.0) n=3 [(-300.0, 0.0), (-300.0, -254.0), (-46.0, 0.0)]` |
| A-WIND | `AA-WINDOW                    PL0 bbox=(18950.0,3750.0,20750.0,3750.0) n=2 [(20750.0, 3750.0), (18950.0, 3750.0)]` |
| A-WIND | `建-窗                          PL0 bbox=(25600.0,8900.0,26900.0,8900.0) n=2 [(26900.0, 8900.0), (25600.0, 8900.0)]` |
| A-DOOR | `建-门扇                         L (101300.0,9300.0)->(103700.0,9300.0)` |


### SUP-COLS 钢柱包络矩形 38 个（S2，S-COLS，闭合矩形 PL；源工字 17 点细部亚像素取包络）

| 矩形（对角点） | 尺寸 |
|---|---|
| (0.0,0.0)–(200.0,250.0) | 200×250 |
| (0.0,8750.0)–(200.0,9000.0) | 200×250 |
| (3.0,4425.0)–(197.0,4575.0) | 194×150 |
| (7400.0,-0.0)–(7600.0,250.0) | 200×250 |
| (7400.0,8750.0)–(7600.0,9000.0) | 200×250 |
| (14900.0,-0.0)–(15100.0,250.0) | 200×250 |
| (14900.0,8750.0)–(15100.0,9000.0) | 200×250 |
| (22400.0,-0.0)–(22600.0,250.0) | 200×250 |
| (22400.0,8750.0)–(22600.0,9000.0) | 200×250 |
| (29900.0,-0.0)–(30100.0,250.0) | 200×250 |
| (29900.0,8750.0)–(30100.0,9000.0) | 200×250 |
| (37400.0,-0.0)–(37600.0,250.0) | 200×250 |
| (37400.0,8750.0)–(37600.0,9000.0) | 200×250 |
| (44900.0,-0.0)–(45100.0,250.0) | 200×250 |
| (44900.0,8750.0)–(45100.0,9000.0) | 200×250 |
| (51050.0,-0.0)–(51250.0,250.0) | 200×250 |
| (51050.0,8750.0)–(51250.0,9000.0) | 200×250 |
| (74900.0,-0.0)–(75100.0,250.0) | 200×250 |
| (74900.0,8750.0)–(75100.0,9000.0) | 200×250 |
| (82400.0,-0.0)–(82600.0,250.0) | 200×250 |
| (82400.0,8750.0)–(82600.0,9000.0) | 200×250 |
| (89900.0,-0.0)–(90100.0,250.0) | 200×250 |
| (89900.0,8750.0)–(90100.0,9000.0) | 200×250 |
| (97400.0,-0.0)–(97600.0,250.0) | 200×250 |
| (97400.0,8750.0)–(97600.0,9000.0) | 200×250 |
| (104800.0,-0.0)–(105000.0,250.0) | 200×250 |
| (104800.0,8750.0)–(105000.0,9000.0) | 200×250 |
| (104803.0,4425.0)–(104997.0,4575.0) | 194×150 |
| (51053.0,2125.0)–(51247.0,2275.0) | 194×150 |
| (62575.0,8750.0)–(62825.0,9000.0) | 250×250 |
| (51650.0,8750.0)–(51900.0,9000.0) | 250×250 |
| (62575.0,2400.0)–(62825.0,2650.0) | 250×250 |
| (51650.0,2400.0)–(51900.0,2650.0) | 250×250 |
| (73975.0,8750.0)–(74225.0,9000.0) | 250×250 |
| (73975.0,2400.0)–(74225.0,2650.0) | 250×250 |
| (73975.0,-0.0)–(74225.0,250.0) | 250×250 |
| (100100.0,9775.0)–(100350.0,10025.0) | 250×250 |
| (104650.0,9775.0)–(104900.0,10025.0) | 250×250 |

例外：_FZH FZ3 (15150,8500) / FZ9 (22350,8500) 按 scale [200,500] 插入（源 Y 拉伸，其余 [200,200]）。


### SUP-COLS-CAP 隔墙端头封口 38 线（S2，S-COLS）

| # | 线 |
|---|---|
| 1 | `COLUMN                       L (18600.0,9000.0)->(18600.0,8800.0)` |
| 2 | `COLUMN                       L (18600.0,8800.0)->(18400.0,8800.0)` |
| 3 | `COLUMN                       L (18400.0,8800.0)->(18400.0,9000.0)` |
| 4 | `COLUMN                       L (18400.0,9000.0)->(18600.0,9000.0)` |
| 5 | `COLUMN                       L (15400.0,8600.0)->(15400.0,8400.0)` |
| 6 | `COLUMN                       L (15400.0,8400.0)->(14900.0,8400.0)` |
| 7 | `COLUMN                       L (14900.0,8400.0)->(14900.0,8600.0)` |
| 8 | `COLUMN                       L (14900.0,8600.0)->(15400.0,8600.0)` |
| 9 | `COLUMN                       L (22300.0,9000.0)->(22300.0,8800.0)` |
| 10 | `COLUMN                       L (22150.0,8800.0)->(22150.0,9000.0)` |
| 11 | `COLUMN                       L (22150.0,9000.0)->(22350.0,9000.0)` |
| 12 | `COLUMN                       L (15400.0,9000.0)->(15400.0,8800.0)` |
| 13 | `COLUMN                       L (15400.0,8800.0)->(15200.0,8800.0)` |
| 14 | `COLUMN                       L (15200.0,8800.0)->(15200.0,9000.0)` |
| 15 | `COLUMN                       L (15200.0,9000.0)->(15400.0,9000.0)` |
| 16 | `COLUMN                       L (22600.0,3750.0)->(22600.0,3550.0)` |
| 17 | `COLUMN                       L (22600.0,3550.0)->(22400.0,3550.0)` |
| 18 | `COLUMN                       L (22400.0,3550.0)->(22400.0,3750.0)` |
| 19 | `COLUMN                       L (22400.0,3750.0)->(22600.0,3750.0)` |
| 20 | `COLUMN                       L (18600.0,3750.0)->(18600.0,3550.0)` |
| 21 | `COLUMN                       L (18600.0,3550.0)->(18400.0,3550.0)` |
| 22 | `COLUMN                       L (18400.0,3550.0)->(18400.0,3750.0)` |
| 23 | `COLUMN                       L (18400.0,3750.0)->(18600.0,3750.0)` |
| 24 | `COLUMN                       L (15100.0,3750.0)->(15100.0,3550.0)` |
| 25 | `COLUMN                       L (15100.0,3550.0)->(14900.0,3550.0)` |
| 26 | `COLUMN                       L (14900.0,3550.0)->(14900.0,3750.0)` |
| 27 | `COLUMN                       L (14900.0,3750.0)->(15100.0,3750.0)` |
| 28 | `COLUMN                       L (18600.0,5800.0)->(18600.0,5600.0)` |
| 29 | `COLUMN                       L (18600.0,5600.0)->(18400.0,5600.0)` |
| 30 | `COLUMN                       L (18400.0,5800.0)->(18600.0,5800.0)` |
| 31 | `COLUMN                       L (15100.0,6200.0)->(15100.0,6000.0)` |
| 32 | `COLUMN                       L (15100.0,6000.0)->(14900.0,6000.0)` |
| 33 | `COLUMN                       L (14900.0,6000.0)->(14900.0,6200.0)` |
| 34 | `COLUMN                       L (14900.0,6200.0)->(15100.0,6200.0)` |
| 35 | `COLUMN                       L (30150.0,9000.0)->(30350.0,9000.0)` |
| 36 | `COLUMN                       L (22700.0,9000.0)->(22900.0,9000.0)` |
| 37 | `COLUMN                       L (35150.0,9000.0)->(35350.0,9000.0)` |
| 38 | `COLUMN                       L (32900.0,9000.0)->(33100.0,9000.0)` |


### SUP-SLEEVE 套管/窗洞 X 矩（S5/S3）

| # | 矩形 | 对角线 | 目标图层 |
|---|---|---|---|
| S1 | (24525.1,8900.0)–(24674.9,9300.0) 闭合 | (24674.9,9300.0)→(24525.1,8900.0)、(24674.9,8900.0)→(24525.1,9300.0) | A-DOOR |
| S2 | (28075.1,8900.0)–(28224.9,9300.0) 闭合 | (28224.9,9300.0)→(28075.1,8900.0)、(28224.9,8900.0)→(28075.1,9300.0) | A-DOOR |
| S3 | (29525.1,8900.0)–(29674.9,9300.0) 闭合 | (29674.9,9300.0)→(29525.1,8900.0)、(29674.9,8900.0)→(29525.1,9300.0) | A-DOOR |
| W1 | (17000.0,8800.0)–(18300.0,9300.0) 闭合 | 对角两条 | A-EQPM（源暖留洞层，C1313 窗洞） |


### SUP-FIXT-LINES 洁具隔断/框线（S5，A-FIXT）

| # | 线 |
|---|---|
| 1 | `AA-洁具及厨具                     L (16615.0,7850.0)->(16615.0,7400.0)` |
| 2 | `AA-洁具及厨具                     L (16585.0,6165.0)->(16585.0,6650.0)` |
| 3 | `AA-洁具及厨具                     L (16585.0,8450.0)->(16585.0,8800.0)` |
| 4 | `AA-洁具及厨具                     L (18600.0,7815.0)->(20085.0,7815.0)` |
| 5 | `AA-洁具及厨具                     L (20115.0,7800.0)->(20115.0,8000.0)` |
| 6 | `AA-洁具及厨具                     L (20085.0,8000.0)->(20085.0,7815.0)` |
| 7 | `AA-洁具及厨具                     L (15100.0,4965.0)->(16585.0,4965.0)` |
| 8 | `AA-洁具及厨具                     L (16585.0,4965.0)->(16585.0,5450.0)` |
| 9 | `AA-洁具及厨具                     L (16615.0,5450.0)->(16615.0,4983.0)` |
| 10 | `AA-洁具及厨具                     L (16615.0,4850.0)->(16585.0,4850.0)` |
| 11 | `AA-洁具及厨具                     L (16585.0,7850.0)->(16615.0,7850.0)` |
| 12 | `AA-洁具及厨具                     L (16585.0,7365.0)->(16585.0,7850.0)` |
| 13 | `AA-洁具及厨具                     L (16615.0,8800.0)->(16615.0,8450.0)` |
| 14 | `AA-洁具及厨具                     L (16615.0,8450.0)->(16585.0,8450.0)` |
| 15 | `AA-洁具及厨具                     L (16585.0,6650.0)->(16615.0,6650.0)` |
| 16 | `AA-洁具及厨具                     L (16615.0,6650.0)->(16615.0,6184.0)` |
| 17 | `AA-洁具及厨具                     L (16615.0,7400.0)->(16615.0,7250.0)` |
| 18 | `AA-洁具及厨具                     L (16615.0,7250.0)->(16585.0,7250.0)` |
| 19 | `AA-洁具及厨具                     L (16585.0,7250.0)->(16585.0,7335.0)` |
| 20 | `AA-洁具及厨具                     L (18600.0,7785.0)->(20085.0,7785.0)` |
| 21 | `AA-洁具及厨具                     L (15100.0,7335.0)->(16585.0,7335.0)` |
| 22 | `AA-洁具及厨具                     L (18600.0,6815.0)->(20085.0,6815.0)` |
| 23 | `AA-洁具及厨具                     L (18600.0,6785.0)->(20085.0,6785.0)` |
| 24 | `AA-洁具及厨具                     L (20115.0,5800.0)->(20115.0,6100.0)` |
| 25 | `AA-洁具及厨具                     L (20115.0,6100.0)->(20085.0,6100.0)` |
| 26 | `AA-洁具及厨具                     L (20085.0,6100.0)->(20085.0,5800.0)` |
| 27 | `AA-洁具及厨具                     L (20085.0,6785.0)->(20085.0,6700.0)` |
| 28 | `AA-洁具及厨具                     L (20085.0,6700.0)->(20115.0,6700.0)` |
| 29 | `AA-洁具及厨具                     L (20115.0,6700.0)->(20115.0,6800.0)` |
| 30 | `AA-洁具及厨具                     L (20115.0,6800.0)->(20115.0,7100.0)` |
| 31 | `AA-洁具及厨具                     L (20115.0,7100.0)->(20085.0,7100.0)` |
| 32 | `AA-洁具及厨具                     L (20085.0,7100.0)->(20085.0,6815.0)` |
| 33 | `AA-洁具及厨具                     L (20085.0,7785.0)->(20085.0,7700.0)` |
| 34 | `AA-洁具及厨具                     L (20085.0,7700.0)->(20115.0,7700.0)` |
| 35 | `AA-洁具及厨具                     L (20115.0,7700.0)->(20115.0,7800.0)` |
| 36 | `AA-洁具及厨具                     L (20115.0,8000.0)->(20085.0,8000.0)` |
| 37 | `AA-洁具及厨具                     L (20085.0,8800.0)->(20085.0,8600.0)` |
| 38 | `AA-洁具及厨具                     L (20085.0,8600.0)->(20115.0,8600.0)` |
| 39 | `AA-洁具及厨具                     L (20115.0,8600.0)->(20115.0,8800.0)` |
| 40 | `AA-洁具及厨具                     L (15100.0,4935.0)->(16585.0,4935.0)` |
| 41 | `AA-洁具及厨具                     L (16585.0,5450.0)->(16615.0,5450.0)` |
| 42 | `AA-洁具及厨具                     L (16615.0,6050.0)->(16585.0,6050.0)` |
| 43 | `AA-洁具及厨具                     L (16585.0,6050.0)->(16585.0,6135.0)` |
| 44 | `AA-洁具及厨具                     L (16615.0,6199.0)->(16615.0,6050.0)` |
| 45 | `AA-洁具及厨具                     L (16585.0,3750.0)->(16585.0,4250.0)` |
| 46 | `AA-洁具及厨具                     L (16585.0,4250.0)->(16615.0,4250.0)` |
| 47 | `AA-洁具及厨具                     L (16615.0,4250.0)->(16615.0,3750.0)` |
| 48 | `AA-洁具及厨具                     L (16615.0,4998.0)->(16615.0,4850.0)` |
| 49 | `AA-洁具及厨具                     L (16585.0,4850.0)->(16585.0,4935.0)` |
| 50 | `AA-洁具及厨具                     L (15100.0,6135.0)->(16585.0,6135.0)` |
| 51 | `AA-洁具及厨具                     L (15100.0,6165.0)->(16585.0,6165.0)` |
| 52 | `AA-洁具及厨具                     L (15100.0,7365.0)->(16585.0,7365.0)` |
| 53 | `AA-洁具及厨具                     L (18000.0,7585.0)->(18400.0,7585.0)` |
| 54 | `AA-洁具及厨具                     L (18000.0,7615.0)->(18400.0,7615.0)` |
| 55 | `AA-洁具及厨具                     L (18000.0,7585.0)->(18000.0,7615.0)` |
| 56 | `AA-洁具及厨具                     L (18000.0,6685.0)->(18400.0,6685.0)` |
| 57 | `AA-洁具及厨具                     L (18000.0,6715.0)->(18400.0,6715.0)` |
| 58 | `AA-洁具及厨具                     L (18000.0,6685.0)->(18000.0,6715.0)` |
| 59 | `AA-洁具及厨具                     L (18000.0,5785.0)->(18400.0,5785.0)` |
| 60 | `AA-洁具及厨具                     L (18000.0,5815.0)->(18400.0,5815.0)` |
| 61 | `AA-洁具及厨具                     L (18000.0,5785.0)->(18000.0,5815.0)` |
| 62 | `建-洁具 管井框 PL0 开放 5 点：(32350.0,3550.0)→(32950.0,3550.0)→(32950.0,9000.0)→(32350.0,9000.0)→(32350.0,3550.0)` |
| 63 | `建-洁具 台盆框 PL1 闭合 5 点：(18600.0,5000.0)→(21000.0,5000.0)→(21100.0,5100.0)→(21100.0,5600.0)→(18600.0,5600.0)` |


### SUP-HATCH-G 地面填充 29 区（S4；多孔 BOUNDARY，其余 REAL）

| 包络 | 图案 | 目标图层 | 处置 |
|---|---|---|---|
| `69000.2,-2764.6,69060.2,-2314.6` | SOLID s1.0 | A-ANNO-SYMB | REAL |
| `14900.0,-0.0,15100.0,1300.0` | 多孔材料 s100.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `22600.0,8400.0,22700.0,9000.0` | 多孔材料 s75.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `22600.0,8900.0,25150.0,9000.0` | 多孔材料 s75.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `25150.0,8900.0,25600.0,9000.0` | 多孔材料 s75.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `26900.2,8900.0,28750.0,9000.0` | 多孔材料 s75.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `28750.0,8900.0,29825.0,9000.0` | 多孔材料 s75.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `29725.0,8650.0,29825.0,9000.0` | 多孔材料 s75.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `29725.0,8650.0,30275.0,8750.0` | 多孔材料 s75.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `30175.0,8650.0,30275.0,9000.0` | 多孔材料 s75.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `30175.0,8900.0,32350.0,9000.0` | 多孔材料 s75.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `26350.0,3550.0,28750.0,3650.0` | 多孔材料 s75.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `25150.0,3550.0,25300.0,3650.0` | 多孔材料 s75.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `32250.0,3550.0,32350.0,9000.0` | 多孔材料 s75.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `23750.0,3550.0,25150.0,3650.0` | 多孔材料 s75.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `25100.0,3616.7,25200.0,8933.3` | 多孔材料 s75.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `28700.0,3616.7,28800.0,8933.3` | 多孔材料 s75.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `14900.0,2800.0,15100.0,3550.0` | 多孔材料 s100.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `29950.0,3550.0,32350.0,3650.0` | 多孔材料 s75.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `28750.0,3550.0,28900.0,3650.0` | 多孔材料 s75.0 | A-HATCH | BOUNDARY（只画闭合环） |
| `18400.0,8800.0,18600.0,9000.0` | SOLID s1.0 | A-HATCH | REAL |
| `14900.0,8400.0,15400.0,8600.0` | SOLID s1.0 | A-HATCH | REAL |
| `15200.0,8800.0,15400.0,9000.0` | SOLID s1.0 | A-HATCH | REAL |
| `22400.0,3550.0,22600.0,3750.0` | SOLID s1.0 | A-HATCH | REAL |
| `18400.0,3550.0,18600.0,3750.0` | SOLID s1.0 | A-HATCH | REAL |
| `14900.0,3550.0,15100.0,3750.0` | SOLID s1.0 | A-HATCH | REAL |
| `18400.0,5600.0,18600.0,5800.0` | SOLID s1.0 | A-HATCH | REAL |
| `14900.0,6000.0,15100.0,6200.0` | SOLID s1.0 | A-HATCH | REAL |
| `59900.0,4300.0,60100.0,9000.0` | ANSI33 s20.0 | A-WALL | REAL |

注：多孔材料 19 区边界环顶点见本表附录（逐环列点，由 hatch loops 导出）。


### SUP-PUB-LOOPS 降级图案边界环全顶点（S4/S5，只画闭合环，A-HATCH）


#### 地面
| `PUB_HATCH 多孔材料 s=100.0 n=4 [(14900.0, 1300.0), (14900.0, -0.0), (15100.0, 0.0), (15100.0, 1300.0)]` |
| `PUB_HATCH 多孔材料 s=75.0 n=4 [(22700.0, 8900.0), (22600.0, 9000.0), (22600.0, 8400.0), (22700.0, 8400.0)]` |
| `PUB_HATCH 多孔材料 s=75.0 n=5 [(25150.0, 8933.3), (25150.0, 9000.0), (22600.0, 9000.0), (22700.0, 8900.0), (25100.0, 8900.0)]` |
| `PUB_HATCH 多孔材料 s=75.0 n=5 [(25600.0, 9000.0), (25150.0, 9000.0), (25150.0, 8933.3), (25200.0, 8900.0), (25600.0, 8900.0)]` |
| `PUB_HATCH 多孔材料 s=75.0 n=5 [(28750.0, 8933.3), (28750.0, 9000.0), (26900.2, 9000.0), (26900.2, 8900.0), (28700.0, 8900.0)]` |
| `PUB_HATCH 多孔材料 s=75.0 n=5 [(29725.0, 8900.0), (29825.0, 9000.0), (28750.0, 9000.0), (28750.0, 8933.3), (28800.0, 8900.0)]` |
| `PUB_HATCH 多孔材料 s=75.0 n=4 [(29825.0, 9000.0), (29725.0, 8900.0), (29725.0, 8650.0), (29825.0, 8750.0)]` |
| `PUB_HATCH 多孔材料 s=75.0 n=4 [(30275.0, 8650.0), (30175.0, 8750.0), (29825.0, 8750.0), (29725.0, 8650.0)]` |
| `PUB_HATCH 多孔材料 s=75.0 n=4 [(30275.0, 8900.0), (30175.0, 9000.0), (30175.0, 8750.0), (30275.0, 8650.0)]` |
| `PUB_HATCH 多孔材料 s=75.0 n=4 [(32250.0, 8900.0), (32350.0, 9000.0), (30175.0, 9000.0), (30275.0, 8900.0)]` |
| `PUB_HATCH 多孔材料 s=75.0 n=5 [(28700.0, 3650.0), (26350.0, 3650.0), (26350.0, 3550.0), (28750.0, 3550.0), (28750.0, 3616.7)]` |
| `PUB_HATCH 多孔材料 s=75.0 n=5 [(25150.0, 3550.0), (25300.0, 3550.0), (25300.0, 3650.0), (25200.0, 3650.0), (25150.0, 3616.7)]` |
| `PUB_HATCH 多孔材料 s=75.0 n=4 [(32350.0, 9000.0), (32250.0, 8900.0), (32250.0, 3650.0), (32350.0, 3550.0)]` |
| `PUB_HATCH 多孔材料 s=75.0 n=5 [(25100.0, 3650.0), (23750.0, 3650.0), (23750.0, 3550.0), (25150.0, 3550.0), (25150.0, 3616.7)]` |
| `PUB_HATCH 多孔材料 s=75.0 n=6 [(25150.0, 8933.3), (25100.0, 8900.0), (25100.0, 3650.0), (25150.0, 3616.7), (25200.0, 3650.0), (25200.0, 8900.0)]` |
| `PUB_HATCH 多孔材料 s=75.0 n=6 [(28750.0, 8933.3), (28700.0, 8900.0), (28700.0, 3650.0), (28750.0, 3616.7), (28800.0, 3650.0), (28800.0, 8900.0)]` |
| `PUB_HATCH 多孔材料 s=100.0 n=4 [(15100.0, 3550.0), (14900.0, 3550.0), (14900.0, 2800.0), (15100.0, 2800.0)]` |
| `PUB_HATCH 多孔材料 s=75.0 n=4 [(32250.0, 3650.0), (29950.0, 3650.0), (29950.0, 3550.0), (32350.0, 3550.0)]` |
| `PUB_HATCH 多孔材料 s=75.0 n=5 [(28750.0, 3550.0), (28900.0, 3550.0), (28900.0, 3650.0), (28800.0, 3650.0), (28750.0, 3616.7)]` |

#### 后立面
| `建-幕墙 碎沙 s=20.0 n=4 [(31350.1, 0.0), (31285.1, 0.0), (31285.1, 6000.0), (31350.1, 6000.0)]` |
| `建-填充 碎沙 s=20.0 n=4 [(41915.1, 0.0), (41850.1, 0.0), (41850.1, 6000.0), (41915.1, 6000.0)]` |
| `建-填充 MUDST s=50.0 n=4 [(99700.5, 4200.0), (100400.3, 4200.0), (100400.3, -0.0), (99700.5, -0.0)]` |
| `建-填充 MUDST s=50.0 n=4 [(104600.4, 4200.0), (105300.3, 4200.0), (105300.3, -0.0), (104600.4, -0.0)]` |
| `建-填充 MUDST s=50.0 n=4 [(-299.9, 4200.5), (400.0, 4200.5), (400.0, -0.0), (-299.9, -0.0)]` |
| `建-填充 MUDST s=50.0 n=4 [(4650.2, 4200.5), (5299.9, 4200.5), (5299.9, 0.0), (4650.2, 0.0)]` |
| `建-填充 纤维材料 s=50.0 n=4 [(31350.1, 4700.0), (31350.1, 6000.0), (41850.1, 6000.0), (41850.1, 4700.0)]` |

#### 正立面
| `建-填充 能通行的沼泽地 s=97.5 n=4 [(51550.5, 4700.0), (73650.3, 4700.0), (73650.3, 6000.0), (51550.5, 6000.0)]` |
| `建-填充 碎沙 s=20.0 n=4 [(51550.5, -0.0), (51485.5, -0.0), (51485.5, 6000.0), (51550.5, 6000.0)]` |
| `建-填充 碎沙 s=20.0 n=4 [(63150.3, 65.0), (63085.3, 65.0), (63085.3, 4699.6), (63150.3, 4699.6)]` |
| `建-填充 碎沙 s=20.0 n=4 [(51550.3, 0.0), (51550.3, 65.0), (63150.3, 65.0), (63150.3, 0.0)]` |
| `建-填充 碎沙 s=20.0 n=4 [(73715.3, -0.0), (73650.3, -0.0), (73650.1, 6000.0), (73715.1, 6000.0)]` |

#### 屋面
| `建-填充 能通行的沼泽地 s=97.5 n=4 [(51650.0, 900.0), (73650.0, 900.0), (73650.0, -300.0), (51650.0, -300.0)]` |
| `建-填充 纤维材料 s=50.0 n=4 [(63150.0, 9000.0), (73650.0, 9000.0), (73650.0, 9300.0), (63150.0, 9300.0)]` |


### SUP-GABLE2 山墙图形（轮廓/填充/节点）

| 图形 | 目标图层 | 源行 |
|---|---|---|
| hatch ANSI33 s120.0（REAL，builtin） | A-HATCH | `[[(9300.0, -25760.4), (-235.0, -25760.4), (-235.0, -19825.4), (9300.0, -19825.4)]]` |
| hatch ANSI37 s25.0（REAL，builtin） | A-HATCH | `[[(-300.0, -25760.4), (-300.0, -25825.4), (9300.0, -25825.4), (9300.0, -25760.4)]]` |
| hatch ANSI37 s25.0（REAL，builtin） | A-HATCH | `[[(-300.0, -19760.4), (-300.0, -19825.4), (9300.0, -19825.4), (9300.0, -19760.4)]]` |
| hatch ANSI37 s25.0（REAL，builtin） | A-HATCH | `[[(-235.0, -19825.4), (-300.0, -19825.4), (-300.0, -25760.4), (-235.0, -25760.4)]]` |
| 地坪线 | A-SITE | 见 SUP-SITE-ELEV（宽 100，不重复列点） |
| 图形 | A-WALL | `Polyline 建-墙          closed=False [(-300.0, -19825.4), (-300.0, -25760.4)]` |
| 图形 | A-CURT | `Polyline 建-幕墙         closed=False [(9300.0, -25760.4), (-300.0, -25760.4)]` |
| 图形 | A-CURT | `Polyline 建-幕墙         closed=False [(9300.0, -19760.4), (-300.0, -19760.4)]` |
| 图形 | A-CURT | `Polyline 建-幕墙         closed=False [(9235.0, -19825.4), (9235.0, -25760.4)]` |
| 图形 | A-CURT | `Polyline 建-幕墙         closed=False [(-300.0, -19825.4), (9300.0, -19825.4)]` |
| 图形 | A-CURT | `Polyline 建-幕墙         closed=False [(-300.0, -19760.4), (-300.0, -25825.4), (9300.0, -25825.4), (9300.0, -19760.4)]` |
| 图形 | A-DETL | `Polyline 建-节点-3号笔     closed=False [(-300.0, -25910.4), (-300.0, -19760.4), (9300.0, -19760.4), (9300.0, -25910.4)]` |


### SUP-GABLE1 山墙图形（轮廓/填充/节点）

| 图形 | 目标图层 | 源行 |
|---|---|---|
| hatch ANSI33 s120.0（REAL，builtin） | A-HATCH | `[[(-300.0, 200.0), (9235.0, 200.0), (9235.0, 6135.0), (-300.0, 6135.0)]]` |
| hatch ANSI37 s25.0（REAL，builtin） | A-HATCH | `[[(9300.0, 200.0), (9300.0, 135.0), (-300.0, 135.0), (-300.0, 200.0)]]` |
| hatch ANSI37 s25.0（REAL，builtin） | A-HATCH | `[[(9300.0, 6200.0), (9300.0, 6135.0), (-300.0, 6135.0), (-300.0, 6200.0)]]` |
| hatch ANSI37 s25.0（REAL，builtin） | A-HATCH | `[[(9235.0, 6135.0), (9300.0, 6135.0), (9300.0, 200.0), (9235.0, 200.0)]]` |
| 地坪线 | A-SITE | 见 SUP-SITE-ELEV（宽 100，不重复列点） |
| 图形 | A-WALL | `Polyline 建-墙          closed=False [(9300.0, 6135.0), (9300.0, 200.0)]` |
| 图形 | A-CURT | `Polyline 建-幕墙         closed=False [(-300.0, 200.0), (9300.0, 200.0)]` |
| 图形 | A-CURT | `Polyline 建-幕墙         closed=False [(-300.0, 6200.0), (9300.0, 6200.0)]` |
| 图形 | A-CURT | `Polyline 建-幕墙         closed=False [(-235.0, 6135.0), (-235.0, 200.0)]` |
| 图形 | A-CURT | `Polyline 建-幕墙         closed=False [(9300.0, 6135.0), (-300.0, 6135.0)]` |
| 图形 | A-CURT | `Polyline 建-幕墙         closed=False [(9300.0, 6200.0), (9300.0, 135.0), (-300.0, 135.0), (-300.0, 6200.0)]` |
| 图形 | A-DETL | `Polyline 建-节点-3号笔     closed=False [(9300.0, 50.0), (9300.0, 6200.0), (-300.0, 6200.0), (-300.0, 50.0)]` |


### SUP-ROOF 屋面图形/雨水（S2/S5；沟/斗块按 spec）

| L | (74700.0,4400.0)→(74700.0,8905.0) | A-ROOF-DRAIN |
| L | (90000.0,8500.0)→(90000.0,9000.0) | A-ROOF |
| L | (73650.0,9300.0)→(73650.0,9000.0) | A-FRAM |
| L | (73650.0,900.0)→(73650.0,-300.0) | A-ROOF |
| L | (74700.0,0.0)→(73650.0,0.0) | A-ROOF |
| PL1 | [(0.0, 8500.0), (51250.0, 8500.0), (51250.0, 0.0), (0.0, 0.0)] | A-SITE |
| PL1 | [(-300.0, 9300.0), (-300.0, -300.0), (51550.0, -300.0), (51550.0, 9300.0)] | A-ROOF |
| PL1 | [(0.0, 9000.0), (0.0, 0.0), (51250.0, 0.0), (51250.0, 9000.0)] | A-ROOF |
| PL1 | [(105000.0, 8500.0), (75100.0, 8500.0), (75100.0, 0.0), (105000.0, 0.0)] | A-SITE |
| PL0 | [(51650.0, -300.0), (73550.0, -300.0)] | A-ROOF |
| PL0 | [(74700.0, 9300.0), (51650.0, 9300.0), (51650.0, -300.0), (74700.0, -300.0), (74700.0, 9300.0)] | A-ROOF |
| PL0 | [(51650.0, 900.0), (73650.0, 900.0)] | A-ROOF |
| PL0 | [(51750.0, 900.0), (51750.0, 9000.0)] | A-SITE |
| PL1 | [(74800.0, -300.0), (74800.0, 9300.0), (105300.0, 9300.0), (105300.0, -300.0)] | A-ROOF |
| PL1 | [(75100.0, 0.0), (105000.0, 0.0), (105000.0, 9000.0), (75100.0, 9000.0)] | A-ROOF |
| PL0 | [(73650.0, 9000.0), (63150.0, 9000.0), (63150.0, 9300.0), (73650.0, 9300.0)] | A-FRAM |
| hatch ANSI32 s100（REAL） | [(74700.0, 900.0), (74700.0, 4250.0), (51650.0, 4250.0), (51650.0, 900.0)] | A-ROOF |
| hatch ANSI32 s100（REAL） | [(51750.0, 4750.0), (74700.0, 4750.0), (74700.0, 9000.0), (51750.0, 9000.0)] | A-ROOF |
| hatch ANSI32 s100（REAL） | [(0.0, 8500.0), (51250.0, 8500.0), (51250.0, 0.0), (0.0, 0.0)] | A-ROOF |
| hatch ANSI32 s100（REAL） | [(105000.0, 8500.0), (75100.0, 8500.0), (75100.0, 0.0), (105000.0, 0.0)] | A-ROOF |
| hatch ANSI32 s100（REAL） | [(73650.0, 900.0), (74700.0, 900.0), (74700.0, 0.0), (73650.0, 0.0)] | A-ROOF |


### SUP-ROOF-RAIN 屋面雨水圈弧（S5）

| 整圆 r112.5 @(97850.0,8750.0) | A-ROOF-DRAIN | VPIPE-雨水 |
| 整圆 r112.5 @(98250.0,8750.0) | A-ROOF-DRAIN | VPIPE-雨水 |
| 整圆 r112.5 @(52100.0,4500.0) | A-ROOF-DRAIN | VPIPE-雨水 |
| 整圆 r112.5 @(37200.0,8750.0) | A-ROOF-DRAIN | VPIPE-雨水 |
| 整圆 r112.5 @(7150.0,8750.0) | A-ROOF-DRAIN | VPIPE-雨水 |
| 整圆 r112.5 @(6750.0,8750.0) | A-ROOF-DRAIN | VPIPE-雨水 |
| 整圆 r112.5 @(82850.0,8750.0) | A-ROOF-DRAIN | VPIPE-雨水 |
| 整圆 r112.5 @(45300.0,8750.0) | A-ROOF-DRAIN | VPIPE-雨水 |
| 3/4 弧 r112.5 @RD6(74375,4500)：135°→45° 逆时针（`arc {center,radius,start:135,end:45}`，270°） | A-ROOF-DRAIN | VPIPE-雨水 |
| ZDHJ 短线 2：(22510,9000)→(22510,8500)、(22490,9000)→(22490,8500) | A-DETL | ZDHJ |
| 声明：北沟 (6750/45300/98250,8750) 3 无斗圆不画（repair-closeout ⑤）。 | — | — |


### SUP-ROOF-STRIP 屋面构造条带（S5，降级画边界＋分格线）

| # | 内容 |
|---|---|
| S1-框 | 沼泽地带边界闭合环：(51650,-300)→(73650,-300)→(73650,900)→(51650,900)，A-HATCH（只画边界，图案待投放） |
| S1-t1–15 | 分格线 15 条（y-300→900，A-SITE）：x=52849、54249、55649、57049、58449、59849、61299、62749、64199、65699、67199、68699、70199、71699、73199 |
| S1-小块 | ANSI32 小块 (73650,0)–(74700,900) REAL（A-ROOF） |
| N1-框 | 纤维带边界闭合环：(63150,9000)→(73650,9000)→(73650,9300)→(63150,9300)，A-HATCH（只画边界） |
| N1-框线 | CDCC 外框线 (73650,9000)→(63150,9000)→(63150,9300)→(73650,9300)，A-FRAM |


### SUP-ELEV-REAR 后立面图形（S2–S7；块 MC1/入口按 spec，22 圆按 spec OF，其余逐项）

| 图形 | 图案/参数 | 目标图层 | 源行 |
|---|---|---|---|
| 图形 | — | A-SITE | `0 PL0 bbox=(5300.1,-149.5,99700.5,-149.5) n=2 [(5300.1, -149.5), (99700.5, -149.5)]` |
| 图形 | — | A-SITE | `0 PL1 bbox=(3765.1,-0.0,4600.2,53.7) n=4 [(3765.1, -0.0), (4600.2, -0.0), (4600.2, 53.7), (3765.1, 53.7)]` |
| 图形 | — | A-SITE | `0 PL1 bbox=(400.0,-0.0,1235.1,91.2) n=4 [(1235.1, -0.0), (400.0, -0.0), (400.0, 91.2), (1235.1, 91.2)]` |
| 图形 | — | A-SITE | `0 PL0 bbox=(-6826.8,-150.0,-300.7,-150.0) n=2 [(-300.7, -150.0), (-6826.8, -150.0)]` |
| 图形 | — | A-SITE | `0 PL0 bbox=(105299.4,-150.0,112442.2,-150.0) n=2 [(105299.4, -150.0), (112442.2, -150.0)]` |
| 图形 | — | A-ANNO-ELEV | `A-DIM_ELEV L (40250.1,-0.0)->(42550.1,-0.0)` |
| 图形 | — | A-DETL | `A-LINE PL0 bbox=(31350.1,-0.0,41850.1,4700.0) n=3 [(31350.1, -0.0), (32013.0, 4089.0), (41850.1, 4700.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL1 bbox=(93035.1,1035.0,94465.1,2465.0) n=4 [(94465.1, 1035.0), (93035.1, 1035.0), (93035.1, 2465.0), (94465.1, 2465.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL0 bbox=(93150.1,1150.0,94350.1,2350.0) n=3 [(93150.1, 1150.0), (93750.1, 2350.0), (94350.1, 1150.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL1 bbox=(63150.1,1150.0,64350.1,2350.0) n=4 [(64350.1, 1150.0), (63150.1, 1150.0), (63150.1, 2350.0), (64350.1, 2350.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL1 bbox=(63100.1,1100.0,64400.1,2400.0) n=4 [(64400.1, 1100.0), (63100.1, 1100.0), (63100.1, 2400.0), (64400.1, 2400.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL1 bbox=(63035.1,1035.0,64465.1,2465.0) n=4 [(64465.1, 1035.0), (63035.1, 1035.0), (63035.1, 2465.0), (64465.1, 2465.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL0 bbox=(63150.1,1150.0,64350.1,2350.0) n=3 [(63150.1, 1150.0), (63750.1, 2350.0), (64350.1, 1150.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL1 bbox=(56400.1,1150.0,57600.1,2350.0) n=4 [(57600.1, 1150.0), (56400.1, 1150.0), (56400.1, 2350.0), (57600.1, 2350.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL1 bbox=(56350.1,1100.0,57650.1,2400.0) n=4 [(57650.1, 1100.0), (56350.1, 1100.0), (56350.1, 2400.0), (57650.1, 2400.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL1 bbox=(56285.1,1035.0,57715.1,2465.0) n=4 [(57715.1, 1035.0), (56285.1, 1035.0), (56285.1, 2465.0), (57715.1, 2465.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL0 bbox=(56400.1,1150.0,57600.1,2350.0) n=3 [(56400.1, 1150.0), (57000.1, 2350.0), (57600.1, 1150.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL1 bbox=(49650.2,1150.0,50850.2,2350.0) n=4 [(50850.2, 1150.0), (49650.2, 1150.0), (49650.2, 2350.0), (50850.2, 2350.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL1 bbox=(49600.2,1100.0,50900.2,2400.0) n=4 [(50900.2, 1100.0), (49600.2, 1100.0), (49600.2, 2400.0), (50900.2, 2400.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL1 bbox=(49535.2,1035.0,50965.2,2465.0) n=4 [(50965.2, 1035.0), (49535.2, 1035.0), (49535.2, 2465.0), (50965.2, 2465.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL0 bbox=(49650.2,1150.0,50850.2,2350.0) n=3 [(49650.2, 1150.0), (50250.2, 2350.0), (50850.2, 1150.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL1 bbox=(78035.1,1035.0,79465.1,2465.0) n=4 [(79465.1, 1035.0), (78035.1, 1035.0), (78035.1, 2465.0), (79465.1, 2465.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL0 bbox=(78150.1,1150.0,79350.1,2350.0) n=3 [(78150.1, 1150.0), (78750.1, 2350.0), (79350.1, 1150.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL1 bbox=(70535.1,1035.0,71965.1,2465.0) n=4 [(71965.1, 1035.0), (70535.1, 1035.0), (70535.1, 2465.0), (71965.1, 2465.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL0 bbox=(70650.1,1150.0,71850.1,2350.0) n=3 [(70650.1, 1150.0), (71250.1, 2350.0), (71850.1, 1150.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL1 bbox=(86635.2,1035.0,88065.2,2465.0) n=4 [(88065.2, 1035.0), (86635.2, 1035.0), (86635.2, 2465.0), (88065.2, 2465.0)]` |
| 图形 | — | A-WIND | `A-WINDOW PL0 bbox=(86750.2,1150.0,87950.2,2350.0) n=3 [(86750.2, 1150.0), (87350.2, 2350.0), (87950.2, 1150.0)]` |
| `86750.2,3199.9,87950.2,3499.9` | ANSI32 s20.0 | A-HATCH | REAL | `A-百叶`
| `(400.0,-0.0,1235.1,91.2)` 闭合环 `[(1235.1,-0.0),(400.0,-0.0),(400.0,91.2),(1235.1,91.2)]` | ANSI37 s25.0 nominal（引擎有效值见 SUP-HATCH-FIX） | A-CURT | REAL | `建-幕墙` |
| `(3765.1,-0.0,4600.2,53.7)` 闭合环 `[(3765.1,-0.0),(4600.2,-0.0),(4600.2,53.7),(3765.1,53.7)]` | ANSI37 s25.0 nominal（引擎有效值见 SUP-HATCH-FIX） | A-CURT | REAL | `建-幕墙` |
| 西带包络 `(-300,5000,31285,5935)` | ANSI37 s25.0 | — | 不画（源 loop 引擎渲染为空，已验证 crop，见 closeout §10） | `建-幕墙` |
| 图形 | — | A-WIND | `AA-WINDOW PL1 bbox=(93150.1,1150.0,94350.1,2350.0) n=4 [(94350.1, 1150.0), (93150.1, 1150.0), (93150.1, 2350.0), (94350.1, 2350.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL1 bbox=(93100.1,1100.0,94400.1,2400.0) n=4 [(94400.1, 1100.0), (93100.1, 1100.0), (93100.1, 2400.0), (94400.1, 2400.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL1 bbox=(78150.1,1150.0,79350.1,2350.0) n=4 [(79350.1, 1150.0), (78150.1, 1150.0), (78150.1, 2350.0), (79350.1, 2350.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL1 bbox=(78100.1,1100.0,79400.1,2400.0) n=4 [(79400.1, 1100.0), (78100.1, 1100.0), (78100.1, 2400.0), (79400.1, 2400.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL1 bbox=(70650.1,1150.0,71850.1,2350.0) n=4 [(71850.1, 1150.0), (70650.1, 1150.0), (70650.1, 2350.0), (71850.1, 2350.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL1 bbox=(70600.1,1100.0,71900.1,2400.0) n=4 [(71900.1, 1100.0), (70600.1, 1100.0), (70600.1, 2400.0), (71900.1, 2400.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL1 bbox=(86750.2,1150.0,87950.2,2350.0) n=4 [(87950.2, 1150.0), (86750.2, 1150.0), (86750.2, 2350.0), (87950.2, 2350.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL1 bbox=(86700.2,1100.0,88000.2,2400.0) n=4 [(88000.2, 1100.0), (86700.2, 1100.0), (86700.2, 2400.0), (88000.2, 2400.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL1 bbox=(86700.2,3149.9,88000.2,3549.9) n=4 [(86700.2, 3549.9), (88000.2, 3549.9), (88000.2, 3149.9), (86700.2, 3149.9)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL1 bbox=(86750.2,3199.9,87950.2,3499.9) n=4 [(86750.2, 3499.9), (87950.2, 3499.9), (87950.2, 3199.9), (86750.2, 3199.9)]` |
| `100534.1,2940.1,100733.6,3059.8` | SOLID s1.0 | A-DETL | REAL | `L-细线`
| `4265.1,2940.1,4464.6,3059.8` | SOLID s1.0 | A-DETL | REAL | `L-细线`
| 图形 | — | A-SITE | `STAIR PL0 bbox=(100100.4,-0.0,104900.5,-0.0) n=2 [(100100.4, -0.0), (104900.5, 0.0)]` |
| `104662.5,-100.0,104900.5,-35.1` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `86635.2,3084.9,88065.2,3614.9` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `81263.2,-0.0,105235.1,5935.0` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `30300.1,63.8,31285.1,5935.0` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `6875.0,100.0,7025.0,250.0` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `3767.5,53.4,4650.2,4200.5` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `-235.2,-6.9,30200.1,5935.0` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `350.1,91.2,1238.2,4200.5` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `-299.9,5935.0,16333.1,6000.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `52933.1,5935.0,53450.1,6000.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `53550.1,5935.0,105300.1,6000.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `16433.1,5935.0,30200.1,6000.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `30300.1,5935.0,31285.1,6000.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `41915.1,5935.0,52933.1,6000.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `5299.8,-65.0,11516.4,-0.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `11516.4,-0.0,21270.4,-0.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `79143.0,-64.0,99700.1,0.9` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `53450.1,-64.3,79150.1,1.1` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `30300.1,-63.9,31350.1,0.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `11516.6,-63.9,30200.1,-0.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `41850.1,-64.4,53450.1,0.6` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `51099.7,-0.0,51517.7,-0.0` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `69100.1,3600.0,72000.1,3600.0` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `72000.1,1649.9,73250.1,1649.9` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `56685.1,3084.9,57315.1,3084.9` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `69100.1,799.9,69100.1,1699.9` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `69100.1,3300.0,71900.1,3300.0` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `41915.1,-8.1,76927.5,5943.1` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `77750.1,2999.9,79000.1,2999.9` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `79465.1,-4.8,81500.1,3000.0` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `76782.9,-50.0,81500.1,5935.0` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `41850.1,0.0,41915.1,6000.0` | 碎沙 s20.0 | A-HATCH | BOUNDARY（只画闭合环，不套图案） | `建-填充`
| `105235.1,5000.0,105300.1,5935.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `99700.5,-0.0,100400.3,4200.0` | MUDST s50.0 | A-HATCH | BOUNDARY（只画闭合环，不套图案） | `建-填充`
| `104600.4,-0.0,105300.3,4200.0` | MUDST s50.0 | A-HATCH | BOUNDARY（只画闭合环，不套图案） | `建-填充`
| `-299.9,-0.0,400.0,4200.5` | MUDST s50.0 | A-HATCH | BOUNDARY（只画闭合环，不套图案） | `建-填充`
| `4650.2,0.0,5299.9,4200.5` | MUDST s50.0 | A-HATCH | BOUNDARY（只画闭合环，不套图案） | `建-填充`
| `70406.6,-0.0,71965.1,1035.0` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `77906.6,-0.0,79465.1,1035.0` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `31350.1,4700.0,41850.1,6000.0` | 纤维材料 s50.0 | A-HATCH | BOUNDARY（只画闭合环，不套图案） | `建-填充`
| `103700.2,-0.0,103765.2,4200.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `101235.2,-0.0,101300.2,4200.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `103765.2,-0.0,104600.3,65.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `100400.1,-0.0,101235.2,65.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| 图形 | — | A-WALL | `建-墙 L (41850.1,-64.4)->(31350.1,-64.4)` |
| 图形 | — | A-WALL | `建-墙 PL1 bbox=(31350.1,4700.0,41850.1,6000.0) n=4 [(31350.1, 4700.0), (41850.1, 4700.0), (41850.1, 6000.0), (31350.1, 6000.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(80950.1,-65.0,99700.1,-65.0) n=2 [(99700.1, -65.0), (80950.1, -65.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(71850.1,-65.0,80950.1,-65.0) n=2 [(80950.1, -65.0), (71850.1, -65.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(53550.1,-65.0,69150.1,-65.0) n=2 [(69150.1, -65.0), (53550.1, -65.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(41915.1,-0.0,53450.1,-0.0) n=2 [(53450.1, -0.0), (41915.1, -0.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(41915.1,5935.0,53450.1,5935.0) n=2 [(41915.1, 5935.0), (53450.1, 5935.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(53550.1,-0.0,105300.1,5935.0) n=3 [(53550.1, 5935.0), (105300.1, 5935.0), (105300.1, -0.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(31350.1,-0.0,41850.1,-0.0) n=2 [(31350.1, -0.0), (41850.1, -0.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(31350.1,-0.0,31350.1,5935.0) n=2 [(31350.1, -0.0), (31350.1, 5935.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(31285.1,-0.0,31285.1,6000.0) n=2 [(31285.1, -0.0), (31285.1, 6000.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(41915.1,0.0,41915.1,6000.0) n=2 [(41915.1, 0.0), (41915.1, 6000.0)]` |
| 图形 | — | A-WALL | `建-墙 PL1 bbox=(93035.1,1035.0,94465.1,2465.0) n=4 [(94465.1, 1035.0), (93035.1, 1035.0), (93035.1, 2465.0), (94465.1, 2465.0)]` |
| 图形 | — | A-WALL | `建-墙 PL1 bbox=(63035.1,1035.0,64465.1,2465.0) n=4 [(64465.1, 1035.0), (63035.1, 1035.0), (63035.1, 2465.0), (64465.1, 2465.0)]` |
| 图形 | — | A-WALL | `建-墙 PL1 bbox=(56285.1,1035.0,57715.1,2465.0) n=4 [(57715.1, 1035.0), (56285.1, 1035.0), (56285.1, 2465.0), (57715.1, 2465.0)]` |
| 图形 | — | A-WALL | `建-墙 PL1 bbox=(49535.2,1035.0,50965.2,2465.0) n=4 [(50965.2, 1035.0), (49535.2, 1035.0), (49535.2, 2465.0), (50965.2, 2465.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(30200.1,-150.0,30200.1,6000.0) n=2 [(30200.1, -150.0), (30200.1, 6000.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(30300.1,-150.0,30300.1,6000.0) n=2 [(30300.1, -150.0), (30300.1, 6000.0)]` |
| 图形 | — | A-WALL | `建-墙 PL1 bbox=(78035.1,1035.0,79465.1,2465.0) n=4 [(79465.1, 1035.0), (78035.1, 1035.0), (78035.1, 2465.0), (79465.1, 2465.0)]` |
| 图形 | — | A-WALL | `建-墙 PL1 bbox=(70535.1,1035.0,71965.1,2465.0) n=4 [(71965.1, 1035.0), (70535.1, 1035.0), (70535.1, 2465.0), (71965.1, 2465.0)]` |
| 图形 | — | A-WALL | `建-墙 PL1 bbox=(86635.2,1035.0,88065.2,2465.0) n=4 [(88065.2, 1035.0), (86635.2, 1035.0), (86635.2, 2465.0), (88065.2, 2465.0)]` |
| 图形 | — | A-WALL | `建-墙 PL1 bbox=(86635.2,3084.9,88065.2,3614.9) n=4 [(86635.2, 3614.9), (88065.2, 3614.9), (88065.2, 3084.9), (86635.2, 3084.9)]` |
| insert A-CUR-01 | rot0 scale[-1,1] | A-CURT | `建-幕墙 B A$C997b2d93 @(3700.1,4200.0)` |
| insert A-CUR-01 | rot0 scale[-1,1] | A-CURT | `建-幕墙 B A$C997b2d93 @(1235.1,4200.0)` |
| `31285.1,0.0,31350.1,6000.0` | 碎沙 s20.0 | A-CURT | BOUNDARY（只画闭合环，不套图案） | `建-幕墙`
| `3765.1,-0.0,4600.2,53.7` | ANSI37 s25.0 | A-CURT | REAL | `建-幕墙`
| `400.0,-0.0,1235.1,91.2` | ANSI37 s25.0 | A-CURT | REAL | `建-幕墙`
| `-300.2,5000.0,31285.1,5935.0` | ANSI37 s25.0 | A-CURT | REAL | `建-幕墙`
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(-299.9,5935.0,105300.1,6000.0) n=3 [(-299.9, 5935.0), (-299.9, 6000.0), (105300.1, 6000.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(5299.8,-63.9,30200.1,-0.0) n=4 [(30200.1, -63.9), (5299.8, -63.9), (5299.8, -0.1), (30200.1, -0.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(30300.1,-63.8,31350.1,-0.0) n=4 [(30300.1, -0.0), (31350.1, 0.0), (31350.1, -63.8), (30300.1, -63.8)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(71850.1,-0.0,80950.1,-0.0) n=2 [(71850.1, -0.0), (80950.1, -0.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(105235.1,5000.0,105300.1,6000.0) n=4 [(105235.1, 5935.0), (105235.1, 5000.0), (105300.1, 5000.0), (105300.1, 6000.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(80950.1,-65.0,99700.1,-0.0) n=4 [(80950.1, -0.0), (99700.1, -0.1), (99700.1, -65.0), (80950.1, -65.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(69150.1,-65.0,80950.1,-65.0) n=2 [(80950.1, -65.0), (69150.1, -65.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(53550.1,-65.0,69150.1,-65.0) n=2 [(69150.1, -65.0), (53550.1, -65.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(41850.1,-65.0,53550.1,0.6) n=4 [(53550.1, -65.0), (41850.1, -64.4), (41850.1, 0.6), (53450.1, -0.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(53550.1,-0.0,70406.6,-0.0) n=2 [(53550.1, -0.0), (70406.6, -0.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(-300.2,5000.0,31285.1,5935.0) n=5 [(31285.1, 5935.0), (-300.2, 5935.0), (-300.2, 5000.0), (-235.2, 5000.0), (-235.2, 5935.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL1 bbox=(103765.2,-0.0,104600.3,65.0) n=4 [(103765.2, -0.0), (104600.3, -0.0), (104600.3, 65.0), (103765.2, 65.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL1 bbox=(103700.2,-0.0,103765.2,4200.0) n=4 [(103765.2, -0.0), (103700.2, -0.0), (103700.2, 4200.0), (103765.2, 4200.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL1 bbox=(101235.2,-0.0,101300.2,4200.0) n=4 [(101300.2, -0.0), (101235.2, -0.0), (101235.2, 4200.0), (101300.2, 4200.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL1 bbox=(100400.1,-0.0,101235.2,65.0) n=4 [(100400.1, -0.0), (101235.2, -0.0), (101235.2, 65.0), (100400.1, 65.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(53550.1,5935.0,105300.1,5935.0) n=2 [(105300.1, 5935.0), (53550.1, 5935.0)]` |
| 图形 | — | A-SITE | `建-平-看线 L (32850.1,4700.0)->(32850.1,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (35850.1,4700.0)->(35850.1,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (37350.1,4700.0)->(37350.1,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (38850.1,4700.0)->(38850.1,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (40350.1,4700.0)->(40350.1,6000.0)` |
| 图形 | — | A-WIND | `建-窗 L (103700.4,3350.5)->(103700.4,80.0)` |
| 图形 | — | A-DETL | `建-节点-3号笔 PL0 bbox=(31350.1,-0.0,41850.1,4700.0) n=4 [(31350.1, -0.0), (31350.1, 4700.0), (41850.1, 4700.0), (41850.1, -0.0)]` |
| 图形 | — | A-DETL | `建-节点-9号笔 PL0 bbox=(99700.5,5000.0,105300.1,5000.5) n=2 [(105300.1, 5000.0), (99700.5, 5000.5)]` |
| 图形 | — | A-DETL | `建-节点-9号笔 PL0 bbox=(105300.1,-0.0,105300.1,4350.5) n=2 [(105300.1, 4350.5), (105300.1, -0.0)]` |
| 图形 | — | A-DETL | `建-节点-9号笔 PL0 bbox=(99700.5,-0.0,99700.5,4350.0) n=2 [(99700.5, 4350.0), (99700.5, -0.0)]` |
| wipeout 1430²（窗遮罩） | — | A-WIND | `建-轴线 W {'boundary': [{'x': 94465.13633673557, 'y': 2464.999999999709}, {'x': 94465.13633673557, 'y': 1034.9999999997092}, {'x': 93035.13633673557, 'y'` |
| wipeout 1430²（窗遮罩） | — | A-WIND | `建-轴线 W {'boundary': [{'x': 64465.13633673557, 'y': 2464.999999999709}, {'x': 64465.13633673557, 'y': 1034.9999999997092}, {'x': 63035.13633673557, 'y'` |
| wipeout 1430²（窗遮罩） | — | A-WIND | `建-轴线 W {'boundary': [{'x': 57715.13633673557, 'y': 2464.999999999709}, {'x': 57715.13633673557, 'y': 1034.9999999997092}, {'x': 56285.13633673557, 'y'` |
| wipeout 1430²（窗遮罩） | — | A-WIND | `建-轴线 W {'boundary': [{'x': 50965.19550126721, 'y': 2464.999999999709}, {'x': 50965.19550126721, 'y': 1034.9999999997092}, {'x': 49535.19550126721, 'y'` |
| wipeout 1430²（窗遮罩） | — | A-WIND | `建-轴线 W {'boundary': [{'x': 79465.09673843393, 'y': 2464.999999999709}, {'x': 79465.09673843393, 'y': 1034.9999999997092}, {'x': 78035.09673843393, 'y'` |
| wipeout 1430²（窗遮罩） | — | A-WIND | `建-轴线 W {'boundary': [{'x': 71965.09673843393, 'y': 2464.999999999709}, {'x': 71965.09673843393, 'y': 1034.9999999997092}, {'x': 70535.09673843393, 'y'` |
| wipeout 1430²（窗遮罩） | — | A-WIND | `建-轴线 W {'boundary': [{'x': 88065.19550125772, 'y': 2464.999999999709}, {'x': 88065.19550125772, 'y': 1034.9999999997092}, {'x': 86635.19550125772, 'y'` |
| 图形 | — | A-DOOR | `建-门扇 PL1 bbox=(100534.1,2940.1,100733.6,3059.8) n=4 [(100733.6, 3059.8), (100534.1, 3059.8), (100534.1, 2940.1), (100733.6, 2940.1)]` |
| 图形 | — | A-DOOR | `建-门扇 PL1 bbox=(4265.1,2940.1,4464.6,3059.8) n=4 [(4265.1, 3059.8), (4464.6, 3059.8), (4464.6, 2940.1), (4265.1, 2940.1)]` |


### SUP-ELEV-FRONT 正立面图形（S2–S7；样条见 SUP-SPLINE）

| 图形 | 图案/参数 | 目标图层 | 源行 |
|---|---|---|---|
| 地坪线（宽 100 PL） | — | A-SITE | `0 PL0 bbox=(-6826.9,-150.0,112114.6,-150.0) n=2 [(112114.6, -150.0), (-6826.9, -150.0)]` |
| 图形 | — | A-CURT | `A-CURTWALL-竖挺 PL1 bbox=(-299.7,-65.0,51485.5,-0.0) n=4 [(-299.7, -65.0), (51268.8, -65.0), (51485.5, -0.0), (-299.7, -0.0)]` |
| 图形 | — | A-CURT | `A-CURTWALL-竖挺 PL1 bbox=(51550.3,0.0,63150.3,65.0) n=4 [(63150.3, 65.0), (51550.3, 65.0), (51550.3, 0.0), (63150.3, -0.0)]` |
| 图形 | — | A-CURT | `A-CURTWALL-竖挺 PL1 bbox=(73650.3,5935.0,82500.3,6000.0) n=4 [(73650.3, 5935.0), (82500.3, 5935.0), (82500.3, 6000.0), (73650.3, 6000.0)]` |
| 图形 | — | A-DETL | `A-LINE PL0 bbox=(65625.3,-0.0,73650.3,4700.0) n=3 [(73650.3, -0.0), (73106.0, 4033.3), (65625.3, 4700.0)]` |
| 图形 | — | A-SITE | `A134-地面 PL0 bbox=(50985.5,-150.0,74150.3,-0.0) n=4 [(50985.5, -150.0), (51485.5, -0.0), (73650.3, -0.0), (74150.3, -150.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW L (7135.1,3992.0)->(-234.9,3992.0)` |
| 图形 | — | A-WIND | `AA-WINDOW L (7135.1,4008.0)->(-234.9,4008.0)` |
| 图形 | — | A-WIND | `AA-WINDOW L (7135.1,4000.0)->(-234.9,4000.0)` |
| 图形 | — | A-WIND | `AA-WINDOW L (7135.1,1992.0)->(-234.9,1992.0)` |
| 图形 | — | A-WIND | `AA-WINDOW L (7135.1,2008.0)->(-234.9,2008.0)` |
| 图形 | — | A-WIND | `AA-WINDOW L (7135.1,2000.0)->(-234.9,2000.0)` |
| 图形 | — | A-WIND | `AA-WINDOW L (89935.3,4000.0)->(82565.3,4000.0)` |
| 图形 | — | A-WIND | `AA-WINDOW L (89935.3,4008.0)->(82565.3,4008.0)` |
| 图形 | — | A-WIND | `AA-WINDOW L (89935.3,3992.0)->(82565.3,3992.0)` |
| 图形 | — | A-WIND | `AA-WINDOW L (89935.3,2000.0)->(82565.3,2000.0)` |
| 图形 | — | A-WIND | `AA-WINDOW L (89935.3,2008.0)->(82565.3,2008.0)` |
| 图形 | — | A-WIND | `AA-WINDOW L (89935.3,1992.0)->(82565.3,1992.0)` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(1167.6,-0.0,1167.6,5935.0) n=2 [(1167.6, 5935.0), (1167.6, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(1232.6,-0.0,1232.6,5935.0) n=2 [(1232.6, 5935.0), (1232.6, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(1200.1,-0.0,1200.1,5935.0) n=2 [(1200.1, 5935.0), (1200.1, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(2667.6,-0.0,2667.6,5935.0) n=2 [(2667.6, 5935.0), (2667.6, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(2732.6,-0.0,2732.6,5935.0) n=2 [(2732.6, 5935.0), (2732.6, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(2700.1,-0.0,2700.1,5935.0) n=2 [(2700.1, 5935.0), (2700.1, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(4167.6,-0.0,4167.6,5935.0) n=2 [(4167.6, 5935.0), (4167.6, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(4232.6,-0.0,4232.6,5935.0) n=2 [(4232.6, 5935.0), (4232.6, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(4200.1,-0.0,4200.1,5935.0) n=2 [(4200.1, 5935.0), (4200.1, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(5667.6,-0.0,5667.6,5935.0) n=2 [(5667.6, 5935.0), (5667.6, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(5732.6,-0.0,5732.6,5935.0) n=2 [(5732.6, 5935.0), (5732.6, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(5700.1,-0.0,5700.1,5935.0) n=2 [(5700.1, 5935.0), (5700.1, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(88500.3,-0.0,88500.3,5935.0) n=2 [(88500.3, 5935.0), (88500.3, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(88532.8,-0.0,88532.8,5935.0) n=2 [(88532.8, 5935.0), (88532.8, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(88467.8,-0.0,88467.8,5935.0) n=2 [(88467.8, 5935.0), (88467.8, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(87000.3,-0.0,87000.3,5935.0) n=2 [(87000.3, 5935.0), (87000.3, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(87032.8,-0.0,87032.8,5935.0) n=2 [(87032.8, 5935.0), (87032.8, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(86967.8,-0.0,86967.8,5935.0) n=2 [(86967.8, 5935.0), (86967.8, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(85500.3,-0.0,85500.3,5935.0) n=2 [(85500.3, 5935.0), (85500.3, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(85532.8,-0.0,85532.8,5935.0) n=2 [(85532.8, 5935.0), (85532.8, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(85467.8,-0.0,85467.8,5935.0) n=2 [(85467.8, 5935.0), (85467.8, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(84000.3,-0.0,84000.3,5935.0) n=2 [(84000.3, 5935.0), (84000.3, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(84032.8,-0.0,84032.8,5935.0) n=2 [(84032.8, 5935.0), (84032.8, -0.0)]` |
| 图形 | — | A-WIND | `AA-WINDOW PL0 bbox=(83967.8,-0.0,83967.8,5935.0) n=2 [(83967.8, 5935.0), (83967.8, -0.0)]` |
| 图形 | — | 图层 | `图层 1 PL1 bbox=(60684.5,2086.8,60910.5,2207.0) n=4 [(60684.5, 2086.8), (60830.9, 2086.8), (60910.5, 2207.0), (60764.2, 2207.0)]` |
| 图形 | — | 图层 | `图层 1 PL1 bbox=(61284.3,2086.8,61510.3,2207.0) n=4 [(61510.3, 2086.8), (61363.9, 2086.8), (61284.3, 2207.0), (61430.6, 2207.0)]` |
| 图形 | — | 图层 | `图层 1 PL1 bbox=(59665.9,2779.1,59838.6,2886.1) n=4 [(59838.6, 2886.1), (59665.9, 2886.1), (59665.9, 2779.1), (59838.6, 2779.1)]` |
| 图形 | — | 图层 | `图层 1 PL1 bbox=(59944.9,2766.0,60451.1,2872.4) n=4 [(60451.1, 2872.4), (59944.9, 2872.4), (59944.9, 2766.0), (60451.1, 2766.0)]` |
| 图形 | — | 图层 | `图层 1 PL1 闭合 12 点：(55133.1,2086.6)→(55692.8,2086.6)→(55692.8,2246.4)→(55292.4,2246.4)→(55292.4,2406.6)→(55612.4,2406.6)→(55612.4,2567.1)→(55292.4,2567.1)→(55292.4,2726.8)→(55665.8,2726.8)→(55665.8,2886.6)→(55133.1,2886.6)` |
| 图形 | — | 图层 | `图层 1 PL1 bbox=(57065.6,2086.5,57225.5,2673.5) n=4 [(57065.6, 2086.5), (57065.6, 2673.5), (57225.5, 2673.5), (57225.5, 2086.5)]` |
| 图形 | — | 图层 | `图层 1 PL1 bbox=(57065.6,2726.8,57225.5,2886.6) n=4 [(57065.6, 2726.8), (57065.6, 2886.6), (57225.5, 2886.6), (57225.5, 2726.8)]` |
| 图形 | — | 图层 | `图层 1 PL1 bbox=(57865.5,2086.5,58025.4,2673.5) n=4 [(57865.5, 2086.5), (57865.5, 2673.5), (58025.4, 2673.5), (58025.4, 2086.5)]` |
| 图形 | — | 图层 | `图层 1 PL1 bbox=(57865.5,2726.8,58025.4,2886.6) n=4 [(57865.5, 2726.8), (57865.5, 2886.6), (58025.4, 2886.6), (58025.4, 2726.8)]` |
| 图形 | — | 图层 | `图层 1 PL0 开放 8 点：(56786.0,2086.6)→(56998.7,2673.5)→(56838.9,2673.5)→(56707.1,2308.2)→(56573.8,2673.5)→(56386.5,2673.5)→(56600.6,2086.6)→(56787.9,2086.6)` |
| `-299.8,-0.0,-226.6,5935.0` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `7265.1,-0.0,51485.5,5935.0` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `99333.8,-65.0,105300.0,-0.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `90000.3,-0.0,99333.8,-0.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `90000.3,-65.0,99333.5,0.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `7200.1,-65.0,23138.1,-0.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `23138.4,-65.0,51450.3,-0.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `13384.4,-0.0,23138.4,-0.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `7200.1,-65.0,7200.1,-0.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `51550.4,65.0,63085.3,4700.0` | ANSI33 s120.0 | A-HATCH | REAL | `建-填充`
| `-299.8,5935.0,7265.1,6000.0` | LINE s20.0 | A-HATCH | REAL | `建-填充`
| `-299.8,-65.0,7200.1,-0.0` | LINE s20.0 | A-HATCH | REAL | `建-填充`
| `7200.1,5935.0,23138.1,6000.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `13384.4,6000.0,23138.4,6000.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `7200.1,5935.0,7200.1,6000.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `23138.4,5935.0,51485.5,6000.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `51550.5,4700.0,73650.3,6000.0` | 能通行的沼泽地 s97.5 | A-HATCH | BOUNDARY（只画闭合环，不套图案） | `建-填充`
| `51485.5,-0.0,51550.5,6000.0` | 碎沙 s20.0 | A-HATCH | BOUNDARY（只画闭合环，不套图案） | `建-填充`
| `63085.3,65.0,63150.3,4699.6` | 碎沙 s20.0 | A-HATCH | BOUNDARY（只画闭合环，不套图案） | `建-填充`
| `51550.3,0.0,63150.3,65.0` | 碎沙 s20.0 | A-HATCH | BOUNDARY（只画闭合环，不套图案） | `建-填充`
| `99333.8,5935.0,105300.5,6000.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `90000.3,6000.0,99333.8,6000.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `90000.3,5935.0,99333.5,6000.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `105235.4,-0.0,105300.5,5935.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `82500.1,5935.0,82500.4,6000.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `74153.2,6000.0,82500.3,6000.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `73715.0,5935.0,82500.3,6000.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `82500.1,-65.0,82500.4,-0.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `74153.2,-0.0,82500.3,-0.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `73650.3,-65.0,82500.3,-0.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `90000.3,-0.0,105235.5,5935.0` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `73650.1,-0.0,73715.3,6000.0` | 碎沙 s20.0 | A-HATCH | BOUNDARY（只画闭合环，不套图案） | `建-填充`
| `82500.3,5935.0,90000.1,6000.0` | LINE s20.0 | A-HATCH | REAL | `建-填充`
| `82500.3,-65.0,90000.1,-0.0` | LINE s20.0 | A-HATCH | REAL | `建-填充`
| `73715.0,-0.0,82435.3,5935.0` | ANSI33 s200.0 | A-HATCH | REAL | `建-填充`
| `90000.1,-0.0,105300.3,5935.0` 三角环（非矩形！顶点 `(90000.1,5935.0)→(90000.1,-0.0)→(105300.3,-0.0)`，同 A-WALL 三角边） | ANSI37 s25.0 nominal（引擎有效值见 SUP-HATCH-FIX） | A-HATCH | REAL | `建-填充`
| `82435.3,-0.0,82435.3,5935.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| `7265.1,-0.0,7265.1,5935.0` | ANSI37 s25.0 | A-HATCH | REAL | `建-填充`
| 图形 | — | A-WALL | `建-墙 L (63085.3,-0.0)->(51550.5,-0.0)` |
| 图形 | — | A-WALL | `建-墙 L (63085.3,4700.0)->(63085.3,65.0)` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(90000.3,-0.0,90000.3,6000.0) n=2 [(90000.3, -0.0), (90000.3, 6000.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(73650.3,5935.0,105300.3,5935.0) n=2 [(105300.3, 5935.0), (73650.3, 5935.0)]` |
| 图形 | — | A-WALL | `建-墙 PL1 bbox=(-249.5,0.0,51485.5,5935.0) n=4 [(-249.5, 5935.0), (51485.5, 5935.0), (51485.5, 0.0), (-249.5, -0.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(51485.5,-0.0,73650.3,-0.0) n=2 [(51485.5, -0.0), (73650.3, -0.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(-299.8,-0.0,7200.1,6000.0) n=5 [(7200.1, 5935.0), (-299.8, 5935.0), (-299.8, -0.0), (7200.1, -0.0), (7200.1, 6000.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(-299.8,6000.0,7200.1,6000.0) n=2 [(7200.1, 6000.0), (-299.8, 6000.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(73650.3,6000.0,90000.3,6000.0) n=2 [(90000.3, 6000.0), (73650.3, 6000.0)]` |
| 图形 | — | A-WALL | `建-墙 PL1 bbox=(73650.3,-65.0,82500.3,-0.0) n=4 [(73866.9, -65.0), (82500.3, -65.0), (82500.3, -0.0), (73650.3, -0.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(90000.1,-0.0,105300.3,5935.0) n=3 [(90000.1, 5935.0), (90000.1, -0.0), (105300.3, -0.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(82435.3,-0.0,82435.3,5935.0) n=2 [(82435.3, 5935.0), (82435.3, -0.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(51485.5,-0.0,63150.3,4700.0) n=4 [(51550.3, 4700.0), (63150.3, 4700.0), (63150.3, -0.0), (51485.5, 0.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(89935.3,-0.0,89935.3,5935.0) n=2 [(89935.3, 5935.0), (89935.3, -0.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(82565.3,-0.0,82565.3,5935.0) n=2 [(82565.3, 5935.0), (82565.3, -0.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(82500.3,-0.0,82500.3,5935.0) n=2 [(82500.3, 5935.0), (82500.3, -0.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(82500.3,5935.0,82500.3,6000.0) n=2 [(82500.3, 6000.0), (82500.3, 5935.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(90065.1,-0.0,90065.1,5935.0) n=2 [(90065.1, -0.0), (90065.1, 5935.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(73650.3,-0.0,73650.3,6000.0) n=2 [(73650.3, 6000.0), (73650.3, -0.0)]` |
| 图形 | — | A-WALL | `建-墙 PL0 bbox=(105300.3,-0.0,105300.3,5935.0) n=2 [(105300.3, 5935.0), (105300.3, -0.0)]` |
| 图形 | — | A-CURT | `建-幕墙 L (51550.5,-0.0)->(51550.5,5935.0)` |
| 图形 | — | A-CURT | `建-幕墙 L (51550.5,4700.0)->(51550.3,65.0)` |
| 图形 | — | A-CURT | `建-幕墙 PL1 bbox=(90000.3,-65.0,105300.0,-0.0) n=4 [(105300.0, -0.0), (90000.3, -0.0), (90000.3, -65.0), (105300.0, -65.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(7200.1,-65.0,51485.5,-0.0) n=4 [(7200.1, -65.0), (51268.8, -65.0), (51485.5, -0.0), (7200.1, -0.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL1 bbox=(105235.5,-0.0,105300.3,5935.0) n=4 [(105235.5, 5935.0), (105300.3, 5935.0), (105300.3, -0.0), (105235.5, -0.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(-299.8,-65.0,7265.1,6000.0) n=5 [(7265.1, -0.0), (-299.8, -0.0), (-299.8, -65.0), (7200.1, -65.0), (7200.1, 6000.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(-299.8,5935.0,7265.1,6000.0) n=4 [(7200.1, 6000.0), (-299.8, 6000.0), (-299.8, 5935.0), (7265.1, 5935.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL1 bbox=(73650.3,-0.0,73715.0,6000.0) n=4 [(73650.3, 6000.0), (73715.0, 6000.0), (73715.0, -0.0), (73650.3, -0.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(51485.5,-0.0,51485.5,5935.0) n=2 [(51485.5, 5935.0), (51485.5, -0.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(82500.3,-65.0,90000.1,6000.0) n=4 [(82500.3, -0.0), (82500.3, -65.0), (90000.1, -65.0), (90000.1, 6000.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(82500.3,5935.0,90000.1,6000.0) n=3 [(90000.1, 6000.0), (82500.3, 6000.0), (82500.3, 5935.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(7200.1,5935.0,51485.5,6000.0) n=4 [(7200.1, 6000.0), (51485.5, 6000.0), (51485.5, 5935.0), (7200.1, 5935.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(82500.3,-0.0,90000.1,5935.0) n=4 [(90000.1, 5935.0), (82500.3, 5935.0), (82500.3, -0.0), (90000.1, -0.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(7135.1,-0.0,7135.1,5935.0) n=2 [(7135.1, 5935.0), (7135.1, -0.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(89935.3,-0.0,89935.3,5935.0) n=2 [(89935.3, 5935.0), (89935.3, -0.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(7265.1,-0.0,7265.1,5935.0) n=2 [(7265.1, -0.0), (7265.1, 5935.0)]` |
| 图形 | — | A-CURT | `建-幕墙 PL0 bbox=(82565.3,-0.0,82565.3,5935.0) n=2 [(82565.3, -0.0), (82565.3, 5935.0)]` |
| 图形 | — | A-SITE | `建-平-看线 L (64650.3,4700.0)->(64650.3,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (66150.3,4700.0)->(66150.3,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (67650.3,4700.0)->(67650.3,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (69150.3,4700.0)->(69150.3,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (70650.3,4700.0)->(70650.3,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (72150.3,4700.0)->(72150.3,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (63150.3,4700.0)->(63150.3,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (73650.3,5935.0)->(51550.5,5935.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (61700.3,4700.0)->(61700.3,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (60250.3,4700.0)->(60250.3,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (58800.3,4700.0)->(58800.3,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (57350.3,4700.0)->(57350.3,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (55900.3,4700.0)->(55900.3,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (54450.3,4700.0)->(54450.3,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (53000.3,4700.0)->(53000.3,6000.0)` |
| 图形 | — | A-SITE | `建-平-看线 L (51550.5,4700.0)->(51550.5,6000.0)` |
| 图形 | — | A-WIND | `建-窗 PL0 bbox=(-299.8,-0.0,-299.8,5935.0) n=2 [(-299.8, 5935.0), (-299.8, -0.0)]` |
| 图形 | — | A-WIND | `建-窗 PL0 bbox=(-234.9,-0.0,-234.9,5935.0) n=2 [(-234.9, 5935.0), (-234.9, -0.0)]` |
| 图形 | — | A-WIND | `建-窗 PL0 bbox=(7135.1,65.0,7135.1,5935.0) n=2 [(7135.1, 5935.0), (7135.1, 65.0)]` |
| 图形 | — | A-WIND | `建-窗 PL0 bbox=(7200.1,-0.0,7200.1,5935.0) n=2 [(7200.1, 5935.0), (7200.1, -0.0)]` |
| 图形 | — | A-DETL | `建-节点-3号笔 PL0 bbox=(51485.5,-150.0,105300.5,6000.0) n=3 [(105300.0, -150.0), (105300.5, 6000.0), (51485.5, 6000.0)]` |
| 图形 | — | A-DETL | `建-节点-3号笔 PL0 bbox=(51550.3,-0.0,73650.3,4700.0) n=3 [(73650.3, -0.0), (73650.3, 4700.0), (51550.3, 4700.0)]` |
| 图形 | — | A-DETL | `建-节点-3号笔 PL0 bbox=(-299.8,-150.0,51400.5,6000.0) n=3 [(51400.5, 6000.0), (-299.8, 6000.0), (-299.8, -150.0)]` |
| 图形 | — | A-WIND | `建-轴线 L (104766.9,-0.0)->(-2575.0,-0.0)` |


### SUP-SPLINE 正立面门廊样条 15 条（S2，`spline.cv {control, degree:3, closed:true}`，A-CURT）

SP1（13 点）：`[(61363.5, 2326.8), (61363.5, 2326.8), (60830.7, 2326.8), (60830.7, 2326.8), (60830.7, 2326.8), (60830.8, 2366.7), (60830.8, 2366.7), (60830.8, 2366.7), (61363.7, 2366.7), (61363.7, 2366.7), (61363.7, 2366.7), (61363.5, 2326.8), (61363.5, 2326.8)]`
SP2（40 点）：`[(61483.2, 2300.8), (61483.2, 2300.8), (61483.2, 2446.4), (61483.2, 2446.4), (61483.2, 2446.4), (60710.7, 2446.4), (60710.7, 2446.4), (60710.7, 2446.4), (60710.7, 2300.9), (60710.7, 2300.9), (60710.7, 2271.1), (60735.3, 2246.9), (60765.6, 2246.9), (60765.6, 2246.9), (61030.5, 2246.9), (61030.5, 2246.9), (61030.5, 2246.9), (61030.5, 2167.7), (61030.5, 2167.7), (61030.5, 2167.7), (60963.9, 2167.7), (60963.9, 2167.7), (60963.9, 2167.7), (60963.8, 2086.8), (60963.8, 2086.8), (60963.8, 2086.8), (61087.8, 2086.8), (61087.8, 2086.8), (61129.7, 2086.8), (61163.7, 2120.3), (61163.7, 2161.5), (61163.7, 2161.5), (61163.7, 2246.9), (61163.7, 2246.9), (61163.7, 2246.9), (61428.5, 2246.9), (61428.5, 2246.9), (61458.7, 2246.9), (61483.2, 2271.1), (61483.2, 2300.8)]`
SP3（13 点）：`[(60831.0, 2673.2), (60831.0, 2673.2), (60831.0, 2712.9), (60831.0, 2712.9), (60831.0, 2712.9), (61363.2, 2712.9), (61363.2, 2712.9), (61363.2, 2712.9), (61363.2, 2673.2), (61363.2, 2673.2), (61363.2, 2673.2), (60831.0, 2673.2), (60831.0, 2673.2)]`
SP4（13 点）：`[(60831.0, 2819.4), (60831.0, 2819.4), (61363.2, 2819.4), (61363.2, 2819.4), (61363.2, 2819.4), (61363.2, 2779.8), (61363.2, 2779.8), (61363.2, 2779.8), (60831.0, 2779.8), (60831.0, 2779.8), (60831.0, 2779.8), (60831.0, 2819.4), (60831.0, 2819.4)]`
SP5（43 点）：`[(61163.7, 2606.4), (61163.7, 2606.4), (61428.2, 2606.4), (61428.2, 2606.4), (61458.5, 2606.4), (61483.0, 2630.6), (61483.0, 2660.4), (61483.0, 2660.4), (61483.0, 2886.1), (61483.0, 2886.1), (61483.0, 2886.1), (60710.8, 2886.1), (60710.8, 2886.1), (60710.8, 2886.1), (60710.8, 2660.4), (60710.8, 2660.4), (60710.8, 2630.6), (60735.3, 2606.4), (60765.5, 2606.4), (60765.5, 2606.4), (61030.5, 2606.4), (61030.5, 2606.4), (61030.5, 2606.4), (61030.5, 2567.3), (61030.5, 2567.3), (61030.5, 2567.3), (60684.5, 2567.3), (60684.5, 2567.3), (60684.5, 2567.3), (60684.5, 2486.4), (60684.5, 2486.4), (60684.5, 2486.4), (61510.2, 2486.4), (61510.2, 2486.4), (61510.2, 2486.4), (61510.2, 2567.3), (61510.2, 2567.3), (61510.2, 2567.3), (61163.7, 2567.3), (61163.7, 2567.3), (61163.7, 2567.3), (61163.7, 2606.4), (61163.7, 2606.4)]`
SP6（46 点）：`[(59918.4, 2552.9), (59918.4, 2552.9), (60025.0, 2552.5), (60025.0, 2552.5), (60024.4, 2458.6), (59976.8, 2387.1), (59891.7, 2326.7), (59891.7, 2326.7), (59972.4, 2247.2), (59972.4, 2247.2), (60077.7, 2313.0), (60143.8, 2420.4), (60144.8, 2553.3), (60144.8, 2553.3), (60251.3, 2552.9), (60251.3, 2552.9), (60251.3, 2552.9), (60251.3, 2321.6), (60251.3, 2321.6), (60251.3, 2280.4), (60284.8, 2246.9), (60326.0, 2246.9), (60326.0, 2246.9), (60478.0, 2246.9), (60478.0, 2246.9), (60478.0, 2246.9), (60478.0, 2353.4), (60478.0, 2353.4), (60478.0, 2353.4), (60371.0, 2353.4), (60371.0, 2353.4), (60371.0, 2353.4), (60371.0, 2552.9), (60371.0, 2552.9), (60371.0, 2552.9), (60478.0, 2552.9), (60478.0, 2552.9), (60478.0, 2552.9), (60478.0, 2659.7), (60478.0, 2659.7), (60478.0, 2659.7), (59918.4, 2659.7), (59918.4, 2659.7), (59918.4, 2659.7), (59918.4, 2552.9), (59918.4, 2552.9)]`
SP7（49 点）：`[(59979.3, 2192.9), (59896.0, 2192.9), (59838.9, 2270.3), (59838.9, 2347.9), (59838.9, 2347.9), (59838.9, 2659.7), (59838.9, 2659.7), (59838.9, 2659.7), (59771.9, 2659.7), (59771.9, 2659.7), (59771.9, 2659.7), (59771.9, 2659.7), (59771.9, 2659.7), (59771.9, 2659.7), (59652.2, 2659.7), (59652.2, 2659.7), (59652.2, 2659.7), (59652.2, 2553.2), (59652.2, 2553.2), (59652.2, 2553.2), (59718.3, 2553.2), (59718.3, 2553.2), (59718.3, 2553.2), (59718.3, 2318.3), (59718.3, 2318.3), (59718.3, 2298.6), (59720.7, 2279.5), (59725.4, 2261.3), (59695.3, 2219.0), (59652.2, 2206.4), (59652.2, 2206.4), (59652.2, 2206.4), (59652.2, 2086.8), (59652.2, 2086.8), (59718.5, 2104.6), (59762.4, 2146.8), (59777.7, 2163.5), (59820.0, 2116.4), (59881.4, 2086.8), (59949.8, 2086.8), (59949.8, 2086.8), (60478.0, 2086.8), (60478.0, 2086.8), (60478.0, 2086.8), (60478.0, 2192.9), (60478.0, 2192.9), (60478.0, 2192.9), (59979.3, 2192.9), (59979.3, 2192.9)]`
SP8（31 点）：`[(54789.0, 2278.5), (54787.7, 2278.5), (54785.9, 2277.7), (54784.2, 2275.8), (54627.3, 2107.1), (54267.1, 2164.4), (53993.8, 2240.2), (53833.9, 2284.5), (53822.2, 2209.4), (53859.5, 2131.7), (53894.7, 2058.0), (54021.5, 1930.4), (54250.0, 1911.4), (54390.5, 1899.7), (54522.4, 1942.2), (54600.2, 1997.0), (54607.4, 2002.0), (54603.0, 2010.2), (54595.3, 2006.3), (54433.8, 1925.9), (54142.7, 1957.8), (54078.0, 2066.3), (54069.4, 2080.7), (54075.5, 2090.2), (54119.6, 2080.4), (54440.2, 2008.9), (54671.3, 2084.5), (54790.2, 2273.9), (54791.9, 2276.7), (54790.9, 2278.5), (54789.0, 2278.5)]`
SP9（31 点）：`[(53562.2, 2697.0), (53719.0, 2865.7), (54079.2, 2808.4), (54352.6, 2732.6), (54512.4, 2688.3), (54524.0, 2763.4), (54486.8, 2841.2), (54451.6, 2914.8), (54324.8, 3042.4), (54096.4, 3061.4), (54080.5, 3062.7), (54064.8, 3063.3), (54049.2, 3063.3), (53927.2, 3063.3), (53817.3, 3024.4), (53748.2, 2975.9), (53741.1, 2970.8), (53745.6, 2962.7), (53753.1, 2966.4), (53914.7, 3046.9), (54203.6, 3015.1), (54268.3, 2906.6), (54277.0, 2892.1), (54270.8, 2882.6), (54226.7, 2892.4), (53906.2, 2963.9), (53675.0, 2888.2), (53556.1, 2698.9), (53553.2, 2694.2), (53557.9, 2692.4), (53562.2, 2697.0)]`
SP10（40 点）：`[(54173.2, 3126.4), (54173.2, 3126.4), (54173.2, 3126.4), (54173.2, 3126.4), (54162.5, 3126.4), (54162.1, 3115.7), (54173.2, 3114.3), (54439.4, 3081.2), (54647.3, 2852.8), (54647.3, 2659.2), (54647.3, 2605.9), (54610.9, 2560.0), (54548.0, 2560.0), (54375.1, 2560.0), (54111.7, 2674.2), (53852.8, 2674.2), (53641.0, 2674.2), (53533.1, 2581.6), (53533.1, 2456.4), (53533.1, 2116.7), (53829.3, 1846.4), (54173.2, 1846.4), (54183.5, 1846.4), (54183.2, 1857.4), (54173.2, 1858.6), (53908.5, 1888.8), (53699.0, 2120.0), (53699.0, 2313.6), (53699.0, 2366.9), (53735.4, 2412.8), (53798.3, 2412.8), (53967.0, 2412.8), (54233.3, 2298.7), (54493.6, 2298.7), (54705.3, 2298.7), (54813.1, 2391.3), (54813.1, 2516.4), (54813.1, 2856.2), (54517.1, 3126.4), (54173.2, 3126.4)]`
SP11（52 点）：`[(56314.7, 2606.6), (56302.1, 2628.4), (56286.1, 2642.8), (56262.6, 2655.5), (56235.1, 2670.4), (56208.1, 2673.4), (56170.4, 2673.4), (56060.4, 2673.4), (55975.9, 2593.6), (55945.9, 2571.6), (55945.9, 2571.6), (55945.9, 2672.9), (55945.9, 2672.9), (55945.9, 2672.9), (55786.1, 2672.9), (55786.1, 2672.9), (55786.1, 2672.9), (55786.1, 2086.6), (55786.1, 2086.6), (55786.1, 2086.6), (55945.9, 2086.6), (55945.9, 2086.6), (55945.9, 2086.6), (55945.9, 2398.6), (55945.9, 2398.6), (55945.9, 2429.7), (55970.2, 2456.2), (55979.1, 2465.6), (56018.7, 2507.7), (56053.5, 2523.9), (56089.4, 2523.9), (56113.0, 2523.9), (56129.9, 2520.5), (56149.4, 2501.7), (56165.7, 2486.1), (56185.6, 2464.0), (56185.6, 2414.1), (56185.6, 2414.1), (56185.6, 2086.6), (56185.6, 2086.6), (56185.6, 2086.6), (56345.7, 2086.6), (56345.7, 2086.6), (56345.7, 2086.6), (56345.7, 2459.5), (56345.7, 2459.5), (56345.7, 2484.0), (56343.7, 2509.1), (56339.6, 2535.0), (56335.5, 2560.9), (56327.2, 2584.8), (56314.7, 2606.6)]`
SP12（52 点）：`[(59301.1, 2606.6), (59288.5, 2628.4), (59272.5, 2642.8), (59249.0, 2655.5), (59221.5, 2670.4), (59194.6, 2673.4), (59156.8, 2673.4), (59046.9, 2673.4), (58962.3, 2593.6), (58932.4, 2571.6), (58932.4, 2571.6), (58932.4, 2672.9), (58932.4, 2672.9), (58932.4, 2672.9), (58772.6, 2672.9), (58772.6, 2672.9), (58772.6, 2672.9), (58772.6, 2086.6), (58772.6, 2086.6), (58772.6, 2086.6), (58932.4, 2086.6), (58932.4, 2086.6), (58932.4, 2086.6), (58932.4, 2398.6), (58932.4, 2398.6), (58932.4, 2429.7), (58956.7, 2456.2), (58965.5, 2465.6), (59005.1, 2507.7), (59039.9, 2523.9), (59075.8, 2523.9), (59099.5, 2523.9), (59116.3, 2520.5), (59135.9, 2501.7), (59152.2, 2486.1), (59172.1, 2464.0), (59172.1, 2414.1), (59172.1, 2414.1), (59172.1, 2086.6), (59172.1, 2086.6), (59172.1, 2086.6), (59332.2, 2086.6), (59332.2, 2086.6), (59332.2, 2086.6), (59332.2, 2459.5), (59332.2, 2459.5), (59332.2, 2484.0), (59330.1, 2509.1), (59326.1, 2535.0), (59322.0, 2560.9), (59313.7, 2584.8), (59301.1, 2606.6)]`
SP13（97 点）：`[(57747.6, 2376.8), (57729.9, 2390.1), (57706.8, 2402.2), (57678.4, 2412.9), (57650.0, 2423.7), (57615.0, 2434.5), (57573.7, 2445.2), (57534.5, 2454.6), (57507.7, 2463.2), (57493.4, 2471.1), (57478.9, 2479.0), (57471.7, 2490.8), (57471.7, 2506.6), (57471.7, 2523.1), (57478.4, 2535.1), (57491.7, 2542.7), (57505.0, 2550.2), (57521.2, 2554.0), (57540.5, 2554.0), (57564.8, 2554.0), (57589.9, 2549.0), (57615.8, 2538.9), (57641.6, 2528.9), (57671.2, 2512.7), (57704.4, 2490.5), (57704.4, 2490.5), (57773.1, 2593.8), (57773.1, 2593.8), (57737.7, 2624.0), (57700.9, 2644.8), (57662.9, 2656.3), (57624.8, 2667.8), (57584.0, 2673.5), (57540.5, 2673.5), (57507.2, 2673.5), (57476.3, 2668.9), (57447.9, 2659.5), (57419.5, 2650.2), (57394.9, 2637.3), (57374.2, 2620.8), (57353.5, 2604.2), (57337.3, 2584.2), (57325.5, 2560.4), (57313.7, 2536.8), (57307.7, 2510.6), (57307.7, 2481.8), (57307.7, 2460.3), (57311.4, 2441.6), (57318.8, 2425.8), (57326.2, 2410.0), (57338.4, 2396.1), (57355.4, 2383.8), (57372.4, 2371.6), (57394.4, 2360.5), (57421.3, 2350.4), (57448.3, 2340.4), (57481.3, 2330.0), (57520.5, 2319.2), (57560.4, 2309.1), (57588.3, 2299.7), (57604.1, 2290.7), (57620.0, 2281.7), (57628.0, 2269.7), (57628.0, 2254.6), (57628.0, 2239.5), (57621.7, 2228.0), (57609.2, 2220.1), (57596.6, 2212.2), (57578.9, 2208.3), (57555.9, 2208.3), (57524.9, 2208.3), (57492.6, 2214.8), (57459.0, 2227.7), (57425.4, 2240.6), (57390.8, 2258.9), (57355.4, 2282.6), (57355.4, 2282.6), (57292.2, 2177.1), (57292.2, 2177.1), (57325.5, 2147.6), (57366.1, 2125.2), (57414.1, 2109.8), (57462.1, 2094.3), (57510.9, 2086.6), (57560.4, 2086.6), (57633.5, 2086.6), (57691.5, 2103.1), (57734.3, 2136.2), (57777.2, 2169.2), (57798.6, 2213.7), (57798.6, 2269.7), (57798.6, 2293.4), (57794.5, 2313.8), (57786.4, 2331.1), (57778.3, 2348.3), (57765.4, 2363.5), (57747.6, 2376.8)]`
SP14（37 点）：`[(58515.3, 2319.8), (58508.7, 2301.5), (58499.8, 2285.8), (58488.5, 2272.9), (58477.2, 2260.0), (58463.9, 2249.9), (58448.6, 2242.8), (58433.3, 2235.6), (58416.6, 2232.0), (58398.4, 2232.0), (58361.3, 2232.0), (58330.7, 2245.4), (58306.7, 2272.4), (58282.7, 2299.3), (58270.7, 2335.0), (58270.7, 2379.6), (58270.7, 2401.1), (58273.9, 2421.0), (58280.5, 2439.3), (58287.0, 2457.6), (58295.9, 2473.2), (58307.3, 2486.1), (58318.5, 2499.0), (58332.0, 2509.1), (58347.6, 2516.3), (58363.3, 2523.5), (58380.2, 2527.0), (58398.4, 2527.0), (58434.8, 2527.0), (58465.1, 2513.6), (58489.1, 2486.7), (58513.1, 2459.8), (58525.1, 2424.0), (58525.1, 2379.6), (58525.1, 2358.0), (58521.8, 2338.1), (58515.3, 2319.8)]`
SP15（49 点）：`[(58624.5, 2584.7), (58598.3, 2611.6), (58566.2, 2633.2), (58528.4, 2649.3), (58490.5, 2665.5), (58447.2, 2673.5), (58398.4, 2673.5), (58349.6, 2673.5), (58306.2, 2665.5), (58267.9, 2649.3), (58229.7, 2633.2), (58197.5, 2611.6), (58171.3, 2584.7), (58145.1, 2557.8), (58125.2, 2526.5), (58111.8, 2491.0), (58098.3, 2455.5), (58091.6, 2418.3), (58091.6, 2379.6), (58091.6, 2340.8), (58098.3, 2303.6), (58111.8, 2268.1), (58125.2, 2232.5), (58145.1, 2201.3), (58171.3, 2174.4), (58197.5, 2147.5), (58229.7, 2126.1), (58267.9, 2110.3), (58306.2, 2094.5), (58349.6, 2086.6), (58398.4, 2086.6), (58447.2, 2086.6), (58490.7, 2094.5), (58528.9, 2110.3), (58567.1, 2126.1), (58599.4, 2147.5), (58625.6, 2174.4), (58651.8, 2201.3), (58671.6, 2232.5), (58685.1, 2268.1), (58698.5, 2303.6), (58705.3, 2340.8), (58705.3, 2379.6), (58705.3, 2418.3), (58698.3, 2455.5), (58684.5, 2491.0), (58670.7, 2526.5), (58650.7, 2557.8), (58624.5, 2584.7)]`



### SUP-RAIN-G 地面雨水圈/管（S5，A-ROOF-DRAIN）

| # | 图元 |
|---|---|
| C1–9 | r112.5 整圆 @ (6750,8850)、(7150,8850)、(37200,8850)、(45300,8850)、(52100,8850)、(74375,8850)、(82800,8850)、(97850,8850)、(98250,8850) |
| C10–11 | r112.5 整圆 @ (99900,9900)、(105100,9900) |
| P1–3 | TG_Y 线型覆盖短线（x6750/45300/98250，y8850–9598，逐条：(6750,8847.1)→(6750,9595.8)、(45300,8850.0)→(45300,9598.8)、(98250,8850.0)→(98250,9598.8)） |


### SUP-SITE-G 地面散水/看线（S7，A-SITE）

| # | 线 |
|---|---|
| 1 | `AA-散水                        L (73650.0,9300.0)->(63150.0,9300.0)` |
| 2 | `AA-散水                        PL0 bbox=(-1100.0,-1100.0,-300.0,-300.0) n=2 [(-300.0, -300.0), (-1100.0, -1100.0)]` |
| 3 | `AA-散水                        PL0 bbox=(51050.0,-300.0,74150.0,-300.0) n=2 [(74150.0, -300.0), (51050.0, -300.0)]` |
| 4 | `AA-散水                        PL0 bbox=(74150.0,-3300.0,74150.0,-300.0) n=2 [(74150.0, -300.0), (74150.0, -3300.0)]` |
| 5 | `AA-散水                        PL0 bbox=(51050.0,-3300.0,51550.0,-300.0) n=2 [(51050.0, -3300.0), (51550.0, -300.0)]` |
| 6 | `AA-散水                        PL0 bbox=(73650.0,-3300.0,74150.0,-300.0) n=2 [(74150.0, -3300.0), (73650.0, -300.0)]` |
| 7 | `AA-散水                        PL0 bbox=(105300.0,-1100.0,106100.0,-300.0) n=2 [(105300.0, -300.0), (106100.0, -1100.0)]` |
| 8 | `AA-散水                        PL0 bbox=(98900.0,9300.0,99700.0,10100.0) n=2 [(98900.0, 10100.0), (99700.0, 9300.0)]` |
| 9 | `AA-散水                        PL0 bbox=(74150.0,-1100.0,106100.0,10100.0) n=4 [(74150.0, -1100.0), (106100.0, -1100.0), (106100.0, 10100.0), (103700.0, 10100.0)]` |
| 10 | `AA-散水                        PL0 bbox=(3700.0,10100.0,101300.0,10100.0) n=2 [(101300.0, 10100.0), (3700.0, 10100.0)]` |
| 11 | `AA-散水                        PL0 bbox=(-1100.0,-1100.0,51050.0,10100.0) n=4 [(1300.0, 10100.0), (-1100.0, 10100.0), (-1100.0, -1100.0), (51050.0, -1100.0)]` |
| 12 | `AA-散水                        PL0 bbox=(51050.0,-3300.0,51050.0,-300.0) n=2 [(51050.0, -3300.0), (51050.0, -300.0)]` |
| 13 | `建-平-看线                       L (5300.0,9400.0)->(5300.0,9300.0)` |

注：散水宽 800（spec）；门廊坡道 notch（51050–74150，深至-3300）含在上表逐线内；台阶地面无表达。


### SUP-SITE-ELEV 立面地坪/台阶/门廊地坪（S7，A-SITE）

| # | 内容 |
|---|---|
| G2-地坪 | 宽 100 PL：(-7707.1,-25960.4)→(16345.9,-25960.4)（山墙2） |
| G1-地坪 | 宽 100 PL：(-8741.8,0)→(15311.2,0)（山墙1） |
| R-地坪 | 宽 100 三段：(5300.1,-149.5)→(99700.5,-149.5)、(-6826.8,-150)→(-300.7,-150)、(105299.4,-150)→(112442.2,-150)（后立面） |
| F-地坪 | 宽 100 PL：(112114.6,-150)→(-6826.9,-150)（正立面） |
| R-台阶 | STAIR 线：(100100.4,0)→(104900.5,0)（后立面；spec steps 语义，图形按此） |
| F-门廊坪 | A134 折线：(50985.5,-150)→(51485.5,0)→(73650.3,0)→(74150.3,-150)（正立面） |


### SUP-G-MISC 地面零散图形 6 项

| # | 内容 | 目标图层 |
|---|---|---|
| Y1 | 东北设备围框外框闭合：(99700,9600)→(100400,9600)→(100400,10100)→(99700,10100) | A-CURT（源建-幕墙层） |
| Y2 | 东北设备围框内框闭合：(99720,9620)→(100380,9620)→(100380,10080)→(99720,10080) | A-CURT |
| Y3 | 东北设备围框外框闭合：(105300,9600)→(104600,9600)→(104600,10100)→(105300,10100) | A-CURT |
| Y4 | 东北设备围框内框闭合：(105280,9620)→(104620,9620)→(104620,10080)→(105280,10080) | A-CURT |
| Y5 | 西南角 tick：(-300,-254)→(-300,-300) | A-CURT（源 JC 幕墙层） |
| Y6 | VRF 区短线：(82800.4,9510.5)→(83620.4,9510.5) | A-FRAM（源 CDCC 层） |

### SUP-HATCH-FIX 填充引擎补偿修正（S4/S5；save 后定位→hatchedit→复验→重渲染，见 B.2 顺序）

> 背景：源 HATCH 头字段（图案/比例/角度）见各 SUP 表 nominal 值；引擎内置图案基线单位与源嵌入定义差 12.7 倍（ANSI 系）/7.6 倍（LINE），且初版 SUP 漏注角度，致填充方向/密度失配（三联差异主因）。
> 修正值由源重渲染像素计量＋头字段（code 2/41/52/8，未动 code 78 私有图案数据）推导：比例＝nominal×系数，角度＝源头值，origin＝各区首线/首段对齐量（容差 ±20mm，整图三联亚像素）。推导证据：`acceptance-evidence/metrology/`（METROLOGY.md＋metrology.log＋PNG）。
> 定位（重画句柄必变，禁止按柄写死）：每图 `entities {"type":"Hatch"}` 列全量，按（图案，nominal 比例，图层，首环包络≈下表包络 ±1mm）过滤得柄，再 `hatchedit`。查询形：
> `cadcraft-cli run outputs/<英文>.dxf --cmd 'entities {"type":"Hatch","limit":200}'` → 取 geometry.pattern/scale/layer/loops[0].vertices 算包络 → 对表执行。

| 图 | 定位（图案 s nominal＋图层＋包络/行引用） | hatchedit 参数（scale/angle/origin） | 说明 |
|---|---|---|---|
| gable-elevation-2 | ANSI33 s120，A-HATCH，`(-235,-25760.4,9300,-19825.4)`（SUP-GABLE2 主区） | scale 1524，angle 45，origin [-43, 20] | 主区 |
| gable-elevation-2 | ANSI37 s25，A-HATCH，SUP-GABLE2 3 压条包络 | scale 317.5（angle 0 不变，origin 缺省） | 65mm 压条（亚像素） |
| gable-elevation-1 | ANSI33 s120，A-HATCH，`(-300,200,9235,6135)`（SUP-GABLE1 主区） | scale 1524，angle 45，origin [-25.5, -23] | 主区 |
| gable-elevation-1 | ANSI37 s25，A-HATCH，SUP-GABLE1 3 压条包络 | scale 317.5 | 压条 |
| roof-plan | ANSI32 s100，A-ROOF，`(0,0,51250,8500)`＋`(75100,0,105000,8500)` | scale 1270，angle 45，origin [50.7, 0] | 西/东大区（同网格） |
| roof-plan | ANSI32 s100，A-ROOF，`(51650,900,74700,4250)`＋`(51750,4750,74700,9000)`＋`(73650,0,74700,900)` | scale 1270，angle 45，origin [260.7, 0] | 中南/中北/小块（同网格） |
| roof-plan | 规则：同包络重复 hatch 删至留一 | — | 本次示例：小块一对柄删其一 |
| rear-elevation | ANSI33 s200，A-HATCH，SUP-ELEV-REAR 全部 ANSI33 s200 REAL 行（13 区，包络见该表） | scale 2540，angle 45，origin [-45, -34] | 西/中/东＋小块全局网格 |
| rear-elevation | ANSI37 s25，A-HATCH，SUP-ELEV-REAR 全部 ANSI37 s25 REAL 行（17 区） | scale 317.5（origin 缺省） | 压条 |
| rear-elevation | ANSI32 s20，A-HATCH，`(86750.2,3199.9,87950.2,3499.9)`（BL1 框） | scale 254，angle 135（origin 缺省） | 百叶框内 |
| rear-elevation | ANSI37 s25，A-CURT，`(400,0,1235,91.2)`＋`(3765,0,4600,53.7)`（SUP-ELEV-REAR A-CURT 37 行） | scale 317.5（origin 缺省） | 2 小条带；另西带包络 `(-300,5000,31285,5935)` 不画 37（源 loop 引擎渲染为空，已验证 crop，见 closeout §10） |
| front-elevation | ANSI33 s200，A-HATCH，`(7265,0,51485.5,5935)`＋`(73715,0,82435.3,5935)`＋`(90000.3,0,105235.5,5935)`＋`(-299.8,0,-226.6,5935)` | scale 2540，angle 45，origin [-45, 25] | 西/东/窄条全局网格 |
| front-elevation | ANSI33 s120，A-HATCH，`(51550.4,65,63085.3,4700)`（门廊） | scale 1524，angle 45，origin [-173.7, -70] | 门廊独立网格 |
| front-elevation | ANSI37 s25，A-HATCH，SUP-ELEV-FRONT 全部 ANSI37 s25 REAL 行（13 压条＋东三角顶点行） | scale 317.5（origin 缺省） | 东三角顶点 `(90000.1,5935.0)→(90000.1,0.0)→(105300.3,0.0)`，非矩形 |
| front-elevation | LINE s20，A-HATCH，SUP-ELEV-FRONT 4 条 LINE s20 行包络 | scale 152，angle 45（origin 缺省） | 65mm 条带 |
| ground-floor-plan | ANSI33 s20，A-WALL，`(59900,4300,60100,9000)` | scale 254（angle 0 不变，origin 缺省） | 200 宽墙带 |

复验：gate1×6＋info×6＋xdiff（期望全 PASS，XDIFF: PASS）；6 图按 render-windows 重渲染；R4（1000 框线数差 ≤2）抽主区复核（方法见 metrology.py R4 节）。

> 本次运行句柄示例（一次性，跨运行失效，仅供交叉核对，不作执行依据）：g2 主区 3CE1；g1 主区 3CE0；roof 西/东 3D31/3D33、中 3D2D/3D2F/3D35（删重复 3D5B）；rear 33×13（3DD4/3DD2/3DC6/3DC4/3DC2/3DA8/3DA6/3DA4/3DA2/3DA0/3D9E/3D9C/3D9A）、37×17（A-HATCH）、BL1 3D76、A-CURT 条带 PL 7424/7425＋hatch 8579/7426（删西带 3D4A）；front 200×4（3D7B/3DA3/3D9D/3D79）、门廊 3D85、37×14（含三角 PL 8429＋hatch 842A）、LINE×4；ground 3F4D。

---
（全文完。配套清单见 acceptance-checklist.md。）
