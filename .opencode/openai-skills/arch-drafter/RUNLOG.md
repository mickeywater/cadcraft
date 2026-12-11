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
原样保留。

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
Only in …/skills/arch-draw: agents
Files …/skills/arch-draw/SKILL.md and … differ
Only in …/skills/arch-grill: agents
Files …/skills/arch-grill/SKILL.md and … differ
Only in …/skills/arch-review: agents
Files …/skills/arch-review/SKILL.md and … differ
（其余 288 文件无输出 = 字节一致；三 SKILL.md 差异经逐行核：仅尾部新增节）
```

## 3 发现实测输出原文（转换后真技能）

symlink 三技能至仓库 `.codex/skills/`（探针，测后删除 `rm -rf .codex`）：

```text
$ codex debug prompt-input "hello"   # exit=0
arch-draw: Draw building-spec.yaml on template.dxf via CADCraft MCP in layer order (anchor table firs…
arch-grill: Interview vague building requests into a validated building-spec.yaml via 3-round Grill (f…
arch-review: Review building-spec.yaml before drawing (Tier B base checks + Tier C code checks against …

$ opencode --standalone debug agents   # 隔离实测：无 openai-skills 衍生垃圾
ids=[advisor, arch-drafter, build, compaction, explore, general, plan, summary, title, worker]
openai-garbage: []
```

## 4 最小闭环：arch-review 流程 A 一次（只读）

任务：对新根内基准 spec 跑 P0 + 画前校对（脚本经新路径）。
完整输出落 `.tmp/review-minloop.log`（39 行含 §P0 全文），关键原文：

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

Tier C 四项 NEEDS-REVIEW 为脚本状态机正常输出（library 6 槽 present、
命中行已附）；人工条文比对沿上一票口径（`RUNLOG` 旧票 C2 戊类×二级
`GB50016-2014.md:L421 → PASS(人工)` 等），本票闭环以脚本 `RESULT: PASS`
（退出码 0）为通过线，人工裁决项留待施工图阶段，不在本票编造结论。

## 5 只读 MCP 验证（唯一源 cadcraft-cli mcp）

```text
$ python3 .tmp/mcp-probe.py   # stdio 直调：initialize/tools/list/open/inspect，无落盘
server={'name': 'cadcraft', 'title': 'CADCraft', 'version': '0.21.0'} tools=12 \
  has_open=True has_inspect=True inspect_has_TCH=True
P27-MCP-READONLY: PASS        # exit=0
```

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
# 1 对照：288 一致 + 3 封装层差异（FILEMAP.md 逐文件 sha256）
python3 -c "print(open('.opencode/openai-skills/arch-drafter/FILEMAP.md').read().splitlines()[-2])"
# 2 格式校验：三行 Skill is valid!
for s in arch-grill arch-draw arch-review; do python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py .opencode/openai-skills/arch-drafter/skills/$s; done
# 3 发现实测（临时 symlink，测后删）
mkdir -p .codex/skills
for s in arch-grill arch-draw arch-review; do ln -s "$PWD/.opencode/openai-skills/arch-drafter/skills/$s" .codex/skills/$s; done
codex debug prompt-input "hello" | grep -oE 'arch-(grill|draw|review): [^\\]{0,60}'
rm -rf .codex
# 4 最小闭环（RESULT: PASS ×2，exit=0）
python3 .opencode/openai-skills/arch-drafter/skills/arch-grill/validate_spec.py .opencode/openai-skills/arch-drafter/benchmarks/workshop-annex/building-spec.yaml | tail -1
python3 .opencode/openai-skills/arch-drafter/skills/arch-review/review_spec.py .opencode/openai-skills/arch-drafter/benchmarks/workshop-annex/building-spec.yaml | tail -1
# 5 红线（零输出=干净）
git diff HEAD --stat -- .agents .opencode/arch-drafter .opencode/agents .opencode/skills inputs
```

## 8 本票自测清单结果

1. 1:1 对照全覆盖、diff 干净：`FILEMAP.md` 291 行（288 OK + 3 FORMAT-DIFF，
   MISMATCH 0），三 SKILL.md 业务正文逐字节一致已机查（`diff` 前 N 行零差）。
2. 目标格式校验：`quick_validate.py` 三技能全 `Skill is valid!`。
3. 发现/加载实测：`codex debug prompt-input` 列出三技能（含 description）；
   OpenCode `debug agents` 无衍生垃圾（隔离成立）。
4. 最小闭环：arch-review 流程 A 只读一次经新路径 PASS（exit=0），记录在案。
5. 红线零改动：`git diff HEAD -- .agents .opencode/arch-drafter
   .opencode/agents .opencode/skills inputs` 为空；`git status` 仅新增
   `.opencode/openai-skills/`（提交后干净）。
6. 未实测缺口（明说）：未在真实 Codex 交互会话中触发 `$arch-*` 自动加载
   对话（需模型调用与仓库信任配置）；以 `prompt-input` 发现列表 +
   `quick_validate` 为据。MCP 工具面经 stdio 只读探针验证。
