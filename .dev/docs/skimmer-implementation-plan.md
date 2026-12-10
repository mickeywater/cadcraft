# Skimmer 提取管线 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 实现 Skimmer 7 阶段提取管线，输入 DXF 施工图，输出符合 schema v0.2 的 lod300.json 和 lod300-notes.md。

**Architecture:** 提取器使用 ezdxf 读取 DXF（精确、可单测，仓库已有依赖）。cadcraft-cli 仅用于 S0 体检（skipped/readNotes）和 S6 预览渲染。校验器先行，后续各阶段输出直接接受校验。

**Tech Stack:** Python 3.11、pytest、jsonschema 4.26、ezdxf 1.4.5、cadcraft-cli 0.21.0。

**Spec:** `.dev/docs/skimmer-lod300-schema.md`、`.dev/docs/skimmer-workflow-spec.md`、`.dev/docs/skimmer-lod300.schema.json`、`.dev/docs/skimmer-notes-template.md`。执行者同时阅读本计划和 spec。

## Global Constraints

- 单位固定为毫米，不做运行时换算。
- 线性容差 TOL_LINEAR = 1.0。交叉验证报警阈值 XCHECK_TOL = 5.0。
- schema_version = "0.2"。顶级键为 meta、defaults、axes、levels、walls、openings、slabs。
- 区分 S1 过滤包围盒与建模 `meta.extent_2d`：S1 `FILTER_BBOX` 须覆盖轴号 `_AXISO` 与外部标高文字/符号（地面图 `y` 下探至 `-5000`）；`meta.extent_2d` 由 S5 按最终 `walls`/`openings`/`slabs`/`axes` 并集生成并用于 V7 校验。
- inputs/ 只读。outputs/ 接收输出。开发期预览图写入 /tmp/opencode。S6 正式产物写入 outputs/qa/。
- 仓库当前无 git 历史，且根目录已存在大型二进制 DWG/DXF 文件。Task 1 执行 `git init` 后仅暂存源码、测试、文档与 JSON/MD 产物，不把大型二进制图纸纳入提交。
- 每个 Task 遵循 TDD：先写失败测试，再实现，再提交。
- .gitignore 忽略 `__pycache__`、`*.pyc`、`*.filtered.dxf`。JSON、日志、md 交付物进入版本库。

## Review Focus

- 后立面 x 未镜像（直接使用立面 x）导致高度挂接到错误跨。期望：Task 9 测试锁定轴 11 映射（正 62700 对应后 42300），且镜像总跨度由主表/立面轴网动态求得（单元测试保留默认参数）。
- 门窗块 scaleX/scaleY 宽厚颠倒或误把门块等比缩放当墙厚。期望：Task 8 测试锁定窗块 `C1313` 读出宽 1300、厚 300；门块 `$DorLib2D$` 不取 `abs(yscale)` 作墙厚，统一经 `host_wall` 绑定墙厚，且输出 JSON 不含 Schema 外的 `wall_thickness`/`rotation_deg`。
- 越界块（x 约正负几十万）混入导致包围盒爆炸，同时避免误删轴号与 `HATCH`。期望：Task 5 测试锁定 `FILTER_BBOX` 删除 35 个越界实体、`HATCH` 按 `paths` 包围盒判定、轴号 `_AXISO` 与建筑内实体全部保留。
- 双线跨走廊误配对导致中心线错误。期望：Task 7 测试使用双排墙合成图，断言无跨排配对。
- 5.300 与 5.400 冲突被静默导致高度错误。期望：Task 9 测试断言默认抛出 E4 报警并列出两个值。

---

### Task 1：校验器结构规则与脚手架

**Files:**
- Create: `src/skimmer/__init__.py`
- Create: `src/skimmer/common.py`
- Create: `src/skimmer/validate.py`
- Create: `tests/test_validate_structural.py`
- Create: `.gitignore`

**Interfaces:**
- Produces: `REPO_ROOT: Path`、`SCHEMA_PATH: Path`（.dev/docs/skimmer-lod300.schema.json）、`TEMPLATE_PATH: Path`、`TOL_LINEAR = 1.0`、`XCHECK_TOL = 5.0`、`UNITS = "mm"`、`SCHEMA_VERSION = "0.2"`、`class SkimmerError(Exception)`（字段 kind、stage、message）、`read_json(path: str) -> dict`、`write_json(path: str, obj: dict) -> None`。
- Produces: `@dataclass ValidationError {code: str, message: str, ref: str}`、`@dataclass ValidationResult {ok: bool, errors: list[ValidationError], qa_items: list[str]}`、`load_schema() -> dict`、`validate_file(data: dict) -> ValidationResult`（本任务覆盖 JSON Schema、V1、V2、V3、V6、V7、V8）。

- [ ] **Step 1: 初始化仓库与目录**

Run: `git init && mkdir -p src/skimmer tests && printf '__pycache__/\n*.pyc\n*.filtered.dxf\n' > .gitignore && git add .gitignore && git status --short`
Expected: 显示 git 初始化成功，.gitignore 已暂存。

- [ ] **Step 2: 编写失败测试**

```python
import copy, pytest
from skimmer.validate import validate_file

GOOD = { ... }  # 复制 spec 第 11 章示例全文

@pytest.mark.parametrize("mutate,code", [
    (lambda d: d["meta"].update(units="m"), "V1"),
    (lambda d: d["openings"].append({**d["openings"][0], "id": "WIN-001"}), "V2"),
    (lambda d: d["walls"][0].update(thickness=0), "V3"),
    (lambda d: d["slabs"][0].update(boundary=[[0,0],[1,1]]), "V6"),
    (lambda d: d["walls"][0].update(centerline=[[0,0],[999999,0]]), "V7"),
    (lambda d: d["walls"][0].update(base_level="9.999"), "V8"),
])
def test_rules(mutate, code):
    bad = copy.deepcopy(GOOD)
    mutate(bad)
    r = validate_file(bad)
    assert not r.ok and code in [e.code for e in r.errors]

def test_good_passes():
    assert validate_file(copy.deepcopy(GOOD)).ok
```

- [ ] **Step 3: 运行测试确认失败**

Run: `pytest tests/test_validate_structural.py -v`
Expected: FAIL，模块不存在。

- [ ] **Step 4: 实现 `common.py` 与 `validate.py`（结构规则）**

使用 `jsonschema.Draft202012Validator` 加载 `SCHEMA_PATH`，先做 Schema 校验，再执行 V1、V2、V3、V6、V7、V8 规则函数：
- V1：`meta.units == "mm"`。
- V2：跨 `walls`/`openings`/`slabs` 的 `id` 全局唯一；`axes[].name` 唯一；`levels[].name` 唯一。
- V3：`len(centerline) >= 2`、`thickness > 0`、`top_z > base_z`。
- V6：`boundary` 至少 3 个互异顶点且鞋带面积 `> 0`；若存在 `holes`，每个洞环同样满足面积 `> 0` 且位于外环 `boundary` 内部。
- V7：`walls.centerline`、`openings.position`、`slabs.boundary`/`holes` 与 `axes.p0`/`p1` 均位于 `meta.extent_2d` 范围内（容差 `TOL_LINEAR`）。
- V8：若墙体填写了非空 `base_level` 或 `top_level`，须存在于 `levels[].name` 中。

- [ ] **Step 5: 运行测试确认通过**

Run: `pytest tests/test_validate_structural.py -v`
Expected: PASS。

- [ ] **Step 6: 提交**

```bash
git add src/skimmer tests/test_validate_structural.py
git commit -m "feat: add structural validator V1-V3,V6-V8"
```

### Task 2：校验器几何规则

**Files:**
- Modify: `src/skimmer/validate.py`（扩展 validate_file，新增 V4、V5、V9、V10）
- Create: `tests/test_validate_geometry.py`

**Interfaces:**
- Consumes: `validate_file`、`ValidationError`、`ValidationResult`、`TOL_LINEAR`。
- Produces: 扩展后的 `validate_file`。V4 在 `host_wall is None` 时跳过；否则检查 `position` 到宿主墙 `centerline` 折线段的垂直距离及纵向投影均落在墙段范围内（容差 `TOL_LINEAR` = 1 毫米）。V5 检查 `sill_z >= base_z - TOL_LINEAR` 且 `sill_z + height <= top_z + TOL_LINEAR`（`host_wall is None` 时跳过）。V9 将 `assumed=True` 实体记入 `qa_items`。V10 比对 `slab.thickness` 与 `defaults` 对应项（`ground` 对 `slab_thickness_ground`，`roof` 对 `slab_thickness_roof`），相等且未标记 `assumed` 则记入 `qa_items`。`qa_items` 条目统一以规则号为前缀，格式为 `"[V9] ..."` 与 `"[V10] ..."`。

- [ ] **Step 1: 编写失败测试**

```python
def test_v4_off_wall_fails():
    bad = copy.deepcopy(GOOD)
    bad["openings"][0]["position"] = [15000, 8000]  # 偏离中心线 1150
    r = validate_file(bad)
    assert not r.ok and "V4" in [e.code for e in r.errors]

def test_v5_overflow_fails():
    bad = copy.deepcopy(GOOD)
    bad["openings"][0].update(sill_z=5000, height=2000)  # 顶 7000 超墙顶 6000
    r = validate_file(bad)
    assert not r.ok and "V5" in [e.code for e in r.errors]

def test_v9_v10_qa_items():
    r = validate_file(copy.deepcopy(GOOD))  # 示例屋面板厚 120 已标记 assumed
    assert r.ok and any("SLB-ROOF-W" in q for q in r.qa_items)
    bad = copy.deepcopy(GOOD)
    bad["slabs"][0].update(assumed=False)
    r2 = validate_file(bad)
    assert r2.ok and any("V10" in q for q in r2.qa_items)
```

- [ ] **Step 2: 运行测试确认失败**

Run: `pytest tests/test_validate_geometry.py -v`
Expected: FAIL，V4/V5 未触发。

- [ ] **Step 3: 在 `validate.py` 实现 V4、V5、V9、V10**

点到折线段取各段最小距离。V9/V10 只写 qa_items，不写 errors。

- [ ] **Step 4: 运行测试确认通过**

Run: `pytest tests/ -v`
Expected: PASS。

- [ ] **Step 5: 提交**

```bash
git add src/skimmer/validate.py tests/test_validate_geometry.py
git commit -m "feat: add geometric validator V4,V5,V9,V10"
```

### Task 3：notes 模块

**Files:**
- Create: `src/skimmer/notes.py`
- Create: `tests/test_notes.py`

**Interfaces:**
- Produces: `parse_tables(md_text: str) -> dict[str, list[dict[str, str]]]`（键为 ## 标题去前缀文本，如 "2 门窗编号表"；值按表头解析为行字典）。
- Produces: `check_coverage(opening_ids: list[str], tables: dict[str, list[dict[str, str]]]) -> list[str]`（读取 "2 门窗编号表" 的 "洞口 id" 列，返回缺失 id）。
- Produces: `render_notes(data: dict) -> str`（data 键为 project、defaults、openings、rooms、walls、levels、zones；openings 行字典含 opening_id、designation、operation；输出章节与模板一致）。

- [ ] **Step 1: 编写失败测试**

```python
def test_parse_template_headings():
    tables = parse_tables(TEMPLATE_PATH.read_text())
    assert "2 门窗编号表" in tables and "7 QA 签字" in tables

def test_coverage_finds_missing():
    tables = {"2 门窗编号表": [{"洞口 id": "WIN-001", "编号": "C1313"}]}
    assert check_coverage(["WIN-001", "WIN-002"], tables) == ["WIN-002"]

def test_render_contains_row():
    md = render_notes({"project": "P", "defaults": {}, "openings": [{"opening_id": "WIN-001", "designation": "C1313", "operation": "固定"}], "rooms": [], "walls": [], "levels": [], "zones": []})
    assert "| WIN-001 | C1313 |" in md
```

- [ ] **Step 2: 运行测试确认失败**

Run: `pytest tests/test_notes.py -v`
Expected: FAIL，模块不存在。

- [ ] **Step 3: 实现 `notes.py`**

按模板表头逐节渲染。列顺序与模板一致。

- [ ] **Step 4: 运行测试确认通过**

Run: `pytest tests/test_notes.py -v`
Expected: PASS。

- [ ] **Step 5: 提交**

```bash
git add src/skimmer/notes.py tests/test_notes.py
git commit -m "feat: add notes parse render coverage"
```

### Task 4：S0 体检

**Files:**
- Create: `src/skimmer/dxf_read.py`
- Create: `src/skimmer/s0_inspect.py`
- Create: `tests/test_s0.py`

**Interfaces:**
- Produces: `cadcraft_info(dxf_path: str) -> dict`（执行 ["cadcraft-cli", "info", "--compact", dxf_path] 并解析单行 JSON；失败抛 SkimmerError("E1", "s0", ...))。
- Produces: `inspect(dxf_path: str) -> dict`（报告键为 file、entities、layers、blocks、skipped、readNotes、extents）。
- Produces: `gate(report: dict) -> None`（skipped.count 非 0 或 readNotes 非空则抛 SkimmerError("E1", "s0", ...)）。

- [ ] **Step 1: 编写失败测试**

```python
GROUND = "inputs/功能辅房/功能车间-地面.dxf"

def test_ground_inspect_clean():
    r = inspect(GROUND)
    assert r["skipped"]["count"] == 0 and r["readNotes"] == []
    gate(r)

def test_gate_rejects_skipped():
    with pytest.raises(SkimmerError) as e:
        gate({"skipped": {"count": 2}, "readNotes": []})
    assert e.value.kind == "E1"

def test_info_failure_raises_e1(monkeypatch):
    monkeypatch.setattr("skimmer.dxf_read.subprocess.run", boom)
    with pytest.raises(SkimmerError):
        cadcraft_info("nope.dxf")
```

- [ ] **Step 2: 运行测试确认失败**

Run: `pytest tests/test_s0.py -v`
Expected: FAIL，模块不存在。

- [ ] **Step 3: 实现 `dxf_read.py`（cadcraft 部分）与 `s0_inspect.py`**

subprocess.run 使用 text=True、check=False，手动检查返回码。

- [ ] **Step 4: 运行测试确认通过**

Run: `pytest tests/test_s0.py -v`
Expected: PASS。

- [ ] **Step 5: 提交**

```bash
git add src/skimmer/dxf_read.py src/skimmer/s0_inspect.py tests/test_s0.py
git commit -m "feat: add S0 inspect and gate"
```

### Task 5：S1 粗过滤

**Files:**
- Modify: `src/skimmer/dxf_read.py`（新增 load_dxf、quick_bbox）
- Create: `src/skimmer/s1_filter.py`
- Create: `tests/dxf_factory.py`
- Create: `tests/test_s1.py`

**Interfaces:**
- Consumes: `SkimmerError`。
- Produces: `load_dxf(dxf_path: str) -> ezdxf.document.Drawing`（失败抛 SkimmerError("E1", "s1", ...)）。
- Produces: `quick_bbox(e) -> tuple[float, float, float, float] | None`（返回 minx、miny、maxx、maxy；未知类型返回 None，调用方保留该实体）。
- Produces: `FILTER_BLOCK_PREFIXES = ("$LinePat$",)`、`@dataclass Removed {handle: str, reason: str}`（reason 取 pattern_block、out_of_bbox、dead_layer）、`@dataclass FilterResult {kept_handles: list[str], removed: list[Removed]}`（方法 to_log() -> dict）。
- Produces: `filter_doc(doc, keep_bbox: tuple[float, float, float, float], dead_layers: set[str]) -> FilterResult`（原地删除噪声实体并返回结果）与 `check_s1_gate(s0_report: dict, doc) -> None`（核查门窗块及墙层实体零删除，不通过抛 SkimmerError("E2", "s1", ...)）。
- Produces: `tests/dxf_factory.py` 首个构造器 `make_doc_with_spline() -> ezdxf.document.Drawing`。

- [ ] **Step 1: 编写失败测试**

```python
FILTER_BBOX = (-4000.0, -5000.0, 106200.0, 10200.0)
DEAD = {"建-文字", "N-提建筑", "VPIPE-消防", "EQUIP_灭火器", "S-钢_柱间支撑"}

def test_ground_filter_counts():
    doc = load_dxf("inputs/功能辅房/功能车间-地面.dxf")
    r = filter_doc(doc, FILTER_BBOX, DEAD)
    by_reason = Counter(x.reason for x in r.removed)
    assert by_reason["pattern_block"] == 6291
    assert by_reason["out_of_bbox"] == 35
    assert count_refs(doc, ("$DorLib2D$", "$WINLIB2D$")) == 25
    assert count_layer(doc, "AA-WALL") == 124
    assert count_layer(doc, "AA-AXIS") > 0

def test_kept_inside_bbox():
    doc = load_dxf("inputs/功能辅房/功能车间-地面.dxf")
    filter_doc(doc, FILTER_BBOX, DEAD)
    for e in doc.modelspace():
        b = quick_bbox(e)
        if b is not None:
            assert inside(b, FILTER_BBOX)

def test_unknown_bbox_kept():
    doc = make_doc_with_spline()  # tests/dxf_factory.py 构造
    r = filter_doc(doc, FILTER_BBOX, set())
    assert r.removed == []
```

- [ ] **Step 2: 运行测试确认失败**

Run: `pytest tests/test_s1.py -v`
Expected: FAIL，模块不存在。

- [ ] **Step 3: 扩展 `dxf_read.py` 并实现 `s1_filter.py` 与 `tests/dxf_factory.py`**

`quick_bbox` 覆盖 LINE、LWPOLYLINE、INSERT、TEXT、CIRCLE、HATCH（`HATCH` 读取 `paths` 边界顶点/边端点包围盒，不可用 `seeds`，因为图纸中建筑内 `HATCH.seeds` 位于 `(-281996, 86235)` 等远处坐标）。未知类型返回 None。`FILTER_BBOX` `y_min=-5000.0` 确保保留 `_AXISO`（`y=-4089.5`）、`AA-AXIS` 延伸线及 `-0.150` 标高。`check_s1_gate` 对照 S0 体检报告确认门窗块和墙层实体零删除。测试辅助函数 `count_refs`、`count_layer`、`inside` 置于 `tests/conftest.py` 或测试文件内。

- [ ] **Step 4: 运行测试确认通过**

Run: `pytest tests/test_s1.py -v`
Expected: PASS。

- [ ] **Step 5: 提交**

```bash
git add src/skimmer/dxf_read.py src/skimmer/s1_filter.py tests/dxf_factory.py tests/test_s1.py
git commit -m "feat: add S1 filter rules"
```

### Task 6：S2 锚点提取

**Files:**
- Create: `src/skimmer/s2_anchors.py`
- Modify: `tests/dxf_factory.py`（新增标高文本构造器）
- Create: `tests/test_s2.py`

**Interfaces:**
- Produces: `tests/dxf_factory.py` 新增 `make_doc_with_texts(texts: list[str]) -> ezdxf.document.Drawing`。
- Produces: `extract_axes(doc) -> list[dict]`（每项含 name、p0、p1；来源为 _AXISO 块引用属性与图层 AA-AXIS、AD-AXIS-AXIS 的直线）。
- Produces: `extract_levels(doc) -> list[dict]`（每项含 name、elevation、notes_desc；文本先将 %%P 归一为 ±，再匹配 ^[±+-]?[0-9]+\.[0-9]{3}$；elevation 为数值乘 1000）。
- Produces: `verify_level_symbols(doc, levels: list[dict], tol: float = TOL_LINEAR) -> list[dict]`（校验 `AA-DIM_SYMB` 标高倒三角尖点与标高文字的一致性；偏差超 `tol` 记录至告警清单）。
- Produces: `detect_missing_axes(found: list[str], expected: list[str]) -> list[str]`。
- Produces: `merge_levels(per_file: dict[str, list[dict]]) -> list[dict]`（按 name 去重；同名不同高程抛 SkimmerError("E4", "s2", ...)）。

- [ ] **Step 1: 编写失败测试**

```python
def test_ground_axes():
    names = [a["name"] for a in extract_axes(load_dxf("inputs/功能辅房/功能车间-地面.dxf"))]
    assert {"1", "3", "18", "A", "B", "C"} <= set(names)
    assert detect_missing_axes(names, [str(i) for i in range(1, 19)] + ["A", "B", "C"]) == ["2", "17"]

def test_level_normalize():
    doc = make_doc_with_texts(["%%P0.000", "-0.150", "5.300"])
    lv = {x["name"]: x["elevation"] for x in extract_levels(doc)}
    assert lv == {"±0.000": 0.0, "-0.150": -150.0, "5.300": 5300.0}

def test_merge_conflict_e4():
    with pytest.raises(SkimmerError) as e:
        merge_levels({"a": [{"name": "5.300", "elevation": 5300.0}], "b": [{"name": "5.300", "elevation": 5400.0}]})
    assert e.value.kind == "E4"
```

- [ ] **Step 2: 运行测试确认失败**

Run: `pytest tests/test_s2.py -v`
Expected: FAIL，模块不存在。

- [ ] **Step 3: 实现 `s2_anchors.py`**

轴号取 `_AXISO` 引用属性值；轴线按最近邻挂接轴号。对于标高符号，利用 `verify_level_symbols` 校验倒三角符号尖点（平面图记录相对参照或立面图直接比对 Y 坐标与高程）与文字一致（容差 1 毫米），并将说明文字输出至 `notes.levels.json`。

- [ ] **Step 4: 运行测试确认通过**

Run: `pytest tests/test_s2.py -v`
Expected: PASS。

- [ ] **Step 5: 提交**

```bash
git add src/skimmer/s2_anchors.py tests/dxf_factory.py tests/test_s2.py
git commit -m "feat: add S2 anchors axes levels"
```

### Task 7：S3 墙体配对

**Files:**
- Create: `src/skimmer/s3_walls.py`
- Create: `tests/test_s3_walls.py`

**Interfaces:**
- Produces: `WALL_LAYERS = ("AA-WALL", "建-墙-轻质墙", "建-平-墙")`、`@dataclass WallDraft {wid: str, kind: str, centerline: list[tuple[float, float]], thickness: float}`。
- Produces: `extract_wall_drafts(doc) -> list[WallDraft]`（`AA-WALL` 与 `建-墙-轻质墙` 提取直线并做双线配对；`建-平-墙` 提取闭合矩形 `LWPOLYLINE` 转为中心线与厚度；`thickness >= 300` 归类为 `exterior`，其余暂归 `interior` 待外围封闭性校验修正）。
- Produces: `pair_wall_lines(segments: list[tuple[tuple[float, float], tuple[float, float]]]) -> list[WallDraft]`（平行邻近配对，容差 TOL_LINEAR；配对距离取候选最短且不超过 600 毫米；过滤墙端封口短线并保持交接/门洞处中心线连续）。
- Produces: `check_exterior_closure(walls: list[WallDraft]) -> list[dict]`（返回缺口列表，每项含 at、size；空列表表示闭合）。

- [ ] **Step 1: 编写失败测试**

```python
def test_pair_basic():
    segs = [((0, 9000), (10000, 9000)), ((0, 9300), (10000, 9300))]
    [w] = pair_wall_lines(segs)
    assert w.centerline == [(0, 9150.0), (10000, 9150.0)] and w.thickness == 300.0

def test_no_cross_corridor_pair():
    segs = [((0, 0), (10000, 0)), ((0, 300), (10000, 300)),
            ((0, 3000), (10000, 3000)), ((0, 3300), (10000, 3300))]
    walls = pair_wall_lines(segs)
    assert len(walls) == 2 and all(w.thickness == 300.0 for w in walls)

def test_ground_thickness_and_closure():
    walls = walls_from_ground_fixture()
    assert {w.thickness for w in walls} <= {100.0, 200.0, 300.0}
    gaps = check_exterior_closure([w for w in walls if w.thickness == 300.0])
    assert gaps == [{"at": [7500.0, -150.0], "size": 7651.47}]  # 西南幕墙段为设计开敞
    bridged = [g for w in walls if w.thickness == 300.0 for g in w.bridged_gaps]
    assert bridged == [{"at": 86250.0, "size": 7500.0}]  # 南墙 MQ 幕墙洞口，墙体跨越
```

- [ ] **Step 2: 运行测试确认失败**

Run: `pytest tests/test_s3_walls.py -v`
Expected: FAIL，模块不存在。

- [ ] **Step 3: 实现 `s3_walls.py`**

配对前按角度分桶（0/90/180/270 度，容差 0.5 度）。中心线取双线中线。

- [ ] **Step 4: 运行测试确认通过**

Run: `pytest tests/test_s3_walls.py -v`
Expected: PASS。

- [ ] **Step 5: 提交**

```bash
git add src/skimmer/s3_walls.py tests/test_s3_walls.py
git commit -m "feat: add S3 wall pairing"
```

### Task 8：S3 洞口楼板与文字登记

**Files:**
- Create: `src/skimmer/s3_openings.py`
- Create: `src/skimmer/s3_slabs.py`
- Modify: `tests/dxf_factory.py`（新增门窗块构造器 `make_win_ref(xscale: float, yscale: float, designation: str = "") -> ezdxf.entities.Insert`）
- Create: `tests/test_s3_plan.py`

**Interfaces:**
- Consumes: `WallDraft`、`render_notes` 的 data 形状。
- Produces: `DOOR_BLOCK_PREFIX = "$DorLib2D$"`、`WIN_BLOCK_PREFIX = "$WINLIB2D$"`、`IGNORED_OPENING_LAYERS = ("AA-洁具及厨具",)`、`DESIGNATION_RE = ^[A-Z]{1,4}\d{1,4}$`。
- Produces: `@dataclass OpeningDraft {oid: str, kind: str, host_wall: str | None, position: tuple[float, float], rotation_deg: float, width: float, wall_thickness: float | None, designation: str}`（S3 分配 id：窗 `WIN-###`、门 `DOR-###`、预留洞 `HOL-###`，按文件顺序编号；`wall_thickness` 与 `rotation_deg` 仅用于 S3 内部配对校验，不输出到最终 `lod300.json`）。
- Produces: `read_opening_block(ref: ezdxf.entities.Insert) -> OpeningDraft`（position 取插入点；`width` 取 `abs(xscale)`；仅窗块 `$WINLIB2D$` 取 `wall_thickness = abs(yscale)`，门块 `$DorLib2D$` 因等比缩放令 `wall_thickness = None`；`designation` 读取顺序为块属性、1500 毫米内最近匹配文本、空字符串）。
- Produces: `extract_block_openings(doc) -> list[OpeningDraft]`（过滤 `IGNORED_OPENING_LAYERS` 下的卫生间隔断门；无编号建筑门窗生成兜底短码如 `D-AUTO-###` 并标明待核查，防止 S5 漏登记）。
- Produces: `bind_openings_to_walls(openings: list[OpeningDraft], walls: list[WallDraft], max_dist: float = 300.0) -> list[OpeningDraft]`（将 `position` 投影至 `max_dist` 内最近宿主墙中心线并填写 `host_wall`；超出距离置 `host_wall=None`）。
- Produces: `find_scattered_openings(doc) -> list[OpeningDraft]`（读取 `AA-WINDOW` 图层上的 `LINE` 与 2 点 `LWPOLYLINE`，对平行双线按间距 `<= 300` 去重合并为中心线中点与单洞口，按长度匹配门 `1800.0 ± 1` 与幕墙/大窗 `7400.0..7900.0`）。
- Produces: `find_reserved_holes(doc) -> list[OpeningDraft]`（`建-洞口` 层 150×400 闭合矩形；300 毫米内绑定最近墙否则 `None`；height 取长边 400，标记 assumed，写入 QA）。
- Produces: `ROOF_LAYER = "建-屋面"`、`extract_rings(doc, layer: str) -> list[list[tuple[float, float]]]`（判定 `e.closed` 或首尾点距离 `<= TOL_LINEAR` 且面积 `> 1` 平方毫米，跳过退化环，对 `功能车间-屋面.dxf` 提取 5 条非退化环）、`select_outer_rings(rings) -> list[list[tuple[float, float]]]`（过滤被更大环包含的内圈，保留独立屋面外环并做逆时针 CCW 归一化）。
- Produces: `inset_ring(ring, distance: float) -> list[tuple[float, float]]`（使用 `ezdxf.math.offset_vertices_2d`，内缩一侧取包含原形心的结果，并保持逆时针方向）。
- Produces: `build_ground_slab(exterior_ring, thickness: float, top_z: float) -> dict`（边界为外墙环内缩 `thickness/2` 并保证逆时针；分区只写入 notes，不拆分几何）。
- Produces: `extract_notes_text(doc, openings: list[OpeningDraft], walls: list[WallDraft], slabs: list[dict]) -> dict`（提取房间表、墙体材料表、分区说明表与门窗编号/开启方式，产出 `notes.text.json` 供 S5 调用 `render_notes`）。

- [ ] **Step 1: 编写失败测试**

```python
def test_block_read_dimensions():
    w = read_opening_block(make_win_ref(xscale=1300.0, yscale=-300.0))
    assert (w.width, w.wall_thickness) == (1300.0, 300.0)
    d = read_opening_block(make_dor_ref(xscale=2400.0, yscale=-2400.0))
    assert d.width == 2400.0 and d.wall_thickness is None

def test_real_c1313_width():
    ds = openings_from_ground()
    c = [d for d in ds if d.designation == "C1313"]
    assert c and all(d.width == 1300.0 for d in c)

def test_counts_ground():
    ds = extract_block_openings(ground_doc())
    assert len([d for d in ds if d.kind == "door"]) == 10   # 排除 AA-洁具及厨具 7 个隔断门
    assert len([d for d in ds if d.kind == "window"]) == 8

def test_scattered_and_reserved():
    assert len(find_scattered_openings(ground_doc())) == 3  # MD1824, MQ1, MQ2 去重后各 1 个
    assert len(find_reserved_holes(ground_doc())) == 3

def test_roof_rings_and_outer_ccw():
    rings = extract_rings(load_dxf("inputs/功能辅房/功能车间-屋面.dxf"), "建-屋面")
    assert len(rings) == 5  # 含未置 closed 标志但首尾闭合的中间屋面环；退化环已跳过
    outers = select_outer_rings(rings)
    assert len(outers) == 3 and all(signed_area(r) > 0 for r in outers)

def test_inset_rect():
    assert inset_ring([(0,0),(10000,0),(10000,9000),(0,9000)], 150.0) == [(150.0,150.0),(9850.0,150.0),(9850.0,8850.0),(150.0,8850.0)]
```

- [ ] **Step 2: 运行测试确认失败**

Run: `pytest tests/test_s3_plan.py -v`
Expected: FAIL，模块不存在。

- [ ] **Step 3: 实现 `s3_openings.py` 与 `s3_slabs.py`**

门窗 kind 按块名前缀判定。散线洞口经平行双线配对去重后按长度判定：1800 为门，幕墙跨度（`7400..7900`）归为窗并在 notes 注明幕墙编号 `MQ1`/`MQ2`。`dxf_factory.py` 同步补齐 `make_dor_ref`。

- [ ] **Step 4: 运行测试确认通过**

Run: `pytest tests/test_s3_plan.py -v`
Expected: PASS。

- [ ] **Step 5: 提交**

```bash
git add src/skimmer/s3_openings.py src/skimmer/s3_slabs.py tests/dxf_factory.py tests/test_s3_plan.py
git commit -m "feat: add S3 openings slabs notes-text"
```

### Task 9：S4 高度挂接

**Files:**
- Create: `src/skimmer/s4_heights.py`
- Create: `tests/test_s4.py`

**Interfaces:**
- Produces: `compute_axis_span(front_axes: list[dict], rear_axes: list[dict]) -> float`（根据正/后立面对应轴号 x 之和求镜像常量 `x_front + x_rear`；无立面轴网输入时回退 `DEFAULT_AXIS_SPAN = 105000.0`）。
- Produces: `map_elevation_x(x: float, role: str, span: float = 105000.0) -> float`（role 为 rear 返回 `span - x`，为 front 返回 `x`，其他抛 `SkimmerError("E2", "s4", ...)`）。
- Produces: `parse_designation(code: str) -> tuple[float, float] | None`（匹配 `^[A-Z]{1,4}(\d{2})(\d{2})$` 时返回 `(宽, 高)`，前两位乘 100、后两位乘 100；不匹配返回 `None`）。
- Produces: `attach_heights(plan: dict, anchors: dict, elev: dict, on_conflict: str = "stop") -> dict`（返回含 `walls`、`openings`、`slabs`、`parapet_walls`、`levels`、`conflicts` 的字典；`on_conflict` 取 `stop`、`rear`、`gable`）。
- Produces: `extract_v_chain(dxf_path: str) -> list[float]`（按竖向尺寸类型及立面左右外侧坐标筛选主层高 `DIMENSION` 的 `measurement` 序列，与局部洞口尺寸链分离）。
- 高程规则：外墙 base `−150`、top `5300`；女儿墙由屋面外圈生成，厚 `300`，base `5300`、top `6000`；内墙 base `0`、top `5300` 并标记 `assumed=True`；屋面板 `top_z = 5300`（并补齐地面板 `top_z = 0`）；同时从立面/山墙抽取 `5.300`/`6.000` 等标高并入输出 `levels`（经 `merge_levels` 校验冲突）。山墙只做验证（宽度与屋面外圈宽度差超 5 毫米则记入 `conflicts`）。洞口高度优先级：后立面标准（窗台 1100）与 `parse_designation`（宽度与 `width` 差超 1 毫米抛 `E3`）；位置匹配立面尺寸延后实现；默认兜底并标记 `assumed`。`5.300`/`5.400` 冲突默认抛 `E4`，`on_conflict` 决定取值。

- [ ] **Step 1: 编写失败测试**

```python
def test_mirror_axis11():
    assert map_elevation_x(42300.0, "rear") == 62700.0
    assert map_elevation_x(62700.0, "front") == 62700.0

def test_parse_designation():
    assert parse_designation("C1313") == (1300.0, 1300.0)
    assert parse_designation("M1524") == (1500.0, 2400.0)
    assert parse_designation("MQ1") is None

def test_conflict_e4_and_accept():
    with pytest.raises(SkimmerError) as e:
        attach_heights(plan_fx(), anchors_fx(), elev_conflict_fx(), "stop")
    assert e.value.kind == "E4" and "5300" in e.value.message and "5400" in e.value.message
    ok = attach_heights(plan_fx(), anchors_fx(), elev_conflict_fx(), "rear")
    assert ok["conflicts"][0]["resolved_as"] == 5300.0

def test_rear_chain_values():
    chain = extract_v_chain("inputs/功能辅房/功能车间-后立面图.dxf")
    assert {150.0, 5300.0, 700.0, 6150.0} <= set(chain)
```

- [ ] **Step 2: 运行测试确认失败**

Run: `pytest tests/test_s4.py -v`
Expected: FAIL，模块不存在。

- [ ] **Step 3: 实现 `s4_heights.py`**

V 向尺寸链读取 DIMENSION 实体的 measurement。立面轴号映射先对轴，再取高度。

- [ ] **Step 4: 运行测试确认通过**

Run: `pytest tests/test_s4.py -v`
Expected: PASS。

- [ ] **Step 5: 提交**

```bash
git add src/skimmer/s4_heights.py tests/test_s4.py
git commit -m "feat: add S4 heights mapping"
```

### Task 10：S5 装配与命令行

**Files:**
- Create: `src/skimmer/s5_assemble.py`
- Create: `src/skimmer/cli.py`
- Create: `tests/test_s5_cli.py`

**Interfaces:**
- Consumes: `validate_file`、`check_coverage`、`render_notes`、`merge_levels`、各阶段函数。
- Produces: `assemble(anchors: dict, plan: dict, heights: dict, notes_data: dict, meta: dict) -> tuple[dict, str]`（返回 `lod` 字典与 `notes` md 文本；合并 `anchors["levels"]` 与 `heights["levels"]`，回填 `heights["slabs"]` 的 `top_z`，清理 S3 内部字段如 `wall_thickness`/`rotation_deg`，按全部几何及轴网计算 `meta["extent_2d"]`；校验失败抛 `SkimmerError("E3", "s5", ...)`；编号覆盖缺失抛 `SkimmerError("E5", "s5", ...)`）。输入形状：`anchors` 含 `axes`、`levels`；`plan` 含 `walls`、`openings`、`slabs`；`heights` 含 `walls`、`openings`、`slabs`、`parapet_walls`、`levels`、`conflicts`；`notes_data` 键为 `project`、`defaults`、`openings`、`rooms`、`walls`、`levels`、`zones`，与 `render_notes` 入参一致。
- Produces: `main(argv: list[str]) -> int`。命令为 `python -m skimmer.cli run --stage {s0|s1|s2|s3|s4|s5|s6}`。阶段 I/O 契约：s0 输入 DXF，输出 `<name>.inspect.json`；s1 输入 DXF，参数 `--bbox "x0,y0,x1,y1"` 与 `--dead-layers` 逗号表（及可选 `--s0-report` 核查零删除门禁），输出 `<name>.filtered.dxf` 与 `<name>.filter-log.json`；s2 输入地面 filtered 图，参数 `--expected-axes` 逗号表，输出 `anchors.json` 与 `notes.levels.json`；s3 输入地面与屋面 filtered 图，输出 `plan.json` 与 `notes.text.json`；s4 输入 `plan`、`anchors` 与 `--elev role:path` 逗号表，参数 `--on-conflict`，输出 `heights.json` 与 `xcheck.json`；s5 输入 `anchors`、`plan`、`heights`、`notes` 片段与 `--project`，输出 `lod300.json` 与 `lod300-notes.md`；s6 输入 `lod300.json` 与 DXF，输出 `outputs/qa/overlay.png`、`qa-overlay.dxf`、`checklist.json`。

- [ ] **Step 1: 编写失败测试**

```python
def test_assemble_ok_and_e5(tmp_path):
    lod, md = assemble(A_FX, P_FX, H_FX, N_FX, META_FX)
    assert validate_file(lod).ok
    bad_notes = {**N_FX, "openings": []}
    with pytest.raises(SkimmerError) as e:
        assemble(A_FX, P_FX, H_FX, bad_notes, META_FX)
    assert e.value.kind == "E5"

def test_full_pipeline_functional():
    assert run_cli_s0_to_s5() == 0  # 对 inputs/功能辅房 6 张图执行 s0 至 s5
    lod = read_json("outputs/lod300.json")
    assert validate_file(lod).ok
    tables = parse_tables(open("outputs/lod300-notes.md").read())
    assert check_coverage([o["id"] for o in lod["openings"]], tables) == []
```

- [ ] **Step 2: 运行测试确认失败**

Run: `pytest tests/test_s5_cli.py -v`
Expected: FAIL，模块不存在。

- [ ] **Step 3: 实现 `s5_assemble.py` 与 `cli.py`**

argparse 子命令按阶段分发。parapet_walls 合并入 walls。defaults 写入 lod。

- [ ] **Step 4: 运行测试确认通过**

Run: `pytest tests/test_s5_cli.py -v`
Expected: PASS。

- [ ] **Step 5: 提交**

```bash
git add src/skimmer/s5_assemble.py src/skimmer/cli.py tests/test_s5_cli.py
git commit -m "feat: add S5 assemble and CLI"
```

### Task 11：S6 质量确认产物

**Files:**
- Create: `src/skimmer/s6_qa.py`
- Create: `tests/test_s6.py`

**Interfaces:**
- Consumes: CLI s6 契约。
- Produces: `render_preview(dxf_path: str, out_png: str) -> None`（执行 ["cadcraft-cli", "convert", dxf_path, out_png]；失败抛 SkimmerError("E1", "s6", ...)）。
- Produces: `write_overlay_dxf(lod: dict, out_dxf: str) -> None`（中心线写入 QA-WALL 层，洞口框按所属 `host_wall` 中心线切向旋转并用单个闭合 `LWPOLYLINE` 写入 QA-OPENING 层——`host_wall` 为空时默认水平，板环写入 QA-SLAB 层）。
- Produces: `build_checklist(lod: dict, qa_items: list[str]) -> dict`（返回含 assumed、unlinked、conflicts_resolved 的字典）。

- [ ] **Step 1: 编写失败测试**

```python
def test_qa_artifacts(tmp_path):
    lod = read_json("outputs/lod300.json")
    png, dxf = str(tmp_path / "p.png"), str(tmp_path / "o.dxf")
    render_preview("inputs/功能辅房/功能车间-地面.dxf", png)
    write_overlay_dxf(lod, dxf)
    assert os.path.getsize(png) > 0
    doc = load_dxf(dxf)
    assert count_layer(doc, "QA-WALL") == len(lod["walls"])
    assert count_layer(doc, "QA-OPENING") == len(lod["openings"])
    assert count_layer(doc, "QA-SLAB") == len(lod["slabs"])
    cl = build_checklist(lod, validate_file(lod).qa_items)
    assert set(cl["assumed"]) >= {w["id"] for w in lod["walls"] if w.get("assumed")}
```

- [ ] **Step 2: 运行测试确认失败**

Run: `pytest tests/test_s6.py -v`
Expected: FAIL，模块不存在。

- [ ] **Step 3: 实现 `s6_qa.py`**

叠加 DXF 使用 ezdxf 新建 R2018 文档。人工签字动作不进入代码。

- [ ] **Step 4: 运行测试确认通过**

Run: `pytest tests/ -v`
Expected: PASS。

- [ ] **Step 5: 提交**

```bash
git add src/skimmer/s6_qa.py tests/test_s6.py
git commit -m "feat: add S6 QA artifacts"
```
