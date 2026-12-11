---
name: arch-draw
description: Draw building-spec.yaml on template.dxf via CADCraft MCP in layer order (anchor table first, script batches, arch-review gates), save standard English DXF to outputs/.
---

# arch-draw — 专业绘图技能

把 `building-spec.yaml` 画成标准英文 DXF。只做绘制层：不访谈（arch-grill 的活），
不审图（arch-review 的活，但每步联动它），不编点位、不编条文、不编 `.pat`。

输入：`building-spec.yaml`（须先过 arch-grill 结构校验）+ `assets/template.dxf`。
输出：`outputs/<标准英文图名>.dxf`（6 图见 TASK.md §2）+ 统一锚点表 + 运行记录。
约束文件（执行前必读）：
- `assets/prompt-schema.yaml` + `assets/prompt-schema.md`（输入契约：7 域口径、§7 展开公式）
- `assets/mapping-schema.json`（图层/块/样式机读全集）+ `mapping-schema.md`（§6 各构件 MCP 画法）
- `skills/arch-review/SKILL.md`（联动协议：审查触发点、BLOCKED 处理、运行记录模板）
- `rules/AGENTS.md`（绘图铁律）
- 实战经验 Memory：`../memory/drafting-experience.md`（`execute`/`script` 选型、密集轴号避让、`leader` 箭头覆写与复位、`LINE` Hatch 比例、精准句柄修改）
- 验收任务另有：`benchmarks/workshop-annex/acceptance-prompt.md` §B.4 SUP 表（实例实测坐标，与 anchor 表同等效力）

## 流程（5 步顺序执行，不可跳步）

### Step 1 解析 spec → 统一坐标/标高锚点表（先算表再画图）

1. 跑 `skills/arch-grill/validate_spec.py <spec>`；`RESULT: FAIL` 即停，不画图。
2. 跑 `skills/arch-draw/build_anchor.py <spec> --out anchor.json`；`ANCHOR: FAIL` 即停。
   锚点表是 Step 2 唯一的坐标来源：轴网、标高、洞口、沟中心线、F2 展开点、避让气泡（A6）全部取自该表，
   绘图 agent 不得另行心算坐标（防 6 图漂移）。
3. 跑 `skills/arch-review/review_spec.py <spec>`（画前参数校对）；`BLOCKED` 即停。
4. 通过标准：三脚本全 PASS（WARN/SKIP 须入运行记录）；`anchor.json` 已落盘。

### Step 2 MCP `open` template.dxf → 严格按序分层绘制

`open assets/template.dxf` 后按以下 7 段顺序绘制（后段不得先行；同段内按 anchor 表坐标逐项落笔）：

| 段 | 内容 | 主图层 | 画法 |
|---|---|---|---|
| S1 | 轴网（通长线 + 气泡连线 + 轴号） | A-AXIS / A-AXIS-NUM | mapping §6.1；缺号按原样不补；气泡中心/连线取 anchor `axes.bubbles`（P4 密集<1440 自动错位+走廊折线，零碰撞）；验收 SUP-AXIS quirks（9/10/12/13 无线等）仍按 SUP 表 verbatim；后立面轴号按镜像公式 |
| S2 | 柱墙幕墙（钢柱矩形 + _FZH + 墙分段 + 竖挺/入口） | S-COLS / A-WALL / A-CURT | mapping §6.2–6.3/§6.5；钢柱矩形/墙分段/封口按 SUP-COLS/SUP-WALLS/SUP-COLS-CAP；插入 rotation 按 spec(R8) |
| S3 | 门窗洞口（插块 + 编号 + 遮罩） | A-DOOR / A-WIND / A-ANNO-SYMB | mapping §6.3；编号 `_TCH_WINDOW` 446.25，洞口上方居中，间距取 `label_rule.offset_mm`；FACADE/无 mark 不编号；MQ/MD 按 SUP-TAG；门洞无叉线；立面线套按 SUP-ELEV |
| S4 | 填充保温（通用填充 + 岩棉/波浪 Hatch） | A-HATCH / A-INSL / A-WALL | mapping §6.2/§5.4；真图案缺失时只画精确边界、不套用任何近似图案（错图案≈编造）+ 运行记录声明待投放（见本 skill §.pat） |
| S5 | 屋面排水/设备洁具（屋脊 + 沟斗管口 + VRF + 洁具） | A-ROOF / A-ROOF-DRAIN / A-EQPM / A-FIXT | mapping §6.4/§6.5；沟画法见下；条带按 SUP-ROOF-STRIP；垫座 local 规则；隔断线按 SUP-FIXT-LINES |
| S6 | 尺寸/标高/轴号/文字（标注 + 标高 + 房名 + 说明） | A-ANNO-* | mapping §6.6；样式按 `drawing_scale` 取族内对应项（P3，画前 `dimstyle.current` 切换），字高三档；坐标按 SUP-DIMS/SUP-ANNO/SUP-ROOM |
| S7 | 图框图签 + 室外地坪/散水/看线/台阶 | A-FRAM / A-SITE | mapping §6.6；图框 `insert A-FRAM-STD {PROJECT,TITLE,SCALE}`（P3）；散水/坡道/台阶按 SUP-SITE；Y 偏移按 SUP-OFFSET |

排水沟画法（L1 闭环，源双处实测）：沟 = 500mm 宽带（中心线 = 雨水斗连线），
檐沟以内侧新建线 + 外侧借墙线为界，内天沟以双侧新建线为界；雨水斗居中心线；
屋面 Hatch 止于沟边线；沟段按 spec `from_mm`/`to_mm` 逐段绘制，遇伸缩缝不断自连
（多段沟须拆多条目，由 spec 表达）。落 A-ROOF-DRAIN。
`along: center` 内天沟中心线取 anchor 表 `center_mm`（R7，本版仅 X 向）。
斗不在沟段沿墙向范围内 → 停并挂审（A4-orphan 类问题，见拦截表）。

### Step 3 高密度规律图元批量编译（`batch_draw.py`，P1）

以下图元必须经 `batch_draw.py` 编译为单次 `run` 批量执行，禁止逐条手敲坐标：
轴网通长线、幕墙竖挺排、F2 均布洞口/洁具/VRF/留洞/溢流口、坡度三角组、冷媒管组。
用法：`batch_draw.py <spec> --anchor anchor.json --out out.cmds.jsonl [--sheet <图名>] --template template.dxf --save out.dxf --run`
（单次 `cadcraft-cli run` 含 N 条 `--cmd` 计 1 次调用；同场景 232 实体实测 1 次，≤10 通过）。
批量文本由 anchor 表坐标机械生成；执行后核对生成数 == 锚点项数（inspect 计数），
差一即停查（多为截断或坐标串行）。`--format scr` 另产无挂起 `.scr`（每 LINE 以空行退出，
末尾无多余空行；`circle` 等单步命令不加空行，见 Memory §3.1）。`pline` 一律显式 `width`
（隔墙 `0`，地坪宽线 `100`）。

### Step 4 联动 arch-review 边画边校（4 个检查点）

| 检查点 | 覆盖段 | 联动动作 |
|---|---|---|
| CP1 | S1+S2 | `review_drawing.py`（D5 预检先行，WARN 清零） + `inspect_drawing` + `render` 目检（带 `--spec --sheet <英文图名>`） |
| CP2 | +S3+S4 | 同上（D5 先行） |
| CP3 | +S5 | 同上（D5 先行） |
| CP4 | +S6+S7（终图） | 同上（D5 先行） + Render 自检表 R1–R6（arch-review SKILL §2） |

任一检查点 `FAIL`/`BLOCKED`（或 Render 任一项不通过）→ 停手修图，复验通过后才画下一段；
修图只改问题实体，不得重画已过段（防回归）。

### Step 5 MCP `save` 标准英文 DXF 至 `outputs/`

1. 存盘前先跑 `skills/arch-draw/gate1.py <当前图>`（画方自查：G1–G4 全过才存）。
2. `save outputs/<标准英文图名>.dxf`（图名见 TASK.md §2 映射；中文名文件一律拒收）。
3. 存盘后复核：`cadcraft-cli info` 零跳过零警告 + `gate1.py` 重跑 PASS。
4. 通过标准：文件在 `outputs/` 根下、英文名、G1–G4 全 PASS。

## 什么算过（通过标准 + 联动触发点 + 拦截条件）

- P-STEP：每步结束必须有脚本输出（PASS 行）或检查点记录为证；口头"画完了"不算过。
- P-CP：CP1–CP4 逐个放行；跳过检查点画下一段视为违规，回退重验。
- P-COUNT：script 批量生成数 == 锚点项数；inspect 图层实体归属 100% 标准图层。
- P-0MM：跨图轴网/标高线取自同一锚点表；一致性跑跨图 diff，不口头断言
  （仓库根执行；`anchor.json` 为 `build_anchor.py --out` 产物）：
  ```bash
  python3 .agents/plugins/arch-drafter/benchmarks/workshop-annex/draw-evidence/scripts/xdiff.py .tmp/anchor.json \
    ground-floor-plan=outputs/ground-floor-plan.dxf roof-plan=outputs/roof-plan.dxf \
    front-elevation=outputs/front-elevation.dxf rear-elevation=outputs/rear-elevation.dxf \
    gable-elevation-1=outputs/gable-elevation-1.dxf gable-elevation-2=outputs/gable-elevation-2.dxf
  ```
  每图机查 A-AXIS 归一集 vs 锚点期望集（含 applies_to 本图的无号轴）双向比对；
  `XDIFF: PASS`（6 图全过）才算过，任一漂移即 FAIL。夹具演示见
  `draw-evidence/`（xdiff-a/b 通过、xdiff-c-neg 准确拦截）。
- 拦截-1（停 + 修图复验）：validate/anchor/review 任一 FAIL/BLOCKED；生成数不符；杂层实体。
- 拦截-2（停 + 挂卡，不擅改）：spec 与画法矛盾（如沟宽 null 且 schema 无默认、F2 重算不符、
  斗无沟可落）；挂卡写明冲突项 + 实测值 + 候选项。图案缺 `.pat` 不拦截：
  按只画边界口径执行（S4），运行记录声明待投放。
- WARN 处理：WARN 不拦截，但须逐条入运行记录；运行记录按图落盘
  `run-<英文图名>.log`（脚本输出全文粘入）。升级判定不人工数记录，跑聚合命令：
  ```bash
  ls run-*.log >/dev/null 2>&1 || { echo "无运行记录"; exit 2; }
  for f in run-*.log; do
    { grep -hoE '\[WARN\] [A-Za-z0-9-]+' "$f" | sed 's/\[WARN\] //';
      grep -hoE '^\[[A-Za-z0-9-]+\] (WARN|PENDING-待实点)' "$f" | tr -d '[]' | awk '{print $1}';
      grep -c '! WARNING' "$f" | awk '$1>0{print "R5c"}'; } | sort -u
  done | sort | uniq -c | awk '$1==6{print "待修项:", $2}'
  ```
  同一检查 ID 在 6 份记录中全出现（计数==6）→ 升级为待修项：
  修 spec/画法/脚本口径后 6 图重验；计数<6 的 WARN 留记录备查。

## 自带脚本（随 skill 进版本）

- `build_anchor.py <spec> [--out anchor.json]`：P0 结构校验 + A1–A6 锚点归并/F2 复算/落沟检查/自动避让（P4：密集轴错位+注释 bbox）；
  输出 `ANCHOR: PASS/FAIL`，退出码 0/1/2。详见 `--help`。
- `batch_draw.py <spec> --anchor anchor.json --out out.cmds.jsonl [--sheet <图名>] [--template template.dxf] [--save out.dxf] [--run]`：
  P1 批量编译器，spec+anchor → 单次 run 的 `--cmd` JSON 行（或无挂起 `.scr`），覆盖轴网/_AXISO/_FZH/双线墙/标注文字（pline 显式 width）；
  输出 `BATCH: PASS/FAIL`（`--run` 时附 `RUN: PASS 1 次调用`），退出码 0/1/2。详见 `--help`。
- `gate1.py <drawing.dxf>`：G1 零杂层 + G2 零跳过 + G3 标注样式 + G4 图层属性；
  输出 `GATE1: PASS/FAIL`，退出码 0/1/2。详见 `--help`。
- `.tmp/` 只留运行痕迹（anchor.json 副本、log、png），不放脚本。

## F2 注释写法规范（A3 复算机读格式）

- 规范写法：`# calc F2(start,step,n)` 紧贴其 item 段上方（`instances:` 行尾或紧上一行）；
  多组公式写同一注释（`# calc F2(...) + F2(...)`），item 按公式顺序连续排列。
- calc 项必须连续紧邻；`# user` 实测项另起段落（空行隔开），不得混在 calc 段内。
- 兼容旧笔法（`F2(...) calc`、`F2 排1(...)/排2(...)`），但新 spec 一律用规范写法。

## `.pat` 投放接口

- 位置与命名：`assets/patterns/arch-drafter.pat`（单文件多图案；须定义 mapping-schema §5.4
  所列真图案名，源名原样保留，新增 `ARCH_INSL`/`ARCH_WAVE`）。
- 加载：`hatch {patternFile: "assets/patterns/arch-drafter.pat", ...}` 或
  `hatch.patterns {file: ...}` 预加载；scale 取 mapping §5.4 各图案源实测 scale。
- 验证：加载后画 sample 边界 hatch → render 目检 + R4 口径（1000 框线数差 ≤2）即 ACCEPT。
- 缺图案时：只画精确边界（多段线闭合环，落对应图层），不套用任何近似图案
  （错图案≈编造）；运行记录逐项声明待投放；投放后按边界画 hatch + 真图案，复验 R4。

## 覆盖面（画什么 / 不画什么 + 判定方法）

画（prompt-schema v0.5.0 七域内 + mapping 有画法）：
单栋单层工业建筑——轴网/标高/房间/外墙+保温/隔墙/幕墙（§4 四块）/
门窗（有块洞口 + 百叶 `paint_spec`）/屋面坡度（triangle 三角 + leader 箭线，P2）+ 斗/管/口/直线沟（含 center 内天沟）/
VRF + 冷媒管/洁具（七块）/留洞/散水地坪/图题注记；图元限 24 层/22 块（P3 加 A-FRAM-STD）/
ZYWK + 446.25/标注族 `_TCH_ARCH&&50/100/150/200`（按 scale 取项，P3）/引擎内置填充；插入 rotation 按 spec（R8）。
多层 `floors[]` 与分区 `roof_zones[]` 为 P2 骨架：收敛建模，绘图暂按单层+默认区执行（多层几何后票），不记"未覆盖项"。

不画（超覆盖面 → 运行记录"未覆盖项"，逐条记理由，不硬画）：
多层/曲面/斜轴网/异形沟（只画直线沟）/线画洞口编号（DFR-1 类无块洞口，
待 schema 扩展）/新块新层/真图案未投放的 hatch（只画边界，T8）。
验收任务的实例补充几何（SUP 表：墙体分段/线窗/条带/坡道/散水线/注记坐标等）
按 SUP 表绘制，不记"未覆盖项"（SUP 系实例数据通道，与 spec 同源）。

判定方法（脚本优先，检查表兜底）：
1. `validate_spec.py` 报 R4"未定义字段" → 超面（机判）。
2. 块名未命中 template 22 块 → R5 拦截 → 超面（机判）。
3. 上两条皆过但 mapping §6 无画法 → 人工三问（prompt 有字段？mapping 有块？
   §6 有画法？任一无 → 未覆盖项，记哪一问挂住）。

## 回退与边界

- 同一错误连续 3 次即停，见 rules/AGENTS.md §5 红线。
- 超出覆盖面（见 §覆盖面）：只画覆盖面内项，超面逐条记"未覆盖项"，不硬画。
- 模板/映射/契约三者冲突时停手挂卡，不得自选口径；版本以各文件头 `version` 行为准。

## OpenAI/Codex 版接线说明（封装层，非业务内容）

- 资源根 `<root>` = `.opencode/openai-skills/arch-drafter/`（权威副本，canonical：
  本交付的唯一权威落点，与源插件 `.agents/plugins/arch-drafter/` 1:1 镜像，
  见 `<root>/FILEMAP.md`）。本文相对路径两类基准分开解析，分清来源：
  ① `<root>` 相对：正文中 `assets/...`、`rules/...`、`benchmarks/...`、
  `skills/arch-grill/...`、`skills/arch-review/...`（自 `<root>` 起算）；
  ② SKILL.md 同目录相对：`../memory/drafting-experience.md` 即
  `<root>/skills/memory/drafting-experience.md`（自本文件所在目录起算）。
  本技能自带脚本三件（均与本 SKILL.md 同目录，**没有** `validate_spec.py`）：
  `build_anchor.py` / `batch_draw.py` / `gate1.py`，以同目录路径执行（如
  `python3 <本目录>/build_anchor.py <spec> --out anchor.json`）。
- 正文路径指针修正（仅指针，不动正文）：正文「通过标准」`xdiff.py` 命令写的是
  源路径 `.agents/plugins/arch-drafter/benchmarks/.../xdiff.py`，与上条
  「不写回源插件路径」不一致属正文历史路径；执行时改指镜像内同路径
  `<root>/benchmarks/workshop-annex/draw-evidence/scripts/xdiff.py`。
- MCP 接线边界：唯一源定义为仓库根 `opencode.json`（`cadcraft-cli mcp`，
  stdio；server 名 `cadcraft`）。Codex 不读 `opencode.json`：Codex 侧注册
  步骤见 `<root>/README.md`「Codex 侧 MCP 注册（未实测）」一节，与同一
  `cadcraft-cli mcp` 命令同源，不另立第二套接线文件；该注册在真实 Codex
  会话中未实测（见 `<root>/RUNLOG.md` §8）。`<root>/mcp_config.json`、
  `plugin.json` 仅作存档出处，在任何环境都不生效。
- 存量复用：经 MCP 调用 `cadcraft_*` 工具时，复用存量 skill
  `.opencode/skills/cadcraft/SKILL.md` 的工具约定（只读引用，不复制第二份；
  该存量 skill 在 Codex 环境的发现/加载未实测，见 `<root>/RUNLOG.md` §8）。复用约定本体不动。
- 发现已实测、加载未测：Codex 发现根为仓库 `.codex/skills/<name>/`、
  `.agents/skills/<name>/`、`$CODEX_HOME/skills/<name>/`；symlink 进发现根
  后 `codex debug prompt-input` 已实测列出本技能（证据见 `<root>/RUNLOG.md`）。
  在真实 Codex 会话中触发 `$<name>` 自动加载本技能未实测，不作断言。
  安装命令见 `<root>/README.md`。

- 本技能在 `<root>` 内的资源：`<root>/assets/template.dxf`、
  `<root>/assets/mapping-schema.json`、`mapping-schema.md`（即
  `<root>/assets/mapping-schema.md`）、`<root>/assets/prompt-schema.yaml`、
  `<root>/assets/prompt-schema.md`、`<root>/rules/AGENTS.md`、
  `<root>/skills/memory/drafting-experience.md`、
  `<root>/benchmarks/workshop-annex/`；自带脚本 `build_anchor.py` /
  `batch_draw.py` / `gate1.py` 与本文同目录（无 `validate_spec.py`，勿误引）。
  联动审查为独立技能 `arch-review`、访谈为独立技能 `arch-grill`（各自发现、
  各自加载，已实测发现、会话加载未测，见上）。
