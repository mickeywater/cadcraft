# arch-drafter OpenAI/Codex Skills（README / 落位与发现说明）

本目录是 `.agents/plugins/arch-drafter/`（Antigravity 源插件，只读不动）
的 OpenAI/Codex 兼容 Skills 落点，也是本交付的 **canonical（权威副本：
唯一权威落点，源插件与 OpenCode 镜像都不写此处）**。转换原则沿上一票：
**全量复制，文件拆分
原样，业务内容一字不动，只做 plugin → OpenAI skills 格式转换**
（SKILL.md frontmatter 已合规范原样保留；仅尾加接线说明节与
`agents/openai.yaml` 元数据，逐项见 `FILEMAP.md`）。

## 落点映射

| 源（只读） | 新位置 | 说明 |
|---|---|---|
| `.agents/plugins/arch-drafter/` 下全部 291 个文件 | `.opencode/openai-skills/arch-drafter/` 下同名同路径 | 1:1 镜像；288 字节一致 + 3 个 SKILL.md 封装层差异，见 `FILEMAP.md` |
| `plugin.json` | `.opencode/openai-skills/arch-drafter/plugin.json` | 仅存档出处，不生效 |
| `mcp_config.json` | `.opencode/openai-skills/arch-drafter/mcp_config.json` | 仅存档出处，不生效（见下「MCP 唯一源」） |
| —（新增封装层） | `skills/arch-{grill,draw,review}/agents/openai.yaml` | Codex UI 元数据（display_name/short_description/default_prompt/policy.allow_implicit_invocation） |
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
`skills/memory/`）随镜像原样携带在 `<root>` 下；各 SKILL.md 内相对路径有
两类基准（`<root>` 相对与 SKILL.md 同目录相对，逐技能写明于各尾节），
不是全部相对 `<root>`。
**资源落位偏差（明示）**：票面要求插件级资源「放入 references/assets/scripts」，
本交付改为镜像原样（脚本留 SKILL.md 同目录，如 `validate_spec.py`、
`build_anchor.py` 等，不搬进 `scripts/` 子目录）。理由：上一票决议「文件
拆分保持原样」优先，搬动会破坏 1:1 对照。证据范围仅限：Codex 按
`SKILL.md` 发现技能（prompt-input 实测）、`quick_validate.py` 只校验
frontmatter——两者**都不测**脚本路径解析；技能正文以同目录/`<root>` 相对
路径执行脚本的实际效果未经 Codex 会话实测（见 RUNLOG §8）。

## 发现方式（本机实测，Codex CLI 0.172.0）

Codex 扫描的发现根（探针实测）为仓库 `.codex/skills/<name>/`、
仓库 `.agents/skills/<name>/` 以及 `$CODEX_HOME/skills/<name>/`
（默认 `~/.codex/skills/`）。本目录 `.opencode/openai-skills/arch-drafter/`
**不在**任何发现根下（这是刻意的隔离，见下节），故 canonical 副本在此，
使用前在仓库根把三个技能目录 symlink 进项目级发现根：

```bash
# 项目级（在 cadcraft 仓库根执行，Codex 以仓库为项目根时发现）
mkdir -p .codex/skills
ln -s "$PWD/.opencode/openai-skills/arch-drafter/skills/arch-grill" .codex/skills/arch-grill
ln -s "$PWD/.opencode/openai-skills/arch-drafter/skills/arch-draw" .codex/skills/arch-draw
ln -s "$PWD/.opencode/openai-skills/arch-drafter/skills/arch-review" .codex/skills/arch-review
```

**限定**：仓外安装（`~/.codex/skills/` 等）不在本交付范围内——尾节中
`<root>` 是仓内相对路径，仓外该路径不存在；仓外使用须整树复制本目录
并把路径改绝对，属另行事项，本交付不提供该指引。
**发现已测、加载未测**：symlink 至仓库 `.codex/skills/` 后，
`codex debug prompt-input` 已实测列出三技能及各自 description
（节选与完整命令见 `RUNLOG.md` §3）；在真实 Codex 会话里触发
`$arch-*` 自动加载未实测。探针 symlink 已删，不入库。

## 隔离方式（为什么不被误收）

- 不在 OpenCode 发现根下：OpenCode 技能根为 `.opencode/skills/`、
  Agent 根为 `.opencode/agents/`（递归）；本目录为
  `.opencode/openai-skills/`，两根之外。两侧均已实测：agent 侧
  `opencode --standalone debug agents` 无衍生项；skill 侧经
  `opencode run` 枚举技能，仓库存量 `cadcraft` 在列、`arch-*` 不在列
  （命令与输出见 `RUNLOG.md` §3）。
- 不与源插件 `.agents/plugins/arch-drafter/`、OpenCode 镜像
  `.opencode/arch-drafter/` 共用文件根；三根独立，互不写入。

## MCP 唯一源与 Codex 侧边界

唯一源定义不变：命令 `cadcraft-cli mcp`（stdio，server 名 `cadcraft`），
仓库根 `opencode.json` 是其在 OpenCode 侧的接线。本目录携带的
`mcp_config.json` 与源一字不动，仅作存档注明不生效；不自创第二套
接线文件。`plugin.json` 同为存档出处。
**Codex 侧敞口（未解决项，明示）**：Codex 不读 `opencode.json`，本交付
没有给出经实测的 Codex 侧注册方法，真实 Codex 会话未测；RUNLOG 中的
stdio 探针是绕过客户端的验证，不能代替客户端注册。

### Codex 侧注册（指引，未实测）

与同一命令同源的注册写法（格式据本机 `~/.codex/config.toml` 现有
`[mcp_servers.*]` 段实测样本，如 `node_repl` 段的 `command`/`args` 字段）：

```toml
# 写入 ~/.codex/config.toml（用户级）或仓库 .codex/config.toml（项目级）
[mcp_servers.cadcraft]
command = "cadcraft-cli"
args = ["mcp"]
```

此写法**未经真实 Codex 会话实测**（工具是否出现、命名是否
`cadcraft_*` 均未验证）；实测前不得视为已接线。唯一源定义不变：
无论哪一侧客户端，命令都只有 `cadcraft-cli mcp` 一个。

## 存量复用边界

- `.opencode/skills/cadcraft/SKILL.md` 本次不动；三个新技能经 MCP 调用
  `cadcraft_*` 工具时，复用其工具约定（只读引用，不复制第二份）。
  边界声明写入各 SKILL.md 尾节。

## 验证（细节见 RUNLOG.md）

- 1:1 对照：`FILEMAP.md`（288 字节一致 + 3 封装层差异，源共 291 文件）。
- 格式校验：三技能 `quick_validate.py` 全部 `Skill is valid!`。
- 发现实测：`codex debug prompt-input` 列出三技能（symlink 探针后已删）；
  真实 Codex 会话加载未测。
- 最小闭环：`arch-review` 流程 A 只读一次经新路径跑通脚本段
  （`RESULT: PASS`，exit=0），Tier C 人工段已逐项补记（C1/C2/C4/C5，
  无 FAIL(人工)，含转裁决遗留；见 `RUNLOG.md` §4.1）。
