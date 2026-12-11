# arch-drafter OpenAI/Codex Skills（README / 落位与发现说明）

本目录是 `.agents/plugins/arch-drafter/`（Antigravity 源插件，只读不动）
的 OpenAI/Codex 兼容 Skills 落点。转换原则沿上一票：**全量复制，文件拆分
原样，业务内容一字不动，只做 plugin → OpenAI skills 格式转换**
（SKILL.md frontmatter 已合规范原样保留；仅尾加接线说明节与
`agents/openai.yaml` 元数据，逐项见 `FILEMAP.md`）。

## 落点映射

| 源（只读） | 新位置 | 说明 |
|---|---|---|
| `.agents/plugins/arch-drafter/` 下全部 291 个文件 | `.opencode/openai-skills/arch-drafter/` 下同名同路径 | 1:1 镜像；288 字节一致 + 3 个 SKILL.md 封装层差异，见 `FILEMAP.md` |
| `plugin.json` | `.opencode/openai-skills/arch-drafter/plugin.json` | 仅存档出处，不生效 |
| `mcp_config.json` | `.opencode/openai-skills/arch-drafter/mcp_config.json` | 仅存档出处，不生效（见下「MCP 唯一源」） |
| —（新增封装层） | `skills/arch-{grill,draw,review}/agents/openai.yaml` | Codex UI 元数据（display_name/short_description/default_prompt） |
| —（新增封装层） | `.opencode/openai-skills/arch-drafter/README.md`（本文件） | 落位、发现、隔离说明 |
| —（新增封装层） | `.opencode/openai-skills/arch-drafter/FILEMAP.md` | 1:1 对照表 + 封装层差异清单 |
| —（新增封装层） | `.opencode/openai-skills/arch-drafter/RUNLOG.md` | 格式校验、发现实测与最小闭环记录 |

## 三个技能（各自独立发现）

- `arch-grill`：三轮访谈收敛为经校验的 `building-spec.yaml`；
  脚本同目录 `validate_spec.py`。
- `arch-draw`：锚点表为唯一坐标源，经 CADCraft MCP 分层绘制；
  脚本同目录 `build_anchor.py` / `batch_draw.py` / `gate1.py`。
- `arch-review`：画前审参数 + 画中画后审图面；脚本同目录
  `review_spec.py` / `review_drawing.py`。

插件级资源（`rules/`、`assets/`、`library/`、`benchmarks/`、
`skills/memory/`）随镜像原样携带在 `<root>` 下；各 SKILL.md 内的相对路径
均相对 `<root>` 解析（说明见各 SKILL.md 尾节）。脚本留在 SKILL.md 同目录
（源拆分原样）；Codex 按 `SKILL.md` 发现技能，不要求脚本收进 `scripts/`。

## 发现方式（本机实测，Codex CLI 0.172.0）

Codex 只扫描三类发现根：仓库 `.codex/skills/<name>/`、
仓库 `.agents/skills/<name>/`、`$CODEX_HOME/skills/<name>/`（默认
`~/.codex/skills/`）。本目录 `.opencode/openai-skills/arch-drafter/`
**不在**任何发现根下（这是刻意的隔离，见下节），故 canonical 副本在此，
使用前把三个技能目录 symlink 进任一发现根：

```bash
# 项目级（在 cadcraft 仓库根执行，Codex 以仓库为项目根时发现）
mkdir -p .codex/skills
ln -s "$PWD/.opencode/openai-skills/arch-drafter/skills/arch-grill" .codex/skills/arch-grill
ln -s "$PWD/.opencode/openai-skills/arch-drafter/skills/arch-draw" .codex/skills/arch-draw
ln -s "$PWD/.opencode/openai-skills/arch-drafter/skills/arch-review" .codex/skills/arch-review

# 或用户级：把上面三行目标改到 ~/.codex/skills/（或 $CODEX_HOME/skills/）
```

实测：symlink 至仓库 `.codex/skills/` 后，`codex debug prompt-input`
列出三技能及各自 description（原文见 `RUNLOG.md`）。探针 symlink 已删，
不入库。

## 隔离方式（为什么不被误收）

- 不在 OpenCode 发现根下：OpenCode 技能根为 `.opencode/skills/`、
  Agent 根为 `.opencode/agents/`（递归）；本目录为
  `.opencode/openai-skills/`，两根之外，不会被收成垃圾 skill/agent。
  实测：`opencode --standalone debug agents` 无 `openai-skills` 衍生项
  （原文见 `RUNLOG.md`）。
- 不与源插件 `.agents/plugins/arch-drafter/`、OpenCode 镜像
  `.opencode/arch-drafter/` 共用文件根；三根独立，互不写入。

## MCP 唯一源

实际接线唯一源是仓库根 `opencode.json`（`cadcraft-cli mcp`，stdio）。
本目录携带的 `mcp_config.json` 与源一字不动，仅作存档注明不生效；
不自创第二套 MCP 接线。`plugin.json` 同为存档出处。

## 存量复用边界

- `.opencode/skills/cadcraft/SKILL.md` 本次不动；三个新技能经 MCP 调用
  `cadcraft_*` 工具时，复用其工具约定（只读引用，不复制第二份）。
  边界声明写入各 SKILL.md 尾节。

## 验证（细节见 RUNLOG.md）

- 1:1 对照：`FILEMAP.md`（288 字节一致 + 3 封装层差异，源共 291 文件）。
- 格式校验：三技能 `quick_validate.py` 全部 `Skill is valid!`。
- 发现实测：`codex debug prompt-input` 列出三技能（symlink 探针后已删）。
- 最小闭环：`arch-review` 流程 A 只读一次经新路径全过，`RESULT: PASS`。
