# RUNLOG：格式校验、发现实测与最小闭环记录（OpenAI/Codex 版）

- 日期：2026-12-11；分支：`openchamber/cadcraft-openai-skills`；基线：main HEAD `be3565d`
- 方式：源插件只读全量复制至 `.opencode/openai-skills/arch-drafter/`，
  只加封装层（各 SKILL.md 尾加接线说明节 + `agents/openai.yaml`），
  闭环脚本经新路径执行，只写 `.tmp/`
- 源文件数：291（旧镜像 FILEMAP 的 292 含 `skills/memory/improvement-tasks.md`，
  该文件已于 `be3565d` 删除，故本次基数 291）

## 1 格式实测与定版

本机样本：Codex CLI 0.172.0 自带 `~/.codex/skills/.system/skill-creator/`
（SKILL.md 规范 + `scripts/quick_validate.py` + `references/openai_yaml.md`）。
定版：`SKILL.md` frontmatter 必填 `name`/`description`、小写连字符命名、目录
`<name>/SKILL.md`；可选 `agents/openai.yaml` 放 UI 元数据；脚本/引用/资源
目录名不限定，必须在 SKILL.md 内显式引用。源三技能 frontmatter 已合规范，
原样保留。**但**：脚本留 SKILL.md 同目录（不进 `scripts/`）是对票面
「放入 references/assets/scripts」字面要求的偏差（理由与证据范围见
README「资源落位偏差」节）——`quick_validate.py` 只查 frontmatter、
`prompt-input` 不测脚本解析，脚本实际执行路径未经 Codex 会话实测。

发现探针（`codex debug prompt-input`，临时探针技能，测后即删）：

```text
$ CODEX_HOME=$PWD/.tmp/probe-codexhome codex debug prompt-input "hello"
grep 结果（三发现根全中）：
- probe-agents-skill: Probe agents skill (file: r4/probe-agents-skill/SKILL.md)
- probe-repo-skill: Probe repo codex skill (file: r0/probe-…)   （仓库 .codex/skills/）
- probe-skill: Probe skill for discovery test (file: r1/probe-skill/SKILL.md)  （$CODEX_HOME/skills/）
exit=0
```

结论：Codex 发现根为仓库 `.codex/skills/`、`.agents/skills/`、
`$CODEX_HOME/skills/`；`.opencode/openai-skills/` 不在发现根下，
故 canonical 落位此根 + symlink 安装（README 有命令）。

## 2 格式校验输出原文

```bash
$ for s in arch-grill arch-draw arch-review; do \
    python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
    .opencode/openai-skills/arch-drafter/skills/$s; done
Skill is valid!          # arch-grill
Skill is valid!          # arch-draw
Skill is valid!          # arch-review

$ diff -r .agents/plugins/arch-drafter .opencode/openai-skills/arch-drafter --brief
（节选：路径中段以 … 省略，行序与原文一致）
Only in …/skills/arch-draw: agents
Files …/skills/arch-draw/SKILL.md and … differ
Only in …/skills/arch-grill: agents
Files …/skills/arch-grill/SKILL.md and … differ
Only in …/skills/arch-review: agents
Files …/skills/arch-review/SKILL.md and … differ
（其余 288 文件无输出 = 字节一致；三 SKILL.md 差异经逐行核：仅尾部新增节）
```

## 3 发现实测输出原文（转换后真技能）

symlink 三技能至仓库 `.codex/skills/`（探针，测后只删本次三个 symlink，
目录非空不删；命令见 §7 第 3 步）：

```text
$ codex debug prompt-input "hello"   # exit=0
（节选：description 行尾截断，完整文本见各 SKILL.md frontmatter）
arch-draw: Draw building-spec.yaml on template.dxf via CADCraft MCP in layer order (anchor table firs…
arch-grill: Interview vague building requests into a validated building-spec.yaml via 3-round Grill (f…
arch-review: Review building-spec.yaml before drawing (Tier B base checks + Tier C code checks against …

$ opencode --standalone debug agents 2>/dev/null | python3 -c \
  "import json,sys; d=json.load(sys.stdin); ids=sorted(a['id'] for a in d); \
   print(ids); print('openai-garbage:', [i for i in ids if 'openai' in i])"
ids=[advisor, arch-drafter, build, compaction, explore, general, plan, summary, title, worker]
openai-garbage: []

$ opencode run --standalone --title skill-probe2 \
  "列出你可用 skills 的名字（只列名字，一行一个，不要调用任何 skill）。" \
  | grep -E "^(arch-|cadcraft)"     # skill 侧隔离实测（exit=0）
cadcraft                            # 仓库存量在列；arch-grill/draw/review 均不在列（68 行全量中无）
```

## 4 最小闭环：arch-review 流程 A 一次（只读）

任务：对新根内基准 spec 跑 P0 + 画前校对（脚本经新路径）。
完整输出全文附于 §4.2（原落 `.tmp/review-minloop.log`，不入库，故全文在此），关键原文：

```text
$ python3 .opencode/openai-skills/arch-drafter/skills/arch-grill/validate_spec.py \
    .opencode/openai-skills/arch-drafter/benchmarks/workshop-annex/building-spec.yaml
checked: 1628 fields, 286 lists
  ! WARNING: spec_version: 旧版 '0.4.0' 兼容放行，建议升级至 '0.5.0'（R1-compat，不判 FAIL）
RESULT: PASS (R1-R6 + R5b + R9/R10 全过)

$ python3 .opencode/openai-skills/arch-drafter/skills/arch-review/review_spec.py \
    .opencode/openai-skills/arch-drafter/benchmarks/workshop-annex/building-spec.yaml
[B1] PASS — 数字轴16条严格递增 … [B12] PASS … [B13] WARN — 法向9150≠墙中线9000（偏心安装未建模，不拦截）…
[C1] NEEDS-REVIEW — GB 50016 … [C2] NEEDS-REVIEW … [C4] NEEDS-REVIEW — GB 51245 …
[C5] NEEDS-REVIEW — GB 50345 … [C6] SKIP-待扩展 — 缺 windows[] 高度字段
RESULT: PASS        （exit=0）
```

Tier C 四项 NEEDS-REVIEW 为脚本状态机输出（library 6 槽 present、命中行
已附，脚本段全文见 §4.2）。按 arch-review SKILL §1/§3 规定，NEEDS-REVIEW
后必须人工比对并记 PASS(人工)/FAIL(人工)；补记如下，结论只到证据范围：

### 4.1 Tier C 人工条文比对补记（spec 实测值据基准 spec 本身）

spec 实测：`building_class=戊类`、`fire_rating=二级`、
`floors_above_ground=1`；门 M1024(1000mm×2)/NONE_1(1050×3)/M1524(1500×1)/
MLC2442(2400×2)/MLC2447(2400×2)，`r6_waiver` 空；外墙 W-S1/N1/W1/E1
保温均为岩棉板（hatch 间距 51.4）；坡度 5% 竖三角×9 + 0.5% 横三角×10，
雨水斗 6、溢流口 22。

- `C1 门宽 1000~2400mm vs GB 50016 第3.7.5条（GB50016-2014.md:L709：门的最小净宽度不宜小于0.90m）→ PASS(人工)`；
  同条 L716「首层外门最小净宽度不应小于1.20m」：M1024(1000)/NONE_1(1050)
  低于 1200，但 spec 明标二者全部 instances 的 `wall_ref: INTERIOR`
  （building-spec.yaml:332-340），非首层外门，该子条不适用 → 该子项
  `PASS(人工)`（依 wall_ref 字段；非转裁决）。
- `C2 戊类×二级×单层 vs GB 50016 第3.3.1条/表3.3.1（GB50016-2014.md:L411、L418、戊行L421：一、二级最多允许层数不限、单层面积不限）→ PASS(人工)`。
- `C4 岩棉板（四墙段同值）vs GB 51245 第4.3.4条第1项（GB51245-2017.md:L620：按功能选保温材料品种与构造层次）+ 材料表岩棉板（L1570-L1571）→ 材料品种 PASS(人工)`；
  厚度/层数 spec 无字段 → `SKIP-待扩展`（依 SKILL 表二 C4 注记）。
- `C5 坡度5%竖向 vs GB 50345 第4.3.1条（GB50345-2012.md:L490：结构找坡不应小于3%）→ PASS(人工)`；
  `横向0.5% vs 第4.2.12条（L485：金属檐沟天沟纵向坡度宜为0.5%）→ 数值吻合 PASS(人工)`；
  雨水斗数量需按汇水面积计算、spec 无此字段 → **转人工裁决**。

人工段总 verdict：无 FAIL(人工)、无 BLOCKED-污染；C5 雨水斗数量
1 项转人工裁决遗留（C1 首层外门子条依 `wall_ref: INTERIOR` 判不适用，
见上）。流程 A 总 verdict 维持脚本
`RESULT: PASS`（exit=0），依据为脚本段（§4.2 全文）+ 本人工段，
不作「全过」表述。B13 WARN（偏心安装未建模）按 SKILL 不拦截、入记录。

### 4.2 闭环脚本完整输出全文（.tmp/review-minloop.log 原文）

```text
$ python3 .opencode/openai-skills/arch-drafter/skills/arch-grill/validate_spec.py .opencode/openai-skills/arch-drafter/benchmarks/workshop-annex/building-spec.yaml
schema: prompt-schema v0.5.0 | spec: .opencode/openai-skills/arch-drafter/benchmarks/workshop-annex/building-spec.yaml
checked: 1628 fields, 286 lists
  ! WARNING: spec_version: 旧版 '0.4.0' 兼容放行，建议升级至 '0.5.0'（R1-compat，不判 FAIL）
warnings: 1（R5c/R9/R10/R1-compat，不判 FAIL）
RESULT: PASS (R1-R6 + R5b + R9/R10 全过)
exit=0

$ python3 .opencode/openai-skills/arch-drafter/skills/arch-review/review_spec.py .opencode/openai-skills/arch-drafter/benchmarks/workshop-annex/building-spec.yaml
=== §P0 validate_spec.py 输出全文 ===
schema: prompt-schema v0.5.0 | spec: .opencode/openai-skills/arch-drafter/benchmarks/workshop-annex/building-spec.yaml
checked: 1628 fields, 286 lists
  ! WARNING: spec_version: 旧版 '0.4.0' 兼容放行，建议升级至 '0.5.0'（R1-compat，不判 FAIL）
warnings: 1（R5c/R9/R10/R1-compat，不判 FAIL）
RESULT: PASS (R1-R6 + R5b + R9/R10 全过)
=== §P0 结束 ===
spec: .opencode/openai-skills/arch-drafter/benchmarks/workshop-annex/building-spec.yaml | library: /home/shuipeijun/.local/share/opencode/worktree/b2224bd503e1c5a805e70445afe18c53f0b0754b/cadcraft-openai-skills/.opencode/openai-skills/arch-drafter/skills/arch-review/../../library
[B1] PASS — 数字轴16条严格递增
[B2] PASS — 字母轴3条严格递增
[B3] PASS — 轴号无重复
[B4] PASS — 室内外地坪齐全
[B5] PASS — 室内0.0>室外-0.15
[B6] PASS — 8项标高全在[-10,50]m
[B7] PASS — 最大轴跨10800mm
[B8] PASS — 房间/分区包络轴引用全命中
[B9] PASS — 坡度三角配对全合
[B10] PASS — 坡度全在(0,10]%
[B11] PASS — 门窗宽全在(0,3000]mm
[B12] PASS — 洞口沿墙向全落界（含端点）
[B13] WARN — doors.MLC2442[0]法向9150≠墙中线9000; doors.MLC2442[1]法向9150≠墙中线9000; windows.C1313[0]法向9150≠墙中线9000; windows.C1313[1]法向9150≠墙中线9000; windows.C1313[2]法向9150≠墙中线9000; windows.C1313[3]法向9150≠墙中线9000; windows.C1313[4]法向9150≠墙中线9000; windows.XC1313[0]法向9150≠墙中线9000; windows.XC1313[1]法向9150≠墙中线9000; windows.NONE_W1[0]法向8900≠墙中线9000
[B14] PASS — 洁具缩放无零值
[B15] PASS — 立面轴线全命中标高表（缺项不报错）
[C1] NEEDS-REVIEW — GB 50016 命中34行，人工比对后引用条款号。证据：疏散门@L1163:5步行街两侧建筑内的疏散楼梯应靠外墙设置并宜直通室外，确有困难时，可在首层直接通至步行街；首层商铺的疏散门可直接通至步行 | 疏散门@L1207:2设置在一、二级耐火等级的建筑内时，观众厅宜布置在首层、二层或三层;确需布置在四层及以上楼层时，一个厅、室的疏散门不应少 | 疏散门@L1217:1一个厅、室的疏散门不应少于2个，且建筑面积不宜大于$4 0 0 \mathrm { m } ^ { 2 }$ | …疏散门还有46行 | 安全出口@L255:2. 1. 14 安全出口 safety exit | 安全出口@L469:办公室、休息室等不应设置在甲、乙类厂房内，确需贴邻本厂房时，其耐火等级不应低于二级，并应采用耐火极限不低于3.00h的防
[C2] NEEDS-REVIEW — GB 50016 命中34行，人工比对后引用条款号。证据：疏散门@L1163:5步行街两侧建筑内的疏散楼梯应靠外墙设置并宜直通室外，确有困难时，可在首层直接通至步行街；首层商铺的疏散门可直接通至步行 | 疏散门@L1207:2设置在一、二级耐火等级的建筑内时，观众厅宜布置在首层、二层或三层;确需布置在四层及以上楼层时，一个厅、室的疏散门不应少 | 疏散门@L1217:1一个厅、室的疏散门不应少于2个，且建筑面积不宜大于$4 0 0 \mathrm { m } ^ { 2 }$ | …疏散门还有46行 | 安全出口@L255:2. 1. 14 安全出口 safety exit | 安全出口@L469:办公室、休息室等不应设置在甲、乙类厂房内，确需贴邻本厂房时，其耐火等级不应低于二级，并应采用耐火极限不低于3.00h的防
[C4] NEEDS-REVIEW — GB 51245 命中16行，人工比对后引用条款号。证据：保温@L284:通过围护结构保温和供暖系统节能设计，降低 | 保温@L355:理采用围护结构保温隔热与遮阳、天然采光、自然通风等措施，降 | 保温@L620:1 根据建筑功能和使用条件，应选择保温材料品种和设置相 | …保温还有31行 | 围护结构@L143:| 4. 3  围护结构热工设计………………………………………(      |                      | 围护结构@L144:| 4. 4  工业建筑围护结构热工性能的权衡判断…………………(     |                     
[C5] NEEDS-REVIEW — GB 50345 命中13行，人工比对后引用条款号。证据：屋面坡度@L527:6 屋面坡度较大时，保温层应采取防滑措施; | 屋面坡度@L598:7 种植申热层的屋面坡度大于 20%时，其排水层、种植土 | 屋面坡度@L605:2 ，当采用混凝土板架空隔热层时，屋面坡度不宜大于 5%%; | …屋面坡度还有23行 | 排水@L34:- [[#3 屋面排水设计]] | 排水@L147:4.2 排水设计 8
[C6] SKIP-待扩展 — 缺 windows[] 高度字段，待 prompt-schema 扩展
RESULT: PASS
exit=0
```

## 5 只读 MCP 验证（唯一源 cadcraft-cli mcp）

```text
$ python3 .tmp/mcp-probe.py   # stdio 直调：initialize/tools/list/open/inspect，无落盘
server={'name': 'cadcraft', 'title': 'CADCraft', 'version': '0.21.0'} tools=12 \
  has_open=True has_inspect=True inspect_has_TCH=True
P27-MCP-READONLY: PASS        # exit=0
```

边界：此探针是绕过客户端的 stdio 直调，不证明 Codex 侧注册成立；
Codex 侧注册指引（未实测）见 README「Codex 侧注册」节。

## 6 红线自查输出原文

```text
$ git diff HEAD --stat -- .agents .opencode/arch-drafter .opencode/agents .opencode/skills inputs
(empty)
$ git status --short
?? .opencode/openai-skills/
$ find .opencode/openai-skills/arch-drafter -type f | wc -l
297
```

（297 = 源 291 + 三 `agents/openai.yaml` + README/FILEMAP/RUNLOG。）

## 7 可粘贴复验命令（仓库根执行）

```bash
# 1a 对照真重算（完整 diff，不排除任何同名文件）：期望恰好 9 行——
#   根目录 Only in×3（FILEMAP.md/README.md/RUNLOG.md 封装层三件）
#   + skills/arch-{draw,grill,review} 的 Only in agents×3
#   + 三 SKILL.md differ×3；其余 288 文件无输出 = 字节一致
diff -r --brief .agents/plugins/arch-drafter .opencode/openai-skills/arch-drafter
# 1b 三行 hash 重算并与 FILEMAP.md 新 sha256 列比对（前 12 位应一致；
#   awk 锚定数据行行首「| 编号 | 」且路径段==$f，避开文末封装层清单同名行干扰，取第 6 段=新 hash）
for f in skills/arch-grill/SKILL.md skills/arch-draw/SKILL.md skills/arch-review/SKILL.md; do
  echo "$f new=$(sha256sum .opencode/openai-skills/arch-drafter/$f | cut -c1-12) filemap=$(awk -F'`' -v f="$f" '$1 ~ /^\| [0-9]+ \| / && $2==f {print $6}' .opencode/openai-skills/arch-drafter/FILEMAP.md)"
done
# 2 格式校验：三行 Skill is valid!
for s in arch-grill arch-draw arch-review; do python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py .opencode/openai-skills/arch-drafter/skills/$s; done
# 3 发现实测（临时 symlink；测后只删本次三个 symlink，目录非空不删）
mkdir -p .codex/skills
for s in arch-grill arch-draw arch-review; do ln -s "$PWD/.opencode/openai-skills/arch-drafter/skills/$s" .codex/skills/$s; done
codex debug prompt-input "hello" | grep -oE 'arch-(grill|draw|review): [^\\]{0,60}'
for s in arch-grill arch-draw arch-review; do [ -L ".codex/skills/$s" ] && rm ".codex/skills/$s"; done
rmdir .codex/skills .codex 2>/dev/null || echo "保留非空目录（非本次新建）"
# 4 最小闭环（RESULT: PASS ×2，exit=0；人工段见 §4.1）
python3 .opencode/openai-skills/arch-drafter/skills/arch-grill/validate_spec.py .opencode/openai-skills/arch-drafter/benchmarks/workshop-annex/building-spec.yaml | tail -1
python3 .opencode/openai-skills/arch-drafter/skills/arch-review/review_spec.py .opencode/openai-skills/arch-drafter/benchmarks/workshop-annex/building-spec.yaml | tail -1
# 5 红线（零输出=干净）
git diff HEAD --stat -- .agents .opencode/arch-drafter .opencode/agents .opencode/skills inputs
```

## 8 本票自测清单结果

1. 1:1 对照全覆盖、diff 干净：`FILEMAP.md` 共 314 行 = 291 数据行
   （288 OK + 3 FORMAT-DIFF，MISMATCH 0）+ 表头/说明/文末差异清单；
   三 SKILL.md 业务正文与源逐字节一致已机查（源全文 grill 84 行 /
   draw 169 行 / review 187 行与新文件前缀逐行 diff 零差，复验见 §7 第 1a 步）。
2. 目标格式校验：`quick_validate.py` 三技能全 `Skill is valid!`。
3. 发现已测／加载未测：`codex debug prompt-input` 列出三技能（含
   description，§3）；真实 Codex 会话触发 `$arch-*` 未测。隔离两侧实测：
   agent 侧 `debug agents` 无衍生项、skill 侧 `opencode run` 枚举中
   `arch-*` 不在列（§3）。
4. 最小闭环：arch-review 流程 A 只读一次经新路径跑通脚本段（exit=0），
   Tier C 人工段已补记（§4.1：无 FAIL(人工)，C5 斗数 1 项转裁决遗留），
   与 README 验证节同口径。
5. 红线零改动：`git diff HEAD -- .agents .opencode/arch-drafter
   .opencode/agents .opencode/skills inputs` 为空；`git status` 仅新增
   `.opencode/openai-skills/`（提交后干净）。
6. 未实测缺口（明说）：未在真实 Codex 交互会话中触发 `$arch-*` 自动加载
   对话（需模型调用与仓库信任配置）；以 `prompt-input` 发现列表（发现已测）
   + `quick_validate` 为据。MCP 工具面仅经 stdio 只读探针验证；
   Codex 侧 MCP 注册（README 指引）未实测；脚本同目录执行路径未经
   Codex 会话实测（资源落位偏差，见 §1 与 README）。
