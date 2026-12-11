#!/usr/bin/env python3
"""arch-grill building-spec 结构校验器（R1-R6 + R5b/R5c + R9/R10），随 skill 进版本（E1）。

用法：python3 .agents/plugins/arch-drafter/skills/arch-grill/validate_spec.py <building-spec.yaml>
退出码：0=PASS，1=FAIL。warning（R5c/R9/R1-compat）只告警不判 FAIL。
注：YAML parse 后尾零丢失（如 5.300 -> 5.3），unit 精度检查的是"精度上限"
（m 不超过 3 位小数，mm/% 不超过 1 位），与 prompt-schema 口径一致。
兼容：spec_version "0.4.0" 旧 spec 放行（WARN，建议升级），内容后向兼容（P2）。
"""
import sys
from decimal import Decimal
from pathlib import Path

import yaml

SKILL_DIR = Path(__file__).resolve().parent
SCHEMA_PATH = SKILL_DIR / "../../assets/prompt-schema.yaml"
MAPPING_PATH = SKILL_DIR / "../../assets/mapping-schema.json"
import json as _json

UNIT_PRECISION = {"m": 3, "mm": 1, "percent": 1}
WALL_SENTINELS = {"INTERIOR", "FACADE"}  # E7：隔墙/室内洞口，立面特有
errors = []
warnings = []
checked = {"fields": 0, "lists": 0}

BOOL = bool  # isinstance 显式区分


def err(path, msg):
    errors.append(f"{path}: {msg}")


def warn(path, msg):
    warnings.append(f"{path}: {msg}")


def check_decimal_places(path, value, unit):
    prec = UNIT_PRECISION[unit]
    d = Decimal(str(value))
    places = max(0, -d.as_tuple().exponent)
    if places > prec:
        err(path, f"unit {unit} 精度超限：{value} 有 {places} 位小数，上限 {prec}")


def check_value(node_def, value, path):
    """按单个字段定义校验值（含 R2/R3/R4）。node_def: {type,required?,...}"""
    checked["fields"] += 1
    t = node_def.get("type")
    req = node_def.get("required", False)
    if value is None:
        if req:
            err(path, "必填字段为 null（R2）")
        return
    if t == "string":
        if not isinstance(value, str):
            err(path, f"须为 string，实为 {type(value).__name__}（R3）")
    elif t == "number":
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            err(path, f"须为 number，实为 {type(value).__name__}（R3）")
        elif node_def.get("unit"):
            check_decimal_places(path, value, node_def["unit"])
    elif t == "integer":
        if isinstance(value, bool) or not isinstance(value, int):
            err(path, f"须为 integer，实为 {type(value).__name__}（R3）")
        elif node_def.get("unit"):
            check_decimal_places(path, value, node_def["unit"])
    elif t == "boolean":
        if not isinstance(value, bool):
            err(path, f"须为 boolean，实为 {type(value).__name__}（R3）")
    elif t == "enum":
        if value not in node_def.get("enum", []):
            err(path, f"枚举值 {value!r} 不在 {node_def.get('enum')} 内（R3）")
    elif t == "list":
        if not isinstance(value, list):
            err(path, f"须为 list，实为 {type(value).__name__}（R3）")
            return
        checked["lists"] += 1
        item_def = node_def.get("items", {})
        for i, item in enumerate(value):
            check_value(item_def, item, f"{path}[{i}]")
    elif t == "map":
        if not isinstance(value, dict):
            err(path, f"须为 map，实为 {type(value).__name__}（R3）")
            return
        check_map(node_def.get("fields", {}), value, path)
    else:
        err(path, f"schema 定义无 type（schema 自身错误）：{node_def!r}")


def check_map(fields_def, inst_map, path):
    for key, sub_def in fields_def.items():
        sub_path = f"{path}.{key}" if path else key
        if key not in inst_map:
            req = sub_def.get("required", False)
            if req:
                err(sub_path, "缺键（R2：必填缺失）")
            elif "default" not in sub_def:
                pass  # R2v2：无 default 键的选填允许缺键（=无）
            elif sub_def["default"] is None:
                err(sub_path, "缺键（R2：default 显式 null 者须显式给值或 null）")
            # else：有非空 default，用默认通过
            continue
        check_value(sub_def, inst_map[key], sub_path)
    for key in inst_map:
        if key not in fields_def:
            err(f"{path}.{key}" if path else key, "未知键（R4）")


def main():
    spec_path = sys.argv[1]
    schema = yaml.safe_load(open(SCHEMA_PATH))
    spec = yaml.safe_load(open(spec_path))
    blocks = set(_json.load(open(MAPPING_PATH))["blocks"].keys())

    # ---- R1 顶层 ----
    if spec.get("schema") != "prompt-schema":
        err("schema", f"须为 'prompt-schema'，实为 {spec.get('schema')!r}（R1）")
    sv, cv = str(spec.get("spec_version")), str(schema["version"])
    if sv != cv:
        if sv == "0.4.0" and cv == "0.5.0":
            warn("spec_version", f"旧版 {sv!r} 兼容放行，建议升级至 {cv!r}（R1-compat，不判 FAIL）")
        else:
            err("spec_version", f"须为 {schema['version']!r}，实为 {spec.get('spec_version')!r}（R1）")
    domains = schema["domains"]
    for dname in domains:
        if dname not in spec:
            err(dname, "域缺失（R1）")
    for key in spec:
        if key not in ("schema", "spec_version") and key not in domains:
            err(key, "多余顶层键（R1）")

    # ---- R2/R3/R4 递归 ----
    for dname, ddef in domains.items():
        if dname in spec:
            if not isinstance(spec[dname], dict):
                err(dname, "域须为 map（R3）")
                continue
            check_map(ddef["fields"], spec[dname], dname)

    # ---- R5 引用完整性 ----
    try:
        level_keys = {lv["key"] for lv in spec["elevations"]["levels"]}
        for i, room in enumerate(spec["zones_envelope"]["rooms"]):
            fk = room.get("floor_level_key", "indoor_floor")
            if fk not in level_keys:
                err(f"zones_envelope.rooms[{i}].floor_level_key",
                    f"{fk!r} 未命中 elevations.levels[].key（R5）")
    except (KeyError, TypeError):
        pass
    try:
        wall_ids = {w["id"] for w in spec["zones_envelope"]["exterior_walls"]}
        for sec in ("doors", "windows"):
            for i, item in enumerate(spec["openings"].get(sec, []) or []):
                for j, inst in enumerate(item.get("instances", []) or []):
                    wr = inst.get("wall_ref", "")
                    if not wr:
                        err(f"openings.{sec}[{i}].instances[{j}].wall_ref",
                            "空串非法（E7：填外墙 id 或哨兵 INTERIOR/FACADE，R5）")
                    elif wr not in WALL_SENTINELS and wr not in wall_ids:
                        err(f"openings.{sec}[{i}].instances[{j}].wall_ref",
                            f"{wr!r} 未命中 exterior_walls[].id 且非哨兵（R5）")
    except (KeyError, TypeError):
        pass
    # block 值须命中 template.dxf 块定义（R5）：遍历实例中一切 block 字段；NONE 豁免（E5）
    def walk_blocks(node, path):
        if isinstance(node, dict):
            for k, v in node.items():
                if k == "block" and isinstance(v, str):
                    if v != "NONE" and v not in blocks:
                        err(path, f"block {v!r} 不在 template.dxf 块定义内（R5）")
                else:
                    walk_blocks(v, f"{path}.{k}")
        elif isinstance(node, list):
            for i, v in enumerate(node):
                walk_blocks(v, f"{path}[{i}]")
    walk_blocks(spec, "spec")

    # ---- R5b 百叶一致性（E5）：louver ⟺ NONE ⟺ paint_spec ----
    try:
        for i, item in enumerate(spec["openings"].get("windows", []) or []):
            is_louver = item.get("kind") == "louver"
            is_none = item.get("block") == "NONE"
            has_paint = bool(item.get("paint_spec"))
            if is_louver != is_none or is_louver != has_paint:
                err(f"openings.windows[{i}]",
                    f"R5b 不合：kind={item.get('kind')!r} block={item.get('block')!r} "
                    f"paint_spec={'有' if has_paint else '无'}（louver⟺NONE⟺paint_spec）")
    except (KeyError, TypeError):
        pass

    # ---- R5c 防火注记（E8）：非空非 REF 报 warning ----
    try:
        for i, room in enumerate(spec["zones_envelope"]["rooms"]):
            fn = room.get("fire_note", "")
            if fn and fn != "REF":
                warn(f"zones_envelope.rooms[{i}].fire_note",
                     f"{fn!r} 非 REF 引用，须在运行记录说明用户亲口指定的例外原文（R5c）")
    except (KeyError, TypeError):
        pass

    # ---- R6 门窗非空 ----
    try:
        doors = spec["openings"].get("doors", []) or []
        windows = spec["openings"].get("windows", []) or []
        waiver = (spec["openings"].get("r6_waiver") or "").strip()
        if not doors and not windows:
            if waiver:
                warn("openings", f"doors+windows 全空，已按用户豁免走 0 门窗设计（R6：{waiver}）")
            else:
                err("openings", "doors+windows 全空且无豁免记录（R6）")
    except (KeyError, TypeError):
        pass

    # ---- R9 多层/分区一致性（v0.5.0，WARN 为主；bounds 未命中 FAIL 交 review B8）----
    try:
        fl = spec["project"].get("floors", []) or []
        ids = [f.get("id", f.get("floor")) for f in fl]
        # floors 无 id 字段，用 floor 号唯一性
        fns = [f.get("floor") for f in fl]
        if len(fns) != len(set(fns)):
            warn("project.floors", f"floor 号重复：{fns}（R9）")
        nag = spec["project"].get("floors_above_ground")
        if fl and nag is not None and nag != len(fl):
            warn("project.floors", f"floors_above_ground={nag}≠len(floors)={len(fl)}（R9）")
        try:
            lvs = {lv["value_m"] for lv in spec["elevations"]["levels"]}
            for i, f in enumerate(fl):
                if f.get("elevation_m") not in lvs:
                    warn(f"project.floors[{i}].elevation_m",
                         f"{f.get('elevation_m')} 未命中 elevations.levels[].value_m（R9）")
        except (KeyError, TypeError):
            pass
        zids = [z.get("id") for z in spec["roof_drainage"].get("roof_zones", []) or []]
        if len(zids) != len(set(zids)):
            warn("roof_drainage.roof_zones", f"id 重复：{zids}（R9）")
    except (KeyError, TypeError):
        pass

    # ---- R10 坡度表达（v0.5.0）：triangle 缺 orientation 告警（FAIL 交 review B9），leader 带 orientation 告警忽略 ----
    try:
        for i, sl in enumerate(spec["roof_drainage"].get("slopes", []) or []):
            st = sl.get("style", "triangle")
            has_o = "triangle_orientation" in sl
            if st == "triangle" and not has_o:
                warn(f"roof_drainage.slopes[{i}]",
                     "style=triangle 但缺 triangle_orientation（R10，review B9 将 FAIL）")
            if st == "leader" and has_o:
                warn(f"roof_drainage.slopes[{i}]",
                     "style=leader 带 triangle_orientation 将被忽略（R10）")
    except (KeyError, TypeError):
        pass

    # ---- 报告 ----
    print(f"schema: prompt-schema v{schema['version']} | spec: {spec_path}")
    print(f"checked: {checked['fields']} fields, {checked['lists']} lists")
    for w in warnings:
        print(f"  ! WARNING: {w}")
    if warnings:
        print(f"warnings: {len(warnings)}（R5c/R9/R10/R1-compat，不判 FAIL）")
    if errors:
        print(f"RESULT: FAIL ({len(errors)} errors)")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("RESULT: PASS (R1-R6 + R5b + R9/R10 全过)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
