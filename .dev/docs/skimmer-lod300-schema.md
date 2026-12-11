# Skimmer LOD300 数据模式（Schema）v0.2

## 1 目的

本文件定义 Skimmer 的 LOD300 数据模式。模式描述建筑 4 类构件（墙体、门洞、窗、楼板）以及轴网和标高。两种生产者输出本模式：DXF 提取管线和大模型。一种消费者读取本模式：Three.js 建模程序。文字登记位于 companion md 文件，不进入 JSON。

## 2 范围

### 2.1 在范围内

- 建筑墙体（含女儿墙）。
- 门洞、窗、百叶、预留洞。
- 地面楼板和屋面楼板。
- 轴网和标高。
- 默认值表。
- 数据溯源和校验规则。

### 2.2 不在范围内

- 结构构件（梁、柱、基础、钢筋）。
- 机电设备和管线。
- 装修面层和节点详图。
- 施工工艺信息。
- 文字登记内容（门窗编号、房间名、材料说明）。文字登记位于 companion md 文件。

## 3 术语

- 中心线：墙体平面中心轨迹。提取程序由双线配对计算中心线。
- 轮廓环：楼板平面边界。轮廓环隐含闭合，不重复首点。外环为逆时针。
- 洞口底标高（sill_z）：洞口底面绝对标高，单位为毫米。
- 高程基准：±0.000 对应 Z=0。
- 生产者：输出本模式数据的程序。生产者分为 dxf_extractor 和 llm。
- 假设值（assumed）：图纸不可量测、生产者采用默认值的字段标记。
- 默认值（defaults）：项目级缺省数值。生产者引用默认值时必须标记 assumed。
- 文字登记：companion md 文件中的文字表格。文件名约定为 lod300-notes.md，与 lod300.json 同目录。

## 4 总则

- 单位固定为毫米。生产者必须完成单位换算。消费者不做单位换算。
- 平面坐标采用项目坐标系。元数据记录坐标系来源。
- 高程采用绝对标高。元数据记录基准说明。
- 线性容差默认为 1 毫米。校验程序使用该容差。
- 标识符在全文件唯一。轴号在轴网唯一。标高名在标高表唯一。
- 数据分离原则：参与建模的数值、几何、引用键进入 JSON；仅供人阅读的文字进入 companion md。能被引用的短码保留在 JSON，标签和说明文字移入 md。
- 默认值由 defaults 提供。引用默认值的字段所在实体标记 assumed=true。

## 5 实体定义

### 5.1 元数据（meta）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| schema_version | 字符串 | 是 | 固定为 "0.2"。 |
| project | 字符串 | 是 | 项目名称。 |
| units | 字符串 | 是 | 固定为 "mm"。 |
| origin_note | 字符串 | 是 | 坐标系来源说明。 |
| datum_note | 字符串 | 是 | 高程基准说明。 |
| extent_2d | 包围盒 | 是 | 项目包围盒，含 min 和 max 两点。校验程序拒绝盒外几何。 |
| producer | 对象 | 是 | 生产者信息，含 kind（dxf_extractor 或 llm）、tool、model、created_at。 |
| sources | 字符串数组 | 否 | 来源图纸文件名清单。 |

### 5.2 默认值（defaults）

| 字段 | 类型 | 必填 | 初值 | 说明 |
|---|---|---|---|---|
| slab_thickness_ground | 数字 | 是 | 150 | 地面楼板厚，单位为毫米。 |
| slab_thickness_roof | 数字 | 是 | 120 | 屋面楼板厚，单位为毫米。 |

初值为建议值。用户在使用前逐项确认。不同意初值时修改 JSON 的 defaults 并在 notes 文件中记录。引用默认值的实体标记 assumed=true。

### 5.3 轴网（axes）

轴网为对象数组。每项含 name、p0、p1。轴线以 p0 和 p1 两点定义方向。轴号唯一。

### 5.4 标高（levels）

标高为对象数组。每项含 name、elevation。elevation 为绝对标高，单位为毫米。标高名唯一。标高说明文字位于 notes 文件。

### 5.5 墙体（walls）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| id | 字符串 | 是 | 全文件唯一。 |
| kind | 枚举 | 是 | exterior、interior、parapet 三选一。 |
| centerline | 点数组 | 是 | 不少于 2 点。直线或折线。 |
| thickness | 数字 | 是 | 大于 0，单位为毫米。 |
| base_z | 数字 | 是 | 墙底绝对标高。 |
| top_z | 数字 | 是 | 墙顶绝对标高，大于 base_z。 |
| base_level | 字符串 | 否 | 引用的标高名，必须存在于标高表。 |
| top_level | 字符串 | 否 | 引用的标高名，必须存在于标高表。 |
| assumed | 布尔值 | 否 | 默认 false。含假设值时为 true。 |
| source | 溯源对象 | 否 | 见 5.8。 |

材质说明位于 notes 文件。

### 5.6 洞口（openings）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| id | 字符串 | 是 | 全文件唯一。 |
| kind | 枚举 | 是 | door、window、louver、reserved_hole 四选一。 |
| host_wall | 字符串或空 | 是 | 宿主墙体 id。独立框填空。 |
| position | 点 | 是 | 洞口中心点，位于墙体中心线上。 |
| width | 数字 | 是 | 大于 0。沿墙方向洞口宽。 |
| height | 数字 | 是 | 大于 0。竖向洞口高。 |
| sill_z | 数字 | 是 | 洞口底面绝对标高。 |
| assumed | 布尔值 | 否 | 默认 false。含假设值时为 true。 |
| source | 溯源对象 | 否 | 见 5.8。 |

门窗编号和开启方式位于 notes 文件。

### 5.7 楼板（slabs）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| id | 字符串 | 是 | 全文件唯一。 |
| kind | 枚举 | 是 | ground 或 roof。 |
| boundary | 轮廓环 | 是 | 不少于 3 个不同点。隐含闭合。外环为逆时针。 |
| holes | 轮廓环数组 | 否 | 默认为空。洞环位于外环内部。 |
| top_z | 数字 | 是 | 板顶绝对标高。 |
| thickness | 数字 | 是 | 大于 0。板厚向下。不可量测时引用 defaults。 |
| slope | 对象 | 否 | 含 direction_deg 和 gradient_permille。坡度仅为标注。 |
| assumed | 布尔值 | 否 | 默认 false。含假设值时为 true。 |
| source | 溯源对象 | 否 | 见 5.8。 |

几何保持平板。消费者忽略坡度计算几何，保留坡度用于标注显示。分区说明位于 notes 文件。

### 5.8 溯源（source）

溯源对象含 drawing（必填）和 handles（字符串数组，默认为空）。DXF 提取生产者必须填写 drawing。handles 记录来源实体句柄。

## 6 JSON Schema 文件

机器可读模式位于 skimmer-lod300.schema.json（与本文件同目录）。校验程序先通过 JSON Schema 校验，再执行第 7 章规则。

## 7 校验规则

- V1：units 等于 "mm"。
- V2：全文件标识符唯一，轴号唯一，标高名唯一。
- V3：墙体中心线不少于 2 点，厚度大于 0，top_z 大于 base_z。
- V4：洞口位于宿主墙体范围内，容差为 1 毫米。host_wall 为空时跳过本规则。
- V5：洞口底面不低于墙底，洞口顶面不高于墙顶，容差为 1 毫米。
- V6：轮廓环不少于 3 个不同点，面积大于 0。洞环位于外环内部。
- V7：全部几何位于 extent_2d 范围内。超出范围判定失败。
- V8：引用的标高名必须存在于标高表。
- V9：校验程序输出假设值清单。假设值不判定失败，但进入 QA 清单。
- V10：楼板厚度等于对应默认值且未标记 assumed 时，进入 QA 核查清单。

## 8 文字登记

companion md 文件名约定为 lod300-notes.md，与 lod300.json 同目录。文件包含以下章节：默认值确认清单、门窗编号表、房间表、墙体材料表、标高说明表、分区说明表、QA 签字。模板见 skimmer-notes-template.md（与本文件同目录）。消费者程序不读取本文件。

## 9 生产者契约

### 9.1 DXF 提取生产者

- 输出 lod300.json，必须通过全部校验规则。
- 同步输出 lod300-notes.md。门窗编号表覆盖全部 openings。
- 必须填写 source.drawing。
- 不可量测字段引用 defaults，并标记 assumed=true。

### 9.2 大模型生产者

- 输出 lod300.json 内容和 notes 文件内容，不输出解释文字。
- 必须引用轴号和标高名，不自创坐标基准。
- 必须使用毫米。
- 不确定字段引用 defaults 并标记 assumed=true，不编造精确数值。
- JSON 输出必须通过全部校验规则，否则判定失败并重新生成。

## 10 消费者契约（Three.js）

- 墙体：沿中心线挤出，厚度为 thickness，高度为 base_z 至 top_z。
- 洞口：在宿主墙体对应位置减去 width×height 矩形洞，洞底为 sill_z。host_wall 为空时放置独立框，不开洞。
- 楼板：按轮廓环挤出平板，板顶为 top_z，板厚向下为 thickness。坡度仅用于标注。
- 消费者仅读取 lod300.json，不读取 notes 文件。
- 消费者假设输入已通过校验，不做容错修复。

## 11 示例

```json
{
  "meta": {
    "schema_version": "0.2",
    "project": "功能车间/辅房",
    "units": "mm",
    "origin_note": "采用地面图图纸坐标，X向东，Y向北",
    "datum_note": "±0.000对应Z=0",
    "extent_2d": {"min": [-4000, -1000], "max": [106200, 10200]},
    "producer": {"kind": "dxf_extractor", "tool": "skimmer-extract 0.1"},
    "sources": ["功能车间-地面.dxf", "功能车间-屋面.dxf", "功能车间-正立面图.dxf", "功能车间-后立面图.dxf", "山墙1.dxf", "山墙2.dxf"]
  },
  "defaults": {"slab_thickness_ground": 150, "slab_thickness_roof": 120},
  "axes": [
    {"name": "1", "p0": [0, -1000], "p1": [0, 10000]},
    {"name": "A", "p0": [-1000, 0], "p1": [106000, 0]}
  ],
  "levels": [
    {"name": "-0.150", "elevation": -150},
    {"name": "±0.000", "elevation": 0},
    {"name": "5.300", "elevation": 5300},
    {"name": "6.000", "elevation": 6000}
  ],
  "walls": [
    {"id": "W-EXT-N-01", "kind": "exterior", "centerline": [[0, 9150], [105000, 9150]], "thickness": 300, "base_z": -150, "top_z": 6000, "base_level": "-0.150", "top_level": "6.000", "source": {"drawing": "功能车间-地面.dxf", "handles": []}}
  ],
  "openings": [
    {"id": "WIN-001", "kind": "window", "host_wall": "W-EXT-N-01", "position": [15000, 9150], "width": 1300, "height": 1300, "sill_z": 1100, "source": {"drawing": "功能车间-地面.dxf", "handles": []}}
  ],
  "slabs": [
    {"id": "SLB-ROOF-W", "kind": "roof", "boundary": [[-300, -300], [51550, -300], [51550, 9300], [-300, 9300]], "top_z": 6000, "thickness": 120, "assumed": true, "slope": {"direction_deg": 180, "gradient_permille": 5}}
  ]
}
```

示例墙体中心线 y=9150 由外墙双线 y=9000 和 y=9300 配对得出。示例洞口宽 1300、高 1300、台高 1100，对应编号 C1313 记录于 notes 门窗编号表。示例屋面板厚 120 引用默认值，标记 assumed。

## 12 版本历史

- v0.2（2026-12-09）：新增 defaults。移除 description、material_note、designation、operation、zone_note。文字登记移入 companion md。
- v0.1（2026-12-09）：首版。覆盖建筑 4 类构件。
