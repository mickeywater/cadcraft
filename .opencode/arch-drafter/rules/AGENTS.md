# arch-drafter 绘图铁律

适用：本插件三技能，以及任何在本仓库做建筑出图/审图的 agent。
本文件只收录"违者必返工"的铁律；画法细节见 skills/ 与 assets/（§6 索引）。

## 1 出图流水线（三技能顺序，不可跳步）

1. arch-grill：口头需求 → `building-spec.yaml`（须过 `validate_spec.py`）。
2. arch-draw：spec + `template.dxf` + mapping-schema → MCP 分层绘制 → `outputs/` 标准英文 DXF。
3. arch-review：画前审参数 / 画中画后审图面；判 `BLOCKED` 即停手修图，不硬画。

## 2 MCP 绘图硬约束

- 全流程经 CADCraft MCP/CLI 在 `template.dxf` 上执行（open → 绘制 → inspect → render → save）；严禁离线伪造 DXF。
- 6 图共用同一套 `template.dxf`；必须先算全楼统一坐标/标高锚点表再分层绘制（防 6 图漂移）。
- 24 标准英文图层（+ 0/Defpoints）：零杂层、零未归属实体；全部 ByLayer（唯一例外：雨水管 TG_Y 实体线型覆盖）。
- 毫米制；字高三档 525/750/1050（门窗编号 446.25）；标注样式按 `drawing_scale` 取族内对应项（`_TCH_ARCH&&50/100/150/200`，P3；默认当前 150）；正文样式 ZYWK。
- 高密度规律图元走批量编译器（`batch_draw.py`，P1）单次 `run` 执行，杜绝手算坐标。

## 3 边画边校

- 每画完一个核心层级组 + 终图各跑一次：`inspect_drawing` + `render` 目检 + 联动 arch-review。
- 任一 `FAIL`/`BLOCKED` 即停：修图复验通过后才画下一层。
- `library/` 无国标文件时优雅降级：跑内置基础制图校核 + 提示用户投放，不硬编条文。

## 4 证据与记录

- 实测优先：点位/间距/标高必须源自原图机查或用户亲口指定；标 `# calc` 的值必须可由公式重算（公式编号写入注释）。
- 拿不定的摆位一律标待定入运行记录：不编点位、不编条文、不脑补缺号、不反凑公式。
- 落盘后校验完整性再报完工。

## 5 红线

- `inputs/` 只读；验收盲测全程禁读 `inputs/`。
- 严禁逆向编造 `.pat` 图案数据：缺口走投放接口，找不到合法来源就挂卡。
- 一次性脚本只放 `.tmp/`；交付脚本随 skill 进版本；不加 build/test/lint 配置；不 merge、不 push。
- 同一错误连续 3 次即停，向调用方汇报。

## 6 索引

- `skills/arch-grill/SKILL.md`（需求访谈）·`skills/arch-draw/SKILL.md`（分层绘制）·`skills/arch-review/SKILL.md`（边画边校）
- `assets/mapping-schema.md`（图元语义与 MCP 画法手册）·`assets/prompt-schema.md`（输入契约与 Grill 话术）
- `assets/template.dxf`（统一底图模板）·`library/README.md`（国标投放指引）·`benchmarks/workshop-annex/`（验收基准）
