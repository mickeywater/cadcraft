#!/usr/bin/env python3
"""Phase 3 违规 spec 生成器（中间脚本，放 .tmp/）。每个用例单故障，且结构合法（P0 须过）。"""
import copy
import yaml

SRC = ".agents/plugins/arch-drafter/benchmarks/workshop-annex/building-spec.yaml"
base = yaml.safe_load(open(SRC))


def save(name, fn):
    d = copy.deepcopy(base)
    fn(d)
    p = f".tmp/v-{name}.yaml"
    yaml.safe_dump(d, open(p, "w"), allow_unicode=True, sort_keys=False)
    print(p)


def swap12(d):  # V-B1：3/4 轴坐标对调 → 非递增
    ax = d["axes_structure"]["numbered_axes"]
    ax[1]["position_mm"], ax[2]["position_mm"] = ax[2]["position_mm"], ax[1]["position_mm"]


def dupid(d):  # V-B3：轴4改名3 → 重号（连带B8悬空，记录写明）
    d["axes_structure"]["numbered_axes"][2]["id"] = "3"


def delout(d):  # V-B4：删室外地坪
    d["elevations"]["levels"] = [lv for lv in d["elevations"]["levels"] if lv["key"] != "outdoor_ground"]


def indoorlow(d):  # V-B5：室内改-0.2 → ≤室外
    for lv in d["elevations"]["levels"]:
        if lv["key"] == "indoor_floor":
            lv["value_m"] = -0.2


def mmwasm(d):  # V-B6：檐口改5300 → mm误作m
    for lv in d["elevations"]["levels"]:
        if lv["key"] == "eaves_front":
            lv["value_m"] = 5300


def far18(d):  # V-B7：18轴改200000 → 跨超限
    d["axes_structure"]["numbered_axes"][-1]["position_mm"] = 200000


def room99(d):  # V-B8：房间包络改99轴
    d["zones_envelope"]["rooms"][0]["bounds"]["to_numbered_axis"] = "99"


def slopemix(d):  # V-B9：首个5%改横三角
    for sl in d["roof_drainage"]["slopes"]:
        if sl["value_percent"] == 5:
            sl["triangle_orientation"] = "horizontal"
            break


def slope50(d):  # V-B10：首个坡度改50
    d["roof_drainage"]["slopes"][0]["value_percent"] = 50


def doorneg(d):  # V-B11a：门宽改-1000
    d["openings"]["doors"][0]["width_mm"] = -1000


def doorbig(d):  # V-B11b：门宽改5000
    d["openings"]["doors"][0]["width_mm"] = 5000


def doorout(d):  # V-B12：门洞x改-5000 → 越界
    d["openings"]["doors"][0]["instances"][0]["at"] = [-5000, 0]


def fixzero(d):  # V-B14：洁具缩放改0
    d["equipment_annotations"]["plumbing_fixtures"][0]["scale"] = [0, -600]


def door800(d):  # V-C1：门宽800 → B11过、C1fixture(900)拦截
    d["openings"]["doors"][0]["width_mm"] = 800


save("b1", swap12)
save("b3", dupid)
save("b4", delout)
save("b5", indoorlow)
save("b6", mmwasm)
save("b7", far18)
save("b8", room99)
save("b9", slopemix)
save("b10", slope50)
save("b11a", doorneg)
save("b11b", doorbig)
save("b12", doorout)
save("b14", fixzero)
save("c1", door800)
print("done")
