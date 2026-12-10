# Grill 模拟运行记录（Phase 2 退出门禁证据）

- 时间：2026-12-10（初稿），品味返工复验同日。执行：arch-grill SKILL.md + prompt-schema v0.2.0。
- 输入（一句口头简略需求，用户原话）：
  > "建一栋105米长、9米进深的单层功能车间，1:150出全套6张图，常规做法就行。"
- 输出：`benchmarks/workshop-annex/building-spec.yaml`（611 行，通过 R1–R6 + R5b，见 §5）。
- 角色扮演：本记录中"用户"按 workshop-annex 原图规律作答（依据 source-analysis.md），
  "Grill" 严格按 skills/arch-grill/SKILL.md + prompt-schema.md §4 话术追问。
- 问答计数：第 1 轮 11 问、第 2 轮 10 问、第 3 轮 12 问，共 33 问，零补问轮（一次收敛）。
- 品味返工（E1–E10）复验见 §7；本记录正文已按 v0.2.0 全文订正（E2/E3/E4 计数与来源）。

## 1 第 1 轮：骨架与标高（域 1+2+3）

G1 项目名称、单体名称、地上层数？
U1 「功能辅房，单体叫功能车间，单层。」
→ `project_name`/`building_name`/`floors_above_ground=1`（user）。

G2 火灾危险性类别、耐火等级？
U2 「按常规。」
G2 「类别取戊类、耐火取二级（常规工业建筑建议值，建议待规范确认，非国标条文）。」
U2 「行。」→ D1/D2。

G3 出图比例？
U3 「1:150。」→ `# user`（亲口指定，未触发 D3 默认，E3；须配 `_TCH_ARCH&&150` 样式族已告知。）

G4 出哪几张图？
U4 「全套 6 张。」→ `sheet_set` 按验收顺序（user），图题中文名逐张确认。

G5 数字轴几条、轴号、间距？（提醒：缺号请直说。）
U5 「16 条：1 轴 0，3 轴 7500……18 轴 105000，就缺 2 和 17 号。」（逐条报全表。）
→ `numbered_axes` 16 条（user）；Grill 复核"缺号按原样画，不脑补"，用户确认。

G6 字母轴？
U6 「A 轴 0，B 轴 2400，C 轴 9000。」→ `lettered_axes`（user）。

G7 有无附加轴线？在哪几张图出现？
U7 「X=51150/51650/74100/75000 四条，屋面和正立面有；地面再加 X=18500/60000、Y=4500。」
→ `unnumbered_axes` 7 条（user，适用图逐条报）。

G8 柱子类型与位置？
U8 「钢柱，沿南北墙，每条数字轴一根。」
G8 按 F1（16 数字轴 × {Y=0 南排, Y=9000 北排}）展开 32 根，公式输入与首末根（C1/C32）
请用户确认；符号缩放取 200（D5，建议待规范确认）。
U8 「行。」→ `columns` 32 根（user 口述 + calc F1 + D5）。

G9 有无钢梁、柱间支撑？
U9 「没有。」→ `beams=[]`、`bracings=[]`（user）。

G10 标高：室内外地坪、檐口、女儿墙顶/屋脊？
U10 「室外 -0.150，室内 ±0，卫生区 -0.020 和 -0.008，连廊栏杆 4.700，正后立面檐口 5.300，山墙檐口 5.400，女儿墙顶 6.000。」
→ `levels` 8 条（user，3 位小数，±0 存 0.000）。

G11 立面轴线与标高是否一一对应？后立面有无缺失？
U11 「后立面 -0.150 那条轴线图上没有，按图绘制，不补；其余自动生成。」
→ `facade_axis_lines={}`（user，缺失项已记录）。

第 1 轮收敛：域 1/2/3 必填齐全，16 轴 + 8 标高，复述用户确认无误。

## 2 第 2 轮：围护与门窗（域 4+5）

G1 房间清单：名称、范围、楼面是否降板？
U1 「车间 6 间均分，门廊 1 间（9~11 轴南侧），连廊 2 间（两端北侧），男卫女卫盥洗 3 间（4~6 轴，降板 -0.020/-0.020/-0.008）。」
G1 车间均分按 F1 提议分段（[1,4]/[4,7]/[7,9]/[9,12]/[12,14]/[14,18]），分段不均匀，
请用户逐段拍板起止；楼面默认室内地坪（D6）；防火注记 6 间车间填 REF（引用项目级 D1/D2，E8）。
U1 （逐段确认起止。）「行。」→ `rooms` 12 间（user 拍板 + D6 + fire_note REF），卫生间字高 525 其余 750。

G2 外墙分几段、走向、起止、墙中线定位？
U2 「四面通长：南墙 Y=0、北墙 Y=9000 从 0 到 105600，西墙 X=0、东墙 X=105000 从 0 到 9000。」
→ `exterior_walls` 4 段（user）。

G3 外墙保温材料、间距？
U3 「岩棉，常规。」
G3 「间距取 51.4（源众数 51.3~51.6，建议待规范确认）；保温图案占位不影响字段。」
U3 「行。」→ D7。

G4 轻质隔墙位置？
U4 「卫生区 4 条：横两条（Y=3600 从 15 米到 30 米；Y=5700 从 60 米到 75 米），竖两条（X=18500、X=22500 从 B 轴到 C 轴）。」
→ `partition_walls` 4 条（user）。

G5 幕墙/竖挺/入口：在哪、哪种块、几个点位、是否镜像？
U5 「南墙 11 个竖挺均布，Y=-335；两端入口各 1 个，X=7150/107150。就这些。」
G5 块名报 mapping-schema §4：竖挺排取 A-CUR-MULL-01（X 镜像 [-1,1]），入口取 A-ENTRY-01；
11 点位按 F2(5000,9500,11) 均布展开，公式输入与首末点请用户确认。
U5 「行。」→ `curtain_walls` CW1（user+calc F2）+CW2（user 实点）。其余幕墙块（MULL-02/面板）用户未提，本轮未收敛（见 §4）。

G6 墙面做法说明原文？
U6 （逐条口述 6 条，见 spec `finish_notes`。）Grill 按墙面归纳拼合，用户逐条确认原文。
→ `finish_notes` 6 条（user）。

G7 门：编号、宽度、块、安装点？
U7 「M1024 两樘（18500,4350 / 21798.8,5700），无编号三樘（Y=3600 那排三樘），M1524 一樘（15000,2050），MLC2442 两樘（北墙 2500 和 102500），MLC2447 两樘（Y=5700 那排两樘）；镜像按图上方向来。」
G7 块：M1024/无编号取 A-DOR-01（1000/1050），其余取 A-DOR-02（1500/2400）；
无编号门记 NONE_1 组；镜像按源规律取（DOR-01 上镜像/Y 镜像、M1524 X 镜像、MLC 按 ± 实例取）。
U7 「行。」→ `doors` 5 组 10 樘（user 点位；隔墙门 `wall_ref: INTERIOR` 哨兵经确认，E7）。
U7 另：「还有 MQ1/MQ2/MD1824 三个编号，洞口位置我定不了，先不进表。」
→ 记 §4 待补项（Grill 不脑补洞口）。

G8 窗（含百叶）：编号、宽度、类型、块、安装点？
U8 「C1313 五樘北墙（11250/17650/33750/41250/54750，Y=9150），XC1313 两樘北墙（26250/48000），还有一樘没编号的在（17650,8900）要转 180 度，后立面门廊 3 樘均布；后立面还有 1 处百叶，在 10~11 轴间、檐口下 1 米、洞口 1300 宽。」
G8 块：C/XC 取 A-WIN-01（1300），无编号取 A-WIN-02（记 NONE_W1，rot 180），门廊取 A-WIN-03（记 MC1，
kind=curtain_window，X 按 F2(20000,30000,3) 展开，`wall_ref: FACADE`）；百叶结构化入表（E5）：
记 BL1，kind=louver + block=NONE + paint_spec ANSI32 s20（源 A-百叶实测值），
at 换算 X=(52250+62700)/2=57475、Y=5300-1000=4300，`wall_ref: FACADE`，换算请用户确认。
U8 「行。」→ `windows` 5 组 12 樘（user + calc F2 + E5 百叶）。

G9 （告知）编号规则固定：`_TCH_WINDOW`/446.25/洞口上方居中，统一间距 Phase 4 定，当前留空 null。
U9 「知道了。」→ `label_rule`（固定值 + `offset_mm: null` 待定告知）。

G10 门窗 R6 检查：门 10 樘 + 窗 12 樘，非空通过，无需豁免。（E4 订正：初稿"窗 13 樘"为加总笔误。）

第 2 轮收敛：`rooms` 12、`exterior_walls` 4、`label_rule` 固定值写入，R6 通过。

## 3 第 3 轮：屋面细部与设备（域 6+7）

G1 上人/不上人屋面？
U1 「不上人。」→ `roof_type=inaccessible`（user，无默认必问）。

G2 坡度：几处、坡度值、三角朝向、注记位置？
U2 「5% 九处配竖三角，0.5% 十处配横三角，位置我逐条报。」（19 对字位逐条报，见 spec。）
→ `slopes` 19 对（user；图面 `%%%` 写法已告知）。

G3 雨水斗：几个、坐标、是否镜像？
U3 「6 处：（7150/37200/82850/97850,8750）+（52100/74375,4500），镜像交错。」
→ `drains` 6 处（user）。

G4 雨水立管位置？
U4 「3 根，随前 3 处雨水斗。」→ `downspouts` 3 根（user；TG_Y 自动处理已告知）。

G5 溢流口：几个、圆心、洞径？
U5 「后立面檐口下 400，均布 22 个，洞径常规。」
G5 洞径取 150（D8，建议待规范确认）；22 点位按 F2(2500,4750,22) 展开，公式输入与首末点请用户确认。
U5 「行。」→ `overflows` 22 个（user 口述 + calc F2 + D8）。

G6 排水沟：走向、起止、沟宽？
U6 「南北檐口各一条通长，沟宽没定。」
G6 「沟宽留空 null，画法 Phase 4 定。」→ `gutters` 2 条（user + `width_mm: null` 待定告知）。

G7 VRF 室外机：几个、坐标、镜像？冷媒管走向？
U7 「北墙外两排，6+13 均布；冷媒管随外机，每台一条进墙短线。」
G7 点位按 F2 展开（排 1 F2(10000,16000,6)@Y9881.4 / 排 2 F2(5000,7500,13)@Y9668.4，
镜像 F4 奇偶交错）+ 冷媒管按 F3（`to=[x,9300]`）展 19 条；公式输入与首末值请用户确认。
U7 「行。」→ `hvac_outdoor_units` 19 + `hvac_pipes` 19（user 口述 + calc F2/F3/F4）。

G8 洁具：类型块、点位、缩放？
U8 「FIXT-01 七台点位我报（16600/20100 两列七个点），FIXT-06 一台（18600,8500），其余你按卫生区分区摆。」
G8 「分区摆需要具体点位或均布授权：你只说了分区（02 在 4~6 轴卫生区、05 在 Y=5580 一排、
07 在 X=18400 一列），没授权均布 start/step，我不能反凑公式。8 台实点先入表
（FIXT-01 镜像 F4 奇偶交错请确认），其余 16 台（02×4/03×2/04×4/05×3/07×3）记未收敛项，
待你补实点或书面确认均布方案后补收敛。」
U8 「行，就这样。」→ `plumbing_fixtures` 8 台（user 实点 + F4）；16 台入 §4 未收敛项（F1）。

G9 消防设备、暖通留洞？
U9 「消防没有；C 墙 6 个留洞均布，尺寸没定。」
G9 点位按 F2(10000,17000,6)@Y9150 展开，公式输入与首末点请用户确认；尺寸留空 null（待定告知）。
U9 「行。」
→ `fire_equipment=[]`（user）；`reserved_holes` 6 个（user 口述 + calc F2 + `size_mm: null`）。

G10 散水宽？地坪线画否？台阶位置？
U10 「散水没定；地坪线画；后立面台阶 1 条（100100 到 104901，Y=0）。」
→ `site`：`apron_width_mm: null`（待定告知）、`ground_line: true`（D9）、`steps` 1 条（user）。

G11 图题起止轴号注记？通用说明文字原文？
U11 「轴号注记 1~18；说明 4 条：与道路顺坡连接、水泥找平层平整度正负差相加小于 20mm、LOGO 及背后骨架由总包单位二次深化、具体位置由业主确定后再施工。」
→ `axis_range_note`（user："1~18"）+ `general_notes` 4 条（user 原文抄录）。（E5：百叶已回 windows 结构化，不再入注记。）

G12 （告知）图题字高固定 1050/750；起止轴号字高 Phase 4 统一为 750。
U12 「知道了。」→ `title_rule`（固定值）。

第 3 轮收敛：`roof_type` 已定，`title_rule` 固定值写入，选填已显式 `[]`/`{}`/`null`。

## 4 默认使用清单与未覆盖项

默认建议使用（7/9，E2/E3 订正：初稿"9/9 全用"与"D4 未触发"自相矛盾，实数为 7/9）：
D1 戊类、D2 二级、D5 柱符号 200、D6 楼面室内地坪、D7 保温间距 51.4、D8 溢流洞径 150、
D9 地坪线画——每条已向用户声明"常规工业建筑建议值，建议待规范确认"。
未触发默认 2 项：D3（用户亲口指定 1:150，provenance 为 user，E3 二选一）、
D4（无号轴适用图用户逐条指定）。

待定 null 4 项（已告知用户"Phase 4 定，当前留空"）：
`label_rule.offset_mm`、`gutters[].width_mm`、`reserved_holes[].size_mm`、`site.apron_width_mm`。

本轮未收敛项（用户未提/待定，Grill 不脑补，不硬填）：
1. 幕墙 MULL-02/面板/门廊样条：用户只确认竖挺排 + 两端入口，其余未提。
2. MQ1/MQ2/MD1824 三编号：洞口位置用户待定，未进表。
3. 洁具 16 台（FIXT-02×4/03×2/04×4/05×3/07×3）：点位无源值（源仅给分区/排列），
   用户只授权"分区摆"未授权均布参数，按 §7 自立规矩入未收敛项（F1）；
   待用户补实点或书面确认均布方案后 Grill 补收敛。块缩放源值已确认
   （FIXT-01 [±600,-600]、FIXT-04 默认 [0.8,0.8]），点位确认后直接套用。
（E5 复验：百叶已结构化入表，不再列未收敛项。）

## 5 结构校验输出全文（Q2 证据，v0.2.0 复验重跑＋F1 收尾重跑）

命令：`python3 .agents/plugins/arch-drafter/skills/arch-grill/validate_spec.py .agents/plugins/arch-drafter/benchmarks/workshop-annex/building-spec.yaml`

```text
schema: prompt-schema v0.2.0 | spec: .agents/plugins/arch-drafter/benchmarks/workshop-annex/building-spec.yaml
checked: 1576 fields, 264 lists
RESULT: PASS (R1-R6 + R5b 全过)
```

负向测试（v0.2.0 复验，副本测完即删）：
- louver 配 `A-WIN-01`（block 非 NONE）→ FAIL（R5b 互锁）；
- `wall_ref` 空串 → FAIL（R5 空串非法，E7）；
- `fire_note` 手抄原文 → WARNING + PASS（R5c，不判 FAIL）；
- `building_class` 填"戊类 "（尾空格）→ FAIL（R3 enum 拦截，E10）。
四项语义皆符合预期（FAIL 者退出码 1，warning 者退出码 0）。

## 6 插件校验状态

`agy plugin validate .agents/plugins/arch-drafter --strict`（v0.2.0 复验重跑）：skills 1（arch-grill 被识别），
Validation passed，EXIT=0。唯一 warning 为 Phase 0 既有 no-logo 提示（与本票无关，不处理）。

## 7 品味返工复验（E1–E10 逐条）

| # | 返工内容 | 复验方式 | 结论 |
|---|---|---|---|
| E1 | 校验器进版本：`skills/arch-grill/validate_spec.py`（223 行，路径自适应，Phase 3–4 可重跑）；`.tmp/` 只留 `validate-rerun.log` 运行痕迹 | 新路径重跑 §5（F1 后 1576/264） | PASS |
| E2 | 默认计数改实数 7/9（D3/D4 未触发），spec 注释 + §4 全文统一 | 全文 grep `D3`/`D4`/`9/9` | 无残留矛盾表述 |
| E3 | `drawing_scale` provenance 二选一：`# user`（亲口指定，未触发 D3）；SKILL 补 provenance 契约第 5 条 | spec 注释 + §4 | 干净 |
| E4 | 无号轴注释 6→7；自查抓到 windows"13 樘"加总笔误→12（含百叶后 5 组 12 樘）；G10/§4 同步 | 全文计数复核 | 对账一致 |
| E5 | 百叶结构化：BL1（louver/NONE/paint ANSI32 s20/at 换算/FACADE）入表，R5b 互锁；注记删除 | 正向 PASS + N1 负向 R5b 拦截 | 收敛 |
| E6 | md 新增 §7 公式 F1–F4；spec calc 挂公式编号；rooms 改 user 拍板；F1 收尾：16 台洁具反凑公式删除，按 §7 入未收敛项 | 抽查重算：F2(2500,4750,22) 末项=2500+21×4750=102250=OF22 ✓ | 可重算 |
| E7 | `wall_ref` 必填+哨兵（schema+md§2.5+实例三处统一）；8 樘门 INTERIOR、MC1/BL1 FACADE | 正向 PASS + N2 空串拦截 | 收紧 |
| E8 | 6 间房 `fire_note: REF` 单源引用；R5c warning | 正向零 warning + N3 手抄 warning+PASS | 单源 |
| E9 | md §2.5 展开 instances 子表 + wall_ref 定义域 + R5b，不跳 yaml 可懂 R5 | 通读 §2.5 | 自足 |
| E10 | `building_class`/`fire_rating` string→enum；其余有限集合（material/kind）无权威全集，保持 string（理由见报告） | N4 错别字 R3 拦截 | 拦住 |

## 8 Phase 4 回填闭环（本记录 §4 未收敛项 §3 更新；§§1–7 为 Phase 2 历史，不改）

- 触发：哥 digest 卡书面确认 16 台洁具按 F2 均布方案画（总管 F2 派单随附全文）。
- 实测：`benchmarks/workshop-annex/fixtures-f2-survey.md`（只读机查 24 台插入点 + 61 条隔断线
  + 分区几何；裁图目检复核）。结论：9 台拟合 F2（G1 FIXT-02×3 `F2(4349.4,1200,3)`、
  G2 FIXT-05×3 `F2(19148.4,700,3)` 精确；G3 FIXT-07×3 `F2(6250,925,3)` 首末精确、
  中点 calc 7175 与源 7150 差 +25 已披露）；7 台 `# surveyed` 实测单点入表（survey §4；
  推荐选项 A 按 `# user` 实测点入表）。
- 回填：spec `plumbing_fixtures` 8→24 台（9 条 `# calc F2` 注释紧贴段上，A3 机读；
  7 条 `# surveyed` 实测单点）；`--pending-fixtures` 16→0；`spec_version` 0.2.0→0.3.0。
- 默认落地：D10 沟宽 500（源双处实测）、D11 编号间距 390（源 3 处众数）写入 spec；
  待定 null 4 项→2 项（余 `reserved_holes[].size_mm`、`site.apron_width_mm`）。
- 复验（本票收尾）：validate_spec `RESULT: PASS`（v0.3.0，1704 fields / 296 lists）；
  build_anchor.py `ANCHOR: PASS`（8 组 F2 共 70 项 0mm；RD5/RD6 偏沟 WARN 预期内）；
  review_spec.py `--pending-fixtures 0` → `RESULT: PASS`（B 全过，PENDING 清零无此行）。
- §4 未收敛项第 3 条状态：全部闭环（9 台 calc + 7 台 surveyed，PENDING 清零；
  2026-12-11 总管代裁选项 A：7 台标 `# surveyed` 实测来源，不标 `# user`）。
- 诚实残留清单（本票未闭环，转显式延期项，不冒充"无残留"）：
  - DFR-1 MQ1/MQ2/MD1824 洞口未进表：缺 prompt-schema LINE-opening 表达 + 用户确认洞口归属；
    定方：schema 扩展（后票）+ 用户；何时：Phase 5 回修。
  - DFR-2 留洞尺寸 null：缺洞尺寸源值；定方：用户指定；何时：后票（v0.3.0 仍待定）。
  - DFR-3 散水宽 null：缺用户指定（Phase 4 未排入）；定方：用户；何时：后票。

## 9 Phase 5 源实测重模附录（本记录 §§1–8 为 Phase 2/4 历史，不改）

- 触发：Phase 5 终验源实测（只读机查全量插入点/线/hatch/文字 + 渲染目检），以源为准逐项判定。
- 结论：角色扮演用户口述中 8 处均布/均分系虚构（源无此规律），已按源实测改为 surveyed 数据行，
  旧 calc 标签删除：VRF 双排 F2（改 19 成对实测）、冷媒管 F3（改 19 墙 stub 实测）、
  CW1 竖挺 F2(5000,9500,11)（改两端簇 5+6＋2 游离实测）、MC1 F2(20000,30000,3)（改 49700/56450/63200 实测）、
  溢流口 F2(2500,4750,22)@y4900（改后立面基部 22 圆实测）、留洞 F2(10000,17000,6)（源无此物，删表）、
  柱网 F1（改 _FZH 11 台实测＋钢柱 38 矩补充表）、房间 F1 均分（改 10 源标签房重模，连廊删）。
- 同步修正：BL1（87350,3349.9）、门 10 樘/洁具 24 台/幕墙/VRF 插入 rotation＋镜像精确网（R8）、
  沟（删南沟 G1、北沟拆 G2W/G2E、加中沟 M1，R7）、散水宽 800 实测（DFR-3 闭环）。
- DFR 处置变更：DFR-1 归属已定（MQ1/MQ2=东西端幕墙编号，MD1824=盥洗室隔墙 U 口编号，按 SUP-TAG 画 TEXT，
  schema LINE-opening 表达仍后票）；DFR-2 改"源无此物删表"（3 真套管洞走 SUP-SLEEVE）；DFR-3 按源实测 800 定值。
- schema：prompt-schema v0.3.0→v0.4.0（R7 内天沟＋R8 插入旋转），mapping 0.9.0→0.9.1；
  判定过程全量见 `benchmarks/workshop-annex/acceptance-evidence/repair-closeout.md`。
- 本记录 §§1–7 的 33 问口径与 §8 复验结论保持历史有效；场景 A 验收剧本以 `acceptance-prompt.md` 内 v0.4.0 数据为准。

