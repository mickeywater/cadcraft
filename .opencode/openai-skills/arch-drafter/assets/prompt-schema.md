# prompt-schema（arch-drafter 建筑规格输入模式说明）

- 机器版：`assets/prompt-schema.yaml`（v0.5.0，字段约束以 yaml 为准，本文件为解读与话术）。
- 依据：`benchmarks/workshop-annex/source-analysis.md`（6 张原图反向提炼）+ `assets/mapping-schema.md`（画法引用）。
- 产出：`building-spec.yaml`（Grill 收敛结果，须通过 §5 结构校验 R1–R6 + R5b/R5c + R7/R8 + R9/R10）。
- 版本：0.5.0（P2：分区屋面＋箭线坡度＋多层骨架＋r6_waiver 标准化；旧 0.4.0 spec 兼容放行；变更见 §6）。数字口径：长度/坐标 mm（整数优先，小数至多 1 位），标高 m（3 位小数），坡度 %（至多 1 位小数），轴号一律字符串。

## 1 七域总览

| 域 | 键 | Grill 轮次 | 必填 | 说明 |
|---|---|---|---|---|
| 1 项目与图幅 | `project` | 第 1 轮首问 | 是 | 项目名、单体定性、比例、出图清单 |
| 2 轴网与结构 | `axes_structure` | 第 1 轮 | 是 | 坐标系、数字/字母/无号轴、柱梁支撑 |
| 3 竖向标高 | `elevations` | 第 1 轮 | 是 | 全楼标高表、立面 Y 向轴线 |
| 4 分区与围护 | `zones_envelope` | 第 2 轮 | 是 | 房间、外墙/隔墙/幕墙、保温、做法 |
| 5 门窗洞口表 | `openings` | 第 2 轮 | 是 | 门表、窗表、编号规则（门窗至少一项非空） |
| 6 屋面与排水 | `roof_drainage` | 第 3 轮 | 是 | 屋面类型、坡度、雨水斗/管、溢流口、排水沟 |
| 7 设备与注记 | `equipment_annotations` | 第 3 轮 | 是 | 暖通/洁具/消防/留洞、散水地坪、图题、通用说明 |

7 域在实例中一律齐全（R1）；域内选填字段缺键/空值语义见 R2v2（§5）：
有非空默认的缺键用默认，无 default 键的缺键=无，仅 2 个待定 null 字段须显式给值或 null。

## 2 字段定义（按域，必填 ★ / 选填 ☆）

### 2.1 project（10 字段）

| 字段 | 必填 | 类型 | 默认 | 说明 |
|---|---|---|---|---|
| `project_name` | ★ | string | — | 项目名称（中文，写入图签） |
| `building_name` | ★ | string | — | 单体名称（中文） |
| `building_class` | ☆ | enum | 戊类 ※ | 甲/乙/丙/丁/戊五选一（E10，错别字 R3 拦截） |
| `fire_rating` | ☆ | enum | 二级 ※ | 一/二/三/四级四选一（E10，错别字 R3 拦截） |
| `floors_above_ground` | ★ | integer | — | 地上层数（多层时宜等于 `floors[]` 长度，R9 WARN） |
| `floors` | ☆ | list | `[]` | 多层骨架 `[{floor, name, elevation_m}]`（P2 skeleton；绘图暂按单层执行，多层几何后票） |
| `drawing_scale` | ★ | enum | 1:150 ※ | 1:50/1:100/1:150/1:200（须配 `_TCH_ARCH&&50/100/150/200` 样式族，按 scale 取项，P3） |
| `sheet_set` | ★ | list | — | 出图清单，元素 `{drawing, title}`，顺序即验收顺序 |
| `length_unit` | ★ | enum | mm | 固定 mm，不可更改 |
| `elevation_unit` | ★ | enum | m | 固定 m，不可更改 |

（※ = 常规工业建筑建议值，建议待规范确认；见 §3。）

### 2.2 axes_structure（7 字段）

| 字段 | 必填 | 类型 | 默认 | 说明 |
|---|---|---|---|---|
| `origin` | ★ | map | — | 原点恒为 1 轴 × A 轴交点（`{at_numbered_axis: "1", at_lettered_axis: "A"}`） |
| `numbered_axes` | ★ | list | — | 数字轴 `[{id, position_mm}]`；允许缺号，按原样列，不脑补 |
| `lettered_axes` | ★ | list | — | 字母轴 `[{id, position_mm}]` |
| `unnumbered_axes` | ☆ | list | `[]` | 无号附加轴 `[{direction, position_mm, applies_to}]`，只画通线 |
| `columns` | ☆ | list | `[]` | 柱 `[{id, at, column_type, symbol_scale}]` |
| `beams` | ☆ | list | `[]` | 钢梁 `[{id, from, to}]`（源空，预留） |
| `bracings` | ☆ | list | `[]` | 柱间支撑 `[{id, bay}]`（源空，预留） |

后立面镜像语义（18→1、含 2/17 轴）由 arch-draw 按 `numbered_axes` 自动推导，
spec 只存一套整数轴。立面 Y 向轴线见域 3 `facade_axis_lines`。

### 2.3 elevations（2 字段）

| 字段 | 必填 | 类型 | 默认 | 说明 |
|---|---|---|---|---|
| `levels` | ★ | list | — | 标高点 `[{key, value_m, label}]`，至少含室内外地坪；`±0.000` 存 `0.000` |
| `facade_axis_lines` | ☆ | map | `{}` | 立面 Y 向轴线 `{front: [...], rear: [...]}`（m）；缺省 arch-draw 按 levels 生成 |

workshop-annex 注意：前后立面檐口 5.300、山墙 5.400，按源分列两 key；
后立面缺 -0.150（疑似源疏漏，按源绘制不补）；地面卫生区另有 -0.008/-0.020。

### 2.4 zones_envelope（5 字段）

| 字段 | 必填 | 类型 | 默认 | 说明 |
|---|---|---|---|---|
| `rooms` | ★ | list | — | 房间 `[{name, bounds, floor_level_key, fire_note, label_height}]`，`bounds` 为四轴包络 |
| `exterior_walls` | ★ | list | — | 外墙段 `[{id, along, from_mm, to_mm, base_line_mm, insulation}]` |
| `partition_walls` | ☆ | list | `[]` | 轻质隔墙 `[{id, from, to}]` |
| `curtain_walls` | ☆ | list | `[]` | 幕墙 `[{id, kind, block, instances}]`，块须命中 mapping-schema §4 |
| `finish_notes` | ☆ | list | `[]` | 做法说明 `[{text, applies_to}]`，原文抄录，Grill 按墙面归纳 5~8 条 |

`floor_level_key` 须命中域 3 `levels[].key`（R5）。`fire_note` 取值三选一（E8）：
`""`=无，`REF`=引用 `project.building_class`/`fire_rating`（arch-draw 拼接渲染），
其他原文为例外（须用户亲口指定，校验报 R5c warning）。保温 `hatch_spacing_mm` 默认 51.4（※）。
幕墙实例 `curtain_walls[].instances[]`：`at`（★，插入点）+ `scale`（☆，默认 `[1,1]`）
+ `rotation`（☆整数，默认 0，常规 0/90/180/270，见 R8）。

### 2.5 openings（4 字段；instances 展开见下，E9）

| 字段 | 必填 | 类型 | 默认 | 说明 |
|---|---|---|---|---|
| `doors` | ☆ | list | `[]` | 门 `[{mark, width_mm, block, instances}]`，`width_mm` 即块 scale.x |
| `windows` | ☆ | list | `[]` | 窗 `[{mark, width_mm, kind, block, paint_spec?, instances}]`，`kind` 含百叶 louver |
| `label_rule` | ★ | map | — | 编号规则固定值：`_TCH_WINDOW` / 446.25 / 洞口上方居中；`offset_mm` 默认 390（D11） |
| `r6_waiver` | ☆ | string | — | R6 豁免（标准化：`理由，用户YYYY-MM-DD确认`；非空放行 R6，review C1 转 SKIP-豁免见 P6） |

门实例 `doors[].instances[]` 内部结构：

| 子字段 | 必填 | 类型 | 定义域 |
|---|---|---|---|
| `at` | ★ | [number, number] | 插入点 [x, y]（mm），居洞口中心、墙中线 |
| `mirror_x` | ☆ | boolean | 默认 false；true 则 scale.x 取负 |
| `mirror_y` | ☆ | boolean | 默认 false；true 则 scale.y 取负 |
| `rotation` | ☆ | integer | 默认 0；插入旋转角（度，常规 0/90/180/270，见 R8） |
| `wall_ref` | ★ | string | 外墙 id（须命中域 4，或哨兵 `INTERIOR`=隔墙/室内洞口、`FACADE`=立面特有无平面对应；空串非法，R5 拦截） |

窗实例 `windows[].instances[]` 内部结构：`at`（★，洞口中心；百叶为立面坐标）、
`rotation`（☆ integer，默认 0）、`wall_ref`（★，定义域同门，百叶填 `FACADE`）。

百叶结构化（E5）：`kind: louver` 时 `block` 须为 `NONE` 且 `paint_spec: {pattern, scale}`
必填（R5b 三者互锁：louver⟺NONE⟺paint_spec）；有块窗种不得填 `paint_spec`
（无 default 键，缺键=无，R2v2）。不许把百叶扔进 `general_notes` 自由文本冒充收敛。

R6：`doors` + `windows` 至少一项非空；纯墙体/纯屋顶 0 门窗须用户亲口确认并写入 `openings.r6_waiver`（标准化格式，WARN 放行）。
无编号门 `mark` 填 `NONE_序号`。

### 2.6 roof_drainage（7 字段）

| 字段 | 必填 | 类型 | 默认 | 说明 |
|---|---|---|---|---|
| `roof_type` | ★ | enum | — | accessible=上人 / inaccessible=不上人 / maintenance=检修（P2 新增；`roof_zones` 非空时为默认回退值） |
| `roof_zones` | ☆ | list | `[]` | 分区屋面 `[{id, roof_type, elevation_m, bounds?}]`（P2；每区独立类型与标高，高低跨由此表达；`bounds` 缺键=逻辑分区） |
| `slopes` | ☆ | list | `[]` | 坡度 `[{value_percent, style?, arrow_size?, triangle_orientation?, label_at}]`；`style` 默认 triangle（三角几何见 mapping-schema §6.4），leader=箭线坡度（配 `arrow_size` 默认 500，R10） |
| `drains` | ☆ | list | `[]` | 雨水斗 `[{id, at, mirror_y}]`（A-DRAIN-01, scale 1.5, Ø281） |
| `downspouts` | ☆ | list | `[]` | 雨水立管 `[{id, at}]`（TG_Y 覆盖，唯一例外） |
| `overflows` | ☆ | list | `[]` | 溢流口 `[{id, at, diameter_mm}]`（r75 圆，洞径默认 150 ※） |
| `gutters` | ☆ | list | `[]` | 排水沟 `[{id, along, from_mm, to_mm, width_mm}]`（画法见 mapping §6.4；`width_mm` 默认 500，D10；`along` 另有 `center`=中间内天沟，此时 `center_mm` 必填（R7，X 向沟给 Y，本版仅 X 向）） |

坡度字图面写作：triangle `0.5%%%`/`5%%%`（渲染为 %），5% 配竖三角、0.5% 配横三角；leader `10%`/`2%`/`1%`（箭线，引线+注记，箭头 500 经 overrides 生效，P3 按 scale 联动）。

### 2.7 equipment_annotations（8 字段）

| 字段 | 必填 | 类型 | 默认 | 说明 |
|---|---|---|---|---|
| `hvac_outdoor_units` | ☆ | list | `[]` | VRF 室外机 `[{at, mirror_x, rotation}]`（垫座只画一次，见 mapping-schema §6.5；`rotation` ☆整数默认 0，见 R8） |
| `hvac_pipes` | ☆ | list | `[]` | 冷媒管 `[{from, to}]` |
| `plumbing_fixtures` | ☆ | list | `[]` | 洁具 `[{block, at, scale, rotation}]`（A-FIXT-01~07；FIXT-01 缩放 [±600,-600]；`rotation` ☆整数默认 0，见 R8） |
| `fire_equipment` | ☆ | list | `[]` | 消防 `[{kind, at}]`（源空，预留） |
| `reserved_holes` | ☆ | list | `[]` | 留洞 `[{at, size_mm}]`（`size_mm` 可 null） |
| `site` | ☆ | map | `{}` | 室外 `{apron_width_mm, ground_line, steps}`（地坪宽线默认画） |
| `title_rule` | ★ | map | — | 图题固定值：主字 1050 / 比例 750；`axis_range_note` 起止轴号（字高 Phase 4 统一为 750） |
| `general_notes` | ☆ | list | `[]` | 通用说明 `[{text, sheet}]`，原文抄录 |

## 3 默认建议值清单（来源标注规则）

凡标 ※ 的默认值均为"常规工业建筑建议值，建议待规范确认"——Grill 逐条明示，
严禁编造国标条文号（library/ Phase 3 才建，无条文可引）。

| # | 字段 | 默认值 | 来源说明（Grill 原样告知用户） |
|---|---|---|---|
| D1 | `building_class` | 戊类 | workshop-annex 原图注记；换项目请用户确认 |
| D2 | `fire_rating` | 二级 | workshop-annex 原图注记；换项目请用户确认 |
| D3 | `drawing_scale` | 1:150 | 6 张原图统一比例；换比例须同步确认标注样式族 |
| D4 | `unnumbered_axes[].applies_to` | 四图全用 | 原图规律（屋面/正立面/地面/后立面按位列出） |
| D5 | `columns[].symbol_scale` | 200 | 源值（个别拉伸 500 者单列实例） |
| D6 | `rooms[].floor_level_key` | indoor_floor | 常规做法；卫生区降板单独问 |
| D7 | `exterior_walls[].insulation.hatch_spacing_mm` | 51.4 | 源众数 51.3~51.6，建议待规范确认 |
| D8 | `overflows[].diameter_mm` | 150 | 源值（洞直径 150mm），建议待规范确认 |
| D9 | `site.ground_line` | true | 原图前后立面通长地坪线，建议保留 |
| D10 | `gutters[].width_mm` | 500 | 源中区内沟（y4250/4750）与北檐沟（y8500/9000）双处实测 500 |
| D11 | `label_rule.offset_mm` | 390 | 源 3 处编号基线距被标物近边 390.1/388.5/388.5 众数 |

固定值（非建议、无需确认，Grill 直接写入并告知）：`length_unit=mm`、
`elevation_unit=m`、`origin=1×A`、`label_rule` 全套、`title_rule` 字高、
`plumbing_fixtures` 块缩放源值、`facade_axis_lines` 缺省自动生成。

待定值（填 `null`，Grill 明确告知用户"后票定，当前留空"）：
`reserved_holes[].size_mm`、`site.apron_width_mm`。

## 4 Grill 分轮话术（arch-grill 执行依据）

三轮顺序固定：骨架与标高 → 围护与门窗 → 屋面细部与设备。每轮先复述已确认项，
再问本轮项；用户说"按常规/你定"时填入 §3 默认并标记来源；用户数字与原图规律冲突时
复核一遍，不擅自覆盖。

### 第 1 轮：骨架与标高（域 1+2+3，约 8~13 问）

1. 项目名称、单体名称、地上层数？（→ `project` 三必填，无默认，必须问；多层追问各层层名与楼面标高 → `floors[]`，R9）
2. 火灾危险性类别、耐火等级？（→ D1/D2；用户说"常规"则填戊类/二级并声明来源）
3. 出图比例？（→ D3；默认 1:150，声明须配族内对应项 `_TCH_ARCH&&50/100/150/200` 按 scale 取项，P3）
4. 出哪几张图？（→ `sheet_set`；默认 6 张全套，顺序即验收顺序）
5. 数字轴几条、轴号、间距？（→ `numbered_axes`；提醒"缺号请直说，如无 2/17 轴"）
6. 字母轴几条、轴号、进深？（→ `lettered_axes`）
7. 有无附加轴线（无轴号的）？在哪几张图出现？（→ `unnumbered_axes` + D4）
8. 柱子：类型（钢/混凝土）、位置（轴线交点或坐标）？（→ `columns` + D5）
9. 有无钢梁、柱间支撑？（→ `beams`/`bracings`；无则 `[]`）
10. 标高：室内外地坪、檐口、女儿墙顶/屋脊各多少？（→ `levels`；提醒 3 位小数、±0.000 存 0.000）
11. 立面轴线与标高是否一一对应？后立面有无缺失项？（→ `facade_axis_lines`；默认自动生成）

### 第 2 轮：围护与门窗（域 4+5，约 8~10 问）

1. 房间清单：名称、范围（起止轴线）、楼面是否降板？（→ `rooms` + D6；卫生间字高 525 其余 750）
2. 外墙：分几段、走向、起止坐标、墙中线定位？（→ `exterior_walls`）
3. 外墙保温：材料、间距？（→ `insulation` + D7；说明图案待投放不影响字段）
4. 轻质隔墙位置？（→ `partition_walls`；无则 `[]`）
5. 幕墙/竖挺/入口：在哪、哪种块、几个点位、是否镜像？（→ `curtain_walls`；块名须报 mapping-schema §4 四选一）
6. 墙面做法说明原文？（→ `finish_notes`；按墙面归纳 5~8 条，逐条抄录原文）
7. 门：编号、宽度、块、每个安装点（坐标/墙段/镜像）？（→ `doors`；无编号用 NONE_序号）
8. 窗（含百叶）：编号、宽度、类型、块、安装点？（→ `windows`；提醒百叶归 louver）
9. （告知非问）编号规则固定：`_TCH_WINDOW`/446.25/洞口上方居中，间距默认 390（D11，源实测众数）。（→ `label_rule`）
10. 门窗若全无：与用户确认纯墙体/纯屋顶 0 门窗设计，写入 `openings.r6_waiver`（标准化格式`理由，用户YYYY-MM-DD确认`，R6 WARN 放行）。（→ R6）

### 第 3 轮：屋面细部与设备（域 6+7，约 8~12 问）

1. 上人/不上人/检修屋面？单区还是分区（高低跨/混合屋面）？（→ `roof_type` 必问 + `roof_zones[]`，每区类型与标高，R9）
2. 坡度：几处、坡度值、三角还是箭线、注记位置？（→ `slopes`；triangle 提醒 5% 配竖三角、0.5% 配横三角；leader 追问箭头尺寸默认 500，R10）
3. 雨水斗：几个、坐标、是否镜像？（→ `drains`）
4. 雨水立管位置？（→ `downspouts`；说明 TG_Y 线型自动处理）
5. 溢流口：几个、圆心、洞径？（→ `overflows` + D8）
6. 排水沟：走向、起止、沟宽？（→ `gutters` + D10；沟宽默认 500，源双处实测；追问有无中间内天沟（`along: center`，须报中心线坐标 `center_mm`，本版仅 X 向）与檐沟分段（遇伸缩缝拆多条目））
7. VRF 室外机：几个、坐标、镜像？冷媒管走向？（→ `hvac_outdoor_units`/`hvac_pipes`）
8. 洁具：类型块、点位、缩放？（→ `plumbing_fixtures`；块名七选一，缩放报源值）
9. 消防设备、暖通留洞？（→ `fire_equipment`/`reserved_holes`；无则 `[]`，洞尺寸可 null）
10. 散水宽？地坪线画否（默认画）？台阶位置？（→ `site` + D9）
11. 图题起止轴号注记？通用说明文字原文？（→ `title_rule.axis_range_note`/`general_notes`）
12. （告知非问）图题字高固定 1050/750；起止轴号字高 Phase 4 统一为 750。

### 收敛输出

三轮问完 → 组装 `building-spec.yaml` → 跑 §5 结构校验 → 通过则交付，
不通过则返回对应轮次补问（缺失/类型/引用错误定位到字段级）。

## 5 结构校验规则 R1–R6 + R5b/R5c + R7/R8 + R9/R10（与 prompt-schema.yaml 尾部一致，yaml 为准）

- R1 顶层：`schema` == `prompt-schema`，`spec_version` == yaml `version`（旧 `0.4.0` 兼容 WARN 放行），7 域齐全，无多余顶层键。
- R2 必填（v2）：required=true 不得缺失、不得 null；required=false 缺键时有非空默认用默认、
  无 default 键允许缺键（=无），仅 2 个待定 null 字段须显式给值或 null。
- R3 类型：string/number/integer（bool 不算）/boolean/enum（值在表内，E10 类别错别字拦截）/list/map；带 unit 的 number 须合数字口径。
- R4 嵌套：list 元素合 items 声明，map 子键须在 fields 内；递归至叶子，不因深度截断漏报。
- R5 引用：`floor_level_key` 命中 `levels[].key`；`wall_ref` 必填，外墙 id 命中或哨兵 INTERIOR/FACADE，空串非法；`block`（NONE 除外）命中 template.dxf 块定义。
- R5b 百叶互锁：`kind: louver` ⟺ `block: NONE` ⟺ `paint_spec` 必填。
- R5c 注记 warning：`fire_note` 非空非 REF 告警（不判 FAIL），运行记录须说明例外原文。
- R6 门窗非空：`doors`+`windows` 至少一项非空，否则写入 `openings.r6_waiver`（标准化格式）WARN 放行。
- R7 内天沟条件必填：`gutters[].along == center` 时 `center_mm` 必填，由 `build_anchor.py` A4 强制（缺失 `A4-center` FAIL）；本版仅支持 X 向内天沟。
- R8 插入旋转：doors/plumbing/curtain/hvac/windows 实例 `rotation` 为整数（R3 类型覆盖；常规 0/90/180/270，135 系源残留复刻；arch-draw 照值插入）。
- R9 多层/分区一致性（WARN 为主）：`floors[]` floor 号唯一、`floors_above_ground` 宜等于长度、`elevation_m` 宜命中标高表；`roof_zones[]` id 唯一；`bounds` 四轴号须命中轴表（未命中 review B8 FAIL）。
- R10 坡度表达：`slopes[].style` 缺键默认 triangle；triangle 缺 `triangle_orientation` 则 review B9 FAIL；leader 省略 orientation（有值 WARN 忽略），`arrow_size` 默认 500；B9 配对仅判 triangle，leader 只判 B10 范围。

## 6 版本与回修

- v0.1.0（Phase 2 初稿）：7 域 × 40 字段；待定 4 项（编号间距/沟宽/洞尺寸/散水宽）Phase 4 定。
- v0.2.0（Phase 2 品味返工 E1–E10）：`building_class`/`fire_rating` enum 化（E10）；
  `wall_ref` 必填+哨兵（E7）；`fire_note` REF 引用化（E8）；windows 加 `paint_spec`、
  `block` 加 `NONE`（E5）；R2 缺键口径 v2、R5b/R5c（E5/E7/E8）；新增 §7 展开公式（E6）；
  `insulation.material`/`fire_equipment.kind` 无权威全集，保持 string（E10 留痕，F2）。
  校验器随 skill 进版本：`skills/arch-grill/validate_spec.py`（E1）。
- v0.3.0（Phase 4）：`label_rule.offset_mm` 默认 390（D11，源 3 处众数）、
  `gutters[].width_mm` 默认 500（D10，源双处实测）；待定 null 缩为 2 项
  （`reserved_holes[].size_mm`、`site.apron_width_mm`）；余冻结。
- v0.4.0（Phase 5 源实测回修）：`gutters[].along` 加 `center`（中间内天沟）＋ `center_mm`
  （R7，along=center 时必填，本版仅 X 向）；doors/plumbing/curtain/hvac 实例加 `rotation`
  （R8，整数默认 0；windows 已有不改）；旧 spec 内容后向兼容（仅 `spec_version` 字串跟随）。
- v0.5.0（P2 泛化）：`roof_drainage` 加 `roof_zones[]`（每区独立 `roof_type`/`elevation_m`/`bounds?`，R9）＋ `roof_type` 枚举加 `maintenance`；
  `slopes[]` 加 `style`（triangle/leader，默认 triangle）＋ `arrow_size`（默认 500）＋ `triangle_orientation` 改选填（R10）；
  `project` 加 `floors[]` 骨架（floor/name/elevation_m，R9）；`openings.r6_waiver` 标准化（格式+文档+C1 联动见 P6）；
  旧 0.4.0 spec 内容后向兼容（`spec_version` 兼容 WARN 放行，见 R1）。
- Phase 5 三联验收若发现字段缺失/口径漂移，回修本 schema（升版本）后重跑 Grill 模拟复验。

## 7 Grill 规律展开公式（E6：calc 可重算）

凡标 `# calc` 的实例值必须能由本节公式重算；公式编号写入 spec 注释
（如 `# calc F2(5000,9500,11)`）；Grill 请用户确认公式输入（起步/步长/个数）
与首末值，确认过程记入运行记录。用户逐项拍板的值标 `# user`，不是 calc。

| 编号 | 公式 | 输入 | 适用 |
|---|---|---|---|
| F1 | 枚举展开：`值 = 笛卡尔(集合A × 集合B)` | 两集合（如 16 数字轴 × 南北排） | columns 柱网、rooms 均分提议 |
| F2 | 线性均布：`at_k = start + k·step`（k=0..n-1） | start/step/n（+固定轴坐标） | 竖挺/门廊窗/溢流口/留洞/VRF（用户明确授权均布者；F1：只授权"分区摆"未授权参数者不得套用） |
| F3 | 随附生成：`派生点 = f(源点)`（如冷媒管 `to=[x,9300]`） | 源点集 + 映射 | hvac_pipes 随外机 |
| F4 | 奇偶交错：`mirror_k = (k 为奇数)` | 序号 k | drains/VRF/FIXT-01 镜像交错 |

F1 均分提议（如车间 6 间展轴号）若分段不均匀，须用户逐段确认起止，确认后 provenance 为
`# user`（Grill 提议 + 用户拍板 ≠ calc）。拿不定公式的摆位（如异形洁具）必须标待定、
入运行记录未收敛项，不许拿用户一句话授权当数值依据（与"Grill 不脑补"一致）。


