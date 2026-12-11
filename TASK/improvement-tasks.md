# arch-drafter Plugin 改进与提效任务清单（对照 TASK.md）

> 对比基线：仓库根目录 `TASK.md`（Phase 0–5 目标与四维门禁）vs 真实项目实例（`氧气压缩机厂房 - 屋顶平面图`，232 实体）端到端实测暴露出的瓶颈与缺口。
>
> 交付状态（2026-12-11）：P1–P7 全交付（分支 `openchamber/cadcraft-p1-p7`，证据见 `benchmarks/workshop-annex/p*-evidence/`；P6 5 规范哥 B 渠道到货已投放关账，见 `p6-library-evidence/source-survey.md` §4）。本清单为问题与任务定义原文，保留备查，不追踪状态。

---

## 一、实测遇到的问题汇总

1. **MCP 单实体往返过多，出图效率低**：绘制 232 个实体（24 `_AXISO` + 36 `_FZH` + 19 `leader` + 24 `dimaligned` + 31 `text` 等）触发了 140+ 次独立 `execute` 调用；`script` 对交互式空行/命令重入（如 `circle` 多空行重入、`line` 少空行挂起、`pline` 默认 `const_width=1.0`）敏感，导致高密度图元未能像 `TASK.md` §4/§6 预期那样一键批量下发。
2. **Schema 对真实工业厂房覆盖面偏窄**：`prompt-schema v0.4.0` 仅面向单层、单 `roof_type`、仅支持 `5%/0.5%` 三角坡度，无法直接建模本次遇到的**地上 2 层高低跨**、**分区上人/不上人/检修屋面**、**`leader` 箭线式坡度（`10%`/`2%`/`1%`）**与**无实测坐标时按图面标注引线定位**。
3. **多比例标注样式与 `gate1`/`review_drawing` 硬编码冲突**：`prompt-schema` 允许 `1:50`/`1:100`/`1:150`/`1:200`，但 `template.dxf`、`gate1.py` G3 与 `review_drawing.py` D4 均写死校验 `_TCH_ARCH&&150`；实际按 `1:100` 出图时缺乏自动匹配的比例标注样式族。
4. **密集轴号气泡缺乏自动避让算法**：`build_anchor.py` 未处理相邻轴距 `< 1200 mm`（本例 `580/510/600 mm` 变形缝双轴）时 `_AXISO`（Ø1200）气泡碰撞问题，需人工手算错位点与折线引出。
5. **文字重叠靠终图目检才发现，返工率高**：本例在 CP3/CP4 `render` 阶段先后发现 `出屋面` 与 `变形缝` 交叉、`15.000` 与 `翻边 H=700` 重叠，需查句柄 `erase` 重画；缺乏画前/存盘前文本包围盒碰撞预检。
6. **`library/` 规范库与检索效率不完整**：除已投放 `GB 50016-2014.md` 外，其余 5 槽位仍为 `missing`；`review_spec.py` 对 `GB 50016` 命中 24+ 行后仍需人工从长文查找表 3.1.1/3.3.1，且在 `r6_waiver` 豁免 0 门窗时 `C1` 仍输出冗长疏散门证据。
7. **`leader` 箭头与图框未模板化**：`leader` 箭头 `500` 需每次手工临时下发 `dimstyle.overrides` 再 `clear`，且 `template.dxf` 缺少通用参数化图框/图签块。

---

## 二、改进与提效任务清单（按优先级排序）

| 编号 | 优先级 | 对应 TASK.md 章节 | 改进任务 | 预期收益 |
|---|---|---|---|---|
| **P1** | P0 | §4 Phase 4 / §6（高密度批量绘图） | **开发 MCP 批量命令编译器（`skills/arch-draw/batch_draw.py`）**：基于 `anchor.json` 生成经验证的无挂起 `.scr` 脚本或调用 `cadcraft-cli run` 批量传入 `--cmd` JSON 行，覆盖轴网、`_AXISO`、`_FZH`、双线墙、批量标注与文字（默认 `pline` `width=0`）。 | 将单图 140+ 次 MCP 调用压缩至 **≤10 次**，消除空行挂起与漏写错位。 |
| **P2** | P0 | §4 Phase 2 / Phase 5（Schema 泛化） | **升级 `prompt-schema` 至 v0.5.0**：①支持 `roof_zones` 分区屋面（每区独立 `elevation_m` 与 `roof_type`）；②`slopes[]` 支持 `style: leader \| triangle` 及 `arrow_size`；③支持多层 `floors[]` 骨架与 `openings.r6_waiver` 标准化写入 `arch-grill/SKILL.md` 与 `prompt-schema.md`。 | 覆盖多跨高低差、检修/上人混合屋面与常规工程箭线坡度图，减少“未覆盖项”退化。 |
| **P3** | P1 | §4 Phase 1 / §5 门禁一（多比例与模板） | **扩展 `template.dxf` 多比例标注族与引线样式**：在模板中预置 `_TCH_ARCH&&100` / `_TCH_ARCH&&150` / `_TCH_ARCH&&200`、专用 `leader` 样式（箭头 500 随比例联动）及标准图框块；同步改造 `gate1.py` G3 与 `review_drawing.py` D4 按 `drawing_scale` 动态校验。 | 真正支持 `1:100`/`1:200` 等比例出图，免去每次手调 `dimstyle.overrides` 与手画图框。 |
| **P4** | P1 | §4 Phase 4 / §5 门禁一（0mm 锚点表） | **增强 `build_anchor.py` 自动排版计算**：①对相邻轴距 `< 1.2 × 1200 mm` 的轴对自动生成错位 `bubble_at` 与折线引出点；②支持基于字高与字符数估算注释/引线落点避让区间。 | 消灭密集变形缝轴号重叠，减少绘图时的坐标人工换算。 |
| **P5** | P1 | §4 Phase 3 / §5 门禁三（边画边校） | **在 `review_drawing.py` 增加“文本 bbox 碰撞预检”（Tier D5）**：读取 `texts` / `entities` 计算文字近似包围盒并检测与文字、轴线、图元框的交叉，在 `render` 前自动告警并标出冲突句柄。 | 把文字压线/重叠拦截提前到毫秒级脚本阶段，大幅减少 `render → 查句柄 → 擦除重画` 返工。 |
| **P6** | P2 | §4 Phase 3 / §6（`library/` 按需检索） | **完善 `library/` 规范库与 `review_spec.py` 联动**：①补齐 `GB/T 50001`、`GB/T 50104`、`GB 51245`、`GB 50345`、`GB 50033` 投放；②在 `index.yaml` 为 `GB 50016` 增加 `表3.1.1`、`表3.3.1`、`助燃气体` 等高频核心表关键词；③当 `openings.r6_waiver` 非空时，`C1` 自动转为 `SKIP-豁免` 并提示关联楼层复核。 | 减少人工翻查长规范文档时间，缩短 `arch-review` 人工比对耗时。 |
| **P7** | P2 | §4 Phase 0 / `plugin.json` | **补齐插件元数据（`assets/logo.svg`）**：消除 `agy plugin validate --strict` 的 `no logo` 提示。 | 插件元数据 100% 完整，无任何提示信息。 |

---

## 三、法国BESS实测新问题汇总（2026-12-11，只增不改：一、二原文不动）

> 基线：法国单层BESS `75×40=3000㎡` 1:200 6图（`ground 147/roof 62/front 94/rear 66/gable 37×2`）＋合图（6 inserts）。条目按症状→原因→本次修复→规则书写。

8. **`xdiff.py` 写死workshop 16轴，法国6轴直接KeyError**：症状：`xdiff.py bess-anchor.json ground=… roof=… front=…` 平面两图`P-0MM PASS（9轴一致）`，立面`KeyError: '18'`中断；原因：`expected_std()` 按SUP-AXIS verbatim硬编码（16轴含`18`、缺`9/10/12/13`竖线、立面仅`{1,11,18}`＋缝轴、后立面`105000-x`镜像）；本次修复：立面判`XDIFF-不适用`＋单锚点表＋分图`D3`替代（9/9、6/6、2/2）；规则：见P8。
9. **`batch_draw.py` 三处写死与三漏画**：症状：法国200墙被画成300（`S y100/-200`）、外天沟画进室内（`y100/500/39500/39900`）、`CW-ENT`与12立管缺失、10樘`FACADE`高窗误插首层平面；原因：`WALL_THICK=300`常量、外沟套内沟公式`base±w/2`、不覆盖`curtain_walls`/`downspouts`、不按`--sheet`过滤`wall_ref=FACADE`；本次修复：首层擦10高窗＋4沟线重画8墙200/外沟室外/12圈/1入口，屋面擦85留37，立面擦121重画；规则：见P9。
10. **`A-FRAM-STD` 属性D5残留（6×1）**：症状：6图`D5 WARN`全是同一`3D5E`自碰撞（`Hall…×Plan…`），目检三题实际可读；原因：块属性纵向1000间距 vs 字高750/1050/750，D5左基线近似算出50mm重叠，实际居中不重叠；本次修复：交付6图保留WARN＋注明接受，合图副本擦块重画定制框题（gaps 450/250mm）得`D5 6×0`；规则：见P10。
11. **D5最小gap（44–154mm）≠视觉可读gap**：症状：南签交错到154mm gap后D5清0，但1:200 PNG里仍挤成绿团（0.2–0.8mm纸面）；原因：D5只判bbox零交叠，1:200下小于2mm纸面的行距视觉仍粘连；本次修复：合图南签拉到654/454mm（2–3mm纸）、高程拉到795mm（4mm纸）；规则：见P11。
12. **B11阈值3000挡住法国标准4000/6000**：症状：`SD 4000×5`＋`HW 6000×2`报`B11 FAIL`致`RESULT: BLOCKED`；原因：阈值＝workshop源极值2400＋裕度，法国`sectional 4.0m`＋窗带`6.0m`是标准做法；本次修复：运行记录`B11 WAIVE`（ID＋用户原话＋2026-12-11）凭记录放行，脚本仍exit 1；规则：见P12。
13. **Tier C无`SKIP-不适用`状态**：症状：`library/` 6 GB全present，法国项目被迫`C1/C2/C4/C5 NEEDS-REVIEW`（34/34/16/13行GB命中）；原因：状态机只有待规范/损坏/扩展/豁免，present即NEEDS-REVIEW；本次修复：`.tmp/empty-lib(codes: [])`跑出`SKIP-待规范×5`再批注`SKIP-不适用（法国项目，用户同意）`；规则：见P13。
14. **CLI图片固定2400×1600不满足3000长边**：症状：`convert/--export` PNG长边2400＜3000，且CLI无`render`子命令调`monochrome.ctb`白底；原因：CLI尺寸写死，`plot_style/window/width/height`只在MCP `render`有；本次修复：`execute→tools.cadcraft.render {width:3200,height按框比,path,[plot_style,background],[window]}`出26张3200；规则：见P14。
15. **房名长串＋包络重叠同点碰撞**：症状：`R06/R07a`同包络`2-3/A-B`同点`[22500,10000]`、`R03/R04` 27字≈14m在15m间距交叠、`A6-annot WARN 11对`；原因：南条8m/北条6m无轴线，包络只能写20m的`A-B/B-C`，中心落错区；本次修复：DXF缩短码（≤10字≈5m）＋移条带中心（`R05[7500,4000]/R06[20000,4000]/R07a[26000,4000]/R07b[67500,37000]`、`R01-R04 y→20500`避B轴）；规则：见P15。

---

## 四、后续改进任务候选（P8+，只增不改：P1–P7原文不动）

| 编号 | 优先级 | 对应 TASK.md 章节 | 改进任务 | 预期收益 |
|---|---|---|---|---|
| **P8** | P1 | §5 门禁一（P-0MM跨图一致） | **`xdiff.py` 通用化**：`expected` 改从`anchor.json`＋`spec`按`--sheet`类别推导（平面：数字全集＋字母全集；正/后：数字全集＋`y_lines_mm.front/rear`横线；山墙：`{A,C}`＋横线），SUP-AXIS verbatim降为`--profile workshop`显式选项，缺省通用口径。 | 法国6轴/任意轴网立面不再`KeyError`，`XDIFF: PASS`可跑全6图。 |
| **P9** | P0 | §4 Phase 4（批量绘图） | **`batch_draw.py` 补参与分图过滤**：①`WALL_THICK`改读`spec`墙厚（缺省300兼容）或`--wall-thick 200`；②外沟`along=south/north`放室外（`S -w/0、N 40000/40000+w`，以外皮为准）并加`--gutter outside/inside`；③覆盖`curtain_walls`（`insert`照`block/scale/rotation`）与`downspouts`（`circle r150` at spec）；④`--sheet`为`ground/roof`时跳过`wall_ref=FACADE`插入（FACADE只进立面）。 | 法国200墙/外沟/入口/立管/高窗一次批量正确，免去首层31擦、屋面85擦。 |
| **P10** | P2 | §4 Phase 1（模板）/ §5 门禁三 | **`A-FRAM-STD` 属性防D5**：二选一——①模板改属性纵向1000→1500+（`PROJECT/TITLE/SCALE` gaps≥500mm，D5左基线亦过）；②`review_drawing.py D5` 跳过同一`A-FRAM`句柄的属性间碰撞（注明模板居中不重叠，限`3D5E`类自碰撞）。 | 6图`D5 WARN 1` frame残留归零，无需合图式擦块重画。 |
| **P11** | P1 | §4 Phase 3 / §5 门禁三（D5） | **D5双档：`D5-clear`＋`visual-clear`**：`D5`保留0mm拦截，新增`D5V`按1:200纸面≥2mm（≥400mm模型，签行距≥500mm）报`VISUAL-WARN`并给建议行距；初方要求`D5V`清零才`render`。 | 南签44–154mm类“机过视粘”在脚本阶段被拦，不再靠PNG返工。 |
| **P12** | P2 | §4 Phase 3（Tier B阈值） | **B11阈值项目profile化**：`review_spec.py`加`--profile workshop(3000)/industrial(6500)`（或读`spec`国别/业态扩展字段），`industrial`放行`sectional 4000`＋窗带`6000`，`WAIVE`流程保留给超profile项。 | 法国标准门窗不再每次`BLOCKED→WAIVE`，阈值与源规律解耦。 |
| **P13** | P2 | §4 Phase 3（Tier C门控） | **Tier C加`SKIP-不适用`**：`review_spec/review_drawing`加`--not-applicable GB50016,GBT50001,…`（或`--library-root`空库时自动转），输出`SKIP-不适用（<项目国别>，<确认人> <日期>确认）`，不再复用易误读的`SKIP-待规范`。 | 法国/非中国项目Tier C一键合规跳过，记录自解释。 |
| **P14** | P2 | §6（渲染与证据） | **图片尺寸打通**：二选一——①`cadcraft-cli convert/--export`加`--width/--height/--plot-style/--window`（与MCP `render`同参）；②文档固化“MCP `render {width:3200,height按框比,plot_style,window}` 26张流程”（`SKILL.md`＋`drafting-experience`已记，本任务负责CLI或文档二选一关账）。 | 长边≥3000＋白底＋按窗居中不再靠试错发现CLI不够。 |
| **P15** | P2 | §4 Phase 2/Phase 4（房名） | **房名短码＋包络重叠预警**：`build_anchor.py A6`加①`rooms[].bounds`两两重叠`WARN`（列重叠对，如`R06/R07a`）；②房名`len×0.7×h`超包络宽60%时建议短码（`R## ＋面积`）＋条带中心（南条`y4000`/北条`y37000`类启发）；`batch_draw.py`房名支持`--short-labels`。 | `A6-annot 11对`类房名碰撞在锚点阶段即被短码＋移位消掉。 |
