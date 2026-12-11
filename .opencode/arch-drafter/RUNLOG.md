# RUNLOG：最小闭环运行记录（review 一次）

- 日期：2026-12-11；分支：`openchamber/cadcraft-opencode-agent`；基线：main HEAD `1f3743e`
- 方式：`opencode run --standalone --agent arch-drafter` 真实调用新 Agent（非直接跑脚本）
- 命令（worktree 根执行，`run-exit=0`）：
  `opencode run --standalone --agent arch-drafter --title "minloop-review" "最小闭环验收：…对 .opencode/arch-drafter/benchmarks/workshop-annex/building-spec.yaml 做画前参数校对…只读源文件，只写 .tmp/"`
- 任务：arch-review 流程 A（画前参数校对），spec 为镜像内 `benchmarks/workshop-annex/building-spec.yaml`

## Agent 行为证据（叫得动、用得上）

1. 按 prompt 索引自主读取：`.opencode/arch-drafter/rules/AGENTS.md`（铁律）+
   `.opencode/arch-drafter/skills/arch-review/SKILL.md`（Tier B/C 状态机）全文。
2. 自主定位并执行新路径脚本（非源路径）：
   - P0：`python3 .opencode/arch-drafter/skills/arch-grill/validate_spec.py …/building-spec.yaml`
     → `RESULT: PASS (R1-R6 + R5b + R9/R10 全过)`，1 条 R1-compat warning（spec_version 0.4.0 兼容放行）。
   - 画前校对：`python3 .opencode/arch-drafter/skills/arch-review/review_spec.py …/building-spec.yaml`
     → Tier B 14 项 PASS + B13 WARN（偏心安装未建模，不拦截）；
     Tier C：C1/C2/C4/C5 NEEDS-REVIEW（library/ 6 槽 present 全亮，命中行正常输出），C6 SKIP-待扩展；
     `RESULT: PASS`。
3. 按 SKILL.md §5 模板完成 Tier C 人工条文比对（逐项引用条款号 + 文件行号，如
   C2 `戊类×二级×单层 vs GB50016 第3.3.1条/表3.3.1（GB50016-2014.md:L421）→ PASS(人工)`），
   无 FAIL/FAIL(人工)/BLOCKED-污染。
4. 落盘运行记录 `.tmp/review-minloop.log`（130 行：RUN1/RUN2 脚本输出全文 + §P0/§TierB/§TierC/§结论），
   另有 `.tmp/minloop-validate.out` / `.tmp/minloop-review-spec.out`；`.tmp/` 被 `.gitignore` 覆盖，
   仓库状态干净。红线遵守：源文件零改动（见下）。

## 完整 prompt 原文（P2-6）

发给 `opencode run --standalone --agent arch-drafter --title "minloop-review"` 的 prompt 全文，一字不差：

> 最小闭环验收：按你的 arch-review 流程 A，对 .opencode/arch-drafter/benchmarks/workshop-annex/building-spec.yaml 做画前参数校对。要求：先读 .opencode/arch-drafter/rules/AGENTS.md 与 skills/arch-review/SKILL.md（含 Tier B/C 状态机），再跑新路径下的 validate_spec.py（P0）与 review_spec.py，把两份脚本输出全文与你的逐项 verdict、总 verdict 写入 .tmp/review-minloop.log，最后向我汇报总 verdict 与关键证据行。只读源文件，只写 .tmp/。

（注：其中 `skills/arch-review/SKILL.md` 为相对写法，Agent 实际正确解析到新路径，
行为证据 §2 可证。）

## 加载验证输出原文（P1-4）

实验一（递归发现探针，`opencode --standalone debug agents`，opencode v2.5.1）：

```text
probe files: .opencode/agents/probe/nested/deep.md + .opencode/agents/probe-top.md
IDS: ['arch-drafter', 'build', 'compaction', 'egm-bootstrap-orchestrator', 'egm-codebase-details', 'egm-comprehension', 'egm-design', 'egm-implementation-readiness', 'egm-structural', 'egm-style', 'egm-synthesizer', 'egm-zoom-out', 'explore', 'general', 'plan', 'probe-top', 'probe/nested/deep', 'summary', 'title']
```

结论：`agents/` 下递归发现 `.md` 为 agent（含 `probe/nested/deep`），故镜像根避开 `agents/`。
探针文件实验后即删，不入库。

实验二（最终态，同命令，探针已删）：

```text
IDS: ['arch-drafter', 'build', 'compaction', 'egm-bootstrap-orchestrator', 'egm-codebase-details', 'egm-comprehension', 'egm-design', 'egm-implementation-readiness', 'egm-structural', 'egm-style', 'egm-synthesizer', 'egm-zoom-out', 'explore', 'general', 'plan', 'summary', 'title']
arch-drafter entry: id=arch-drafter, name=arch-drafter, mode=all, hidden=false,
  description=建筑专业绘图 Agent：Grill 需求收敛 → CADCraft MCP 分层绘制 → 边画边校 → 盲测验收,
  system=正文全文（首 200 字为"你是 arch-drafter，本地建筑专业 CAD 绘图 Agent。…"，全文见 .opencode/agents/arch-drafter.md）
```

（`permissions` 为全局/默认合并结果，agent 文件本身未声明 `permissions`。）

## 红线输出原文（P1-5）

```text
$ git status --short
?? .opencode/agents/
?? .opencode/arch-drafter/

$ git diff HEAD --stat -- .agents .opencode/skills inputs
(empty)

$ diff -r -x README.md -x FILEMAP.md -x RUNLOG.md .agents/plugins/arch-drafter .opencode/arch-drafter
MIRROR-STILL-IDENTICAL
```

## 只读 MCP 验证（P2-7）

经唯一源命令 `cadcraft-cli mcp`（即 `opencode.json` 接线）stdio 直调，只读无落盘
（脚本 `.tmp/mcp-probe.py`，输出 `.tmp/mcp-probe.out`）：`initialize` 得
`server={'name': 'cadcraft', 'title': 'CADCraft', 'version': '0.21.0'}`，
`tools/list` 得 12 工具（含 `open`/`inspect_drawing`），`open` 镜像内
`assets/template.dxf` 后 `inspect_drawing` 正常（含 `_TCH_ARCH&&150` 等标注族）。
**追记：MCP server 名 `cadcraft` = 存量 skill id `cadcraft` = `opencode.json` server 名，
三处一致，唯一源接线成立。**

## 可粘贴复验命令（P2-8，worktree 根执行）

```bash
# 1 镜像一致性（零输出=干净）
diff -r -x README.md -x FILEMAP.md -x RUNLOG.md .agents/plugins/arch-drafter .opencode/arch-drafter && echo MIRROR-OK
# 2 红线（零输出=干净）
git diff HEAD --stat -- .agents .opencode/skills inputs; git status --short
# 3 加载验证（arch-drafter 在列、无 arch-drafter/* 垃圾）
opencode --standalone debug agents | python3 -c "import json,sys; d=json.load(sys.stdin); ids=sorted(a['id'] for a in d); print(ids); print('arch-drafter' in ids, [i for i in ids if i.startswith('arch-drafter/')])"
# 4 脚本经新路径重跑（RESULT: PASS）
python3 .opencode/arch-drafter/skills/arch-grill/validate_spec.py .opencode/arch-drafter/benchmarks/workshop-annex/building-spec.yaml | tail -2
python3 .opencode/arch-drafter/skills/arch-review/review_spec.py .opencode/arch-drafter/benchmarks/workshop-annex/building-spec.yaml | tail -2
# 5 只读 MCP（P27-MCP-READONLY: PASS）
python3 .tmp/mcp-probe.py | tail -1
```

## 总 verdict

**PASS**（退出码 0，与脚本 `RESULT: PASS` 一致；放行进入 arch-draw）。
遗留提示（不拦截）：M1024 洞口净宽边际复核；戊类定性请用户复核工艺介质；
C4/C5 转人工裁决项留待施工图阶段；spec_version 建议升 0.5.0。

## 附：本票自测清单结果

1. 1:1 对照表全覆盖且 diff 干净：`FILEMAP.md` 292/292 sha256 一致（封装层 3 文件 + agent 定义除外）。
2. 新 Agent 被 opencode 实测加载成功：`opencode --standalone debug agents` 列出 `arch-drafter`
  （mode all），且无嵌套垃圾 agent（镜像根避开 `agents/` 的决策依据同为实测）。
3. 最小闭环跑通有记录：本文件 + `.tmp/review-minloop.log`（worktree 内保留）。
4. `.agents/` 与存量 `skills/cadcraft/SKILL.md` 零改动：`git status` 仅 `.opencode/agents/` +
   `.opencode/arch-drafter/` 两个新增项；`git diff HEAD -- .agents .opencode/skills` 为空。
5. worktree 内 git status 干净：提交后仅剩 `.tmp/`（ignored）未跟踪。
