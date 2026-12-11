# arch-drafter opencode Agent（README / 映射说明）

本目录是 `.agents/plugins/arch-drafter/`（antigravity 格式源插件，只读不动）的
opencode Agent 落点。转换原则：**全量复制，文件拆分原样，业务内容一字不动，
只做 plugin→agent 格式转换**（2026-12-11 哥 5 条决议）。

## 落点映射

| 源（只读） | 新位置 | 说明 |
|---|---|---|
| `.agents/plugins/arch-drafter/` 下全部文件 | `.opencode/arch-drafter/` 下同名同路径 | 1:1 镜像，字节一致，见 `FILEMAP.md` |
| `plugin.json` | `.opencode/arch-drafter/plugin.json` | antigravity 清单原文存档（出处备查） |
| `mcp_config.json` | `.opencode/arch-drafter/mcp_config.json` | MCP 接线原文存档；opencode 实际接线唯一源是仓库根 `opencode.json`（`cadcraft-cli mcp`），不自创第二套 |
| —（新增封装层） | `.opencode/agents/arch-drafter.md` | opencode agent 定义（frontmatter + 身份 prompt/工作流/MCP 接线/rules 铁律） |
| —（新增封装层） | `.opencode/arch-drafter/README.md`（本文件） | 映射说明 |
| —（新增封装层） | `.opencode/arch-drafter/FILEMAP.md` | 1:1 文件对照表（sha256 逐文件比对） |
| —（新增封装层） | `.opencode/arch-drafter/RUNLOG.md` | 最小闭环运行记录 |

## 为什么镜像根是 `.opencode/arch-drafter/` 而不是 `.opencode/agents/arch-drafter/`

实测（`opencode --standalone debug agents`，opencode v2.5.1）：`.opencode/agents/` 下
**递归**发现 `*.md` 为 agent（`probe/nested/deep.md` → agent ID `probe/nested/deep`）。
源插件含数十个 `.md`（含 6 份国标全文），若镜像进 `agents/` 下会注册大量垃圾 agent。
因此镜像根落在 `agents/` 同级的 `.opencode/arch-drafter/`，目录架构与文件拆分在根下
保持与源完全一致；agent 定义文件独占 `.opencode/agents/arch-drafter.md`
（ID `arch-drafter`）。简报授权落点由 worker 定，此处交代完毕。

## agent 定义（索引＋接线＋铁律提纲）

- 索引：定义文件 `.opencode/agents/arch-drafter.md`（ID `arch-drafter`）；
  frontmatter：`description`（意译自 `plugin.json` description 英文原文，agent 内为中文）+
  `mode: all`；`model` / `permissions` 未声明（随会话默认）。
  正文为索引式 prompt：资源根 `<root>` → 三技能 SKILL.md → 各任务约束文件清单。
- 接线：唯一源仓库根 `opencode.json`（`cadcraft-cli mcp`），不自创第二套；
  复用存量 skill `cadcraft`（见下节）。
- 铁律提纲：三技能顺序不可跳步；全流程经 MCP 在 `template.dxf` 上执行；
  `inputs/` 只读；不编点位/条文/`.pat`；一次性脚本只放 `.tmp/`；
  同一错误连续 3 次即停。全文见镜像 `rules/AGENTS.md`。

## 存量复用

- `.opencode/skills/cadcraft/SKILL.md`（通用 MCP 工具 skill）本次不动，
  新 Agent 在 prompt 内显式声明复用（`skill` 工具加载 `cadcraft`）。

## 验证

- 镜像一致性：`diff -r .agents/plugins/arch-drafter .opencode/arch-drafter`（排除本 README /
  FILEMAP / RUNLOG 三个封装层文件）零差异；`FILEMAP.md` 逐文件 sha256。
- 加载验证：`opencode --standalone debug agents` 列出 `arch-drafter`，无垃圾 agent。
- 最小闭环：见 `RUNLOG.md`。
