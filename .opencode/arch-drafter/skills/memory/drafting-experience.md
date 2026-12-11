# arch-drafter 实战经验 Memory（氧气压缩机厂房·屋顶平面图复盘）

> 沉淀自 2026-12-11 真实图纸（`氧气压缩机厂房 - 屋顶平面图`，232 实体，`GATE1: PASS`、`review_drawing: PASS`）端到端流程。
> 适用：`arch-grill`、`arch-draw`、`arch-review` 三技能执行时作为避坑与提效参考。

---

## 1 需求访谈与规格建模（arch-grill）

1. **读图闭环核对尺寸链**：拿到参考图片先核对分跨之和与总尺寸是否闭合（如底部 `6000×4 + 580 + 6000×3 + 510 + 12000 = 55090`，顶部 `6580 + 6000×3 = 24580`），主动向用户确认缺号（如缺 `11/12` 轴、`5` 轴）及端头小尺寸（`500`/`300`/`650`）是否属于轴网还是落水管定位。
2. **0 门窗豁免闭环（R6）**：当用户明确提出豁免门窗（如纯屋顶图、纯墙体构筑物）走 0 门窗设计时，必须将用户确认的豁免理由写入 `openings.r6_waiver`（P2 起格式标准化`理由，用户YYYY-MM-DD确认`；P6 起 `review_spec.py` C1 转 `SKIP-豁免`），`validate_spec.py` 会输出 warning 并放行 R6，使 `review_spec.py` 与 `build_anchor.py` 的 P0 阶段不被阻断。
3. **无独立保温层的选填 map 口径**：`exterior_walls[].insulation` 内部 `material` 为必填；当墙体为自保温材料（如蒸压加气混凝土砌块）无单独保温层时，应**省略 `insulation` 键**，不可写 `insulation: {}`（否则触发 R2 缺键报错）。
4. **超覆盖面与未实测点位诚实隔离**：缺乏精确坐标的排水点位以及空库下无法落笔的规范通用文字，一律置 `[]`/`null` 并记入运行记录“未覆盖项/待定项”，严禁脑补坐标与条文。（P2 起多层 `floors[]`、分区 `roof_zones[]`、箭线坡度 `slopes[].style=leader` 已纳入 `prompt-schema v0.5.0`，按新契约建模，不再置空；本条 `[]/null` 仅适用于仍超覆盖面项。）

---

## 2 规范校核与人工比对（arch-review）

1. **国标库交叉物理常识复核**：`library/` 放入 `GB 50016-2014.md` 后，`C1`/`C2` 从 `SKIP-待规范` 变为 `NEEDS-REVIEW`。校核 `C2` 时不仅核对表 3.3.1（类别×耐火×层数/面积矩阵），还应同步反查表 3.1.1 的物质火灾危险性定性（如“氧气”属助燃气体，表 3.1.1 列为乙类；若用户输入丙类，必须在运行记录主动提示用户复核工艺介质）。（P6 起三词已收录 `index.yaml` 高频定位词，直查命中。）
2. **终图双背景渲染目检**：除暗底（CAD 画布）外，必须同时用 `render {plot_style: "monochrome.ctb"}` 渲染白底出图效果，文字压线与重叠在白底高对比度下最容易暴露。

---

## 3 CADCraft MCP 绘图技巧（arch-draw）

1. **`execute` vs `script` 命令选型与防挂起**：
   - `script` 中 `line`/`pline` 需在命令末尾加空行退出，但 `circle`/`rectang` 等单步参数命令结束后加空行会重复触发上一个命令导致报错。纯批量直线可用 `script`（结束前必须检查 `state.running == null`）；多段线、圆、带属性图块、引线、文字、标注优先用 `execute` JSON 调用。
   - `pline` 调用时显式传入 `width: 0`（默认会带 `const_width: 1.0`，在大图缩放下渲染过细发虚）。
2. **密集轴号气泡错位避让**：当相邻轴距 `< 1200 mm`（气泡直径 `1200`）时，`_AXISO` 必须沿外引方向错位（中心距建议 `≥ 1400 mm`）并用折线引出线连接网格端，防止轴号圆重叠。（P4 起 `build_anchor.py` A6 自动执行：`< 1440 mm`（1.2×1200）贪心分层 + 簇走廊折线，本条手工口径仅作原理参考，坐标以 `anchor.json` 为准。）
3. **`leader` 箭头大小 500 的设置与必须复位**（1:150 实例；P3 起按 scale 取族内对应项与箭头 167/333/500/667，`batch_draw.py` 已自动联动）：
   - 画 `leader` 前通过 `dimstyle.overrides {DIMASZ: 500, DIMLDRBLK: ""}` 生效（不直接改动 `_TCH_ARCH&&150` 样式定义，确保 `gate1.py` G3 与 `review_drawing.py` D4 通过）。
   - **关键**：所有 `leader` 画完后，必须立即执行 `dimstyle.overrides {clear: true}` 恢复 `_TCH_ARCH&&150` 的 `_ArchTick`（150）设置，再执行 `dimaligned`/`dimlinear` 尺寸标注。
4. **内置 `LINE` Hatch 比例选择**：对大跨度屋面（如 `55m × 21m`）使用内置 `LINE` 图案画立边/瓦楞线条纹时，`scale: 150` 会过密成实心灰块，调至 `scale: 1500` 才清晰可辨。
5. **精确句柄修改防误删**：发现文本重影或压线需要微调时，先用 `query_entities` 查询对应图层的精确 `handle` 与文本内容再 `erase`，禁止按创建序号推算句柄。

---

## 4 法国BESS 3000㎡·6图1:200复盘（2026-12-11，只增不改：§1–§3氧气原文不动）

> 沉淀自法国单层BESS生产车间 `75.0×40.0=3000㎡` 初步方案（6图1:200：`ground 147`/`roof 62`/`front 94`/`rear 66`/`gable 37×2`，`GATE1 6×PASS`、`review 6×PASS`、`D5 6×1 frame残留→fixed 6×0`、合图 `bess-combined-6sheets.dxf 6 inserts D5 0`、PNG 3200长边×26张）。
> 条目按症状→原因→修复→规则书写；`outputs/` 交付物不动，固定副本放 `.tmp/fixed-*.dxf`。

1. **法国6轴 vs `xdiff.py` 写死16轴**：症状：`xdiff.py .tmp/bess-anchor.json ground=… roof=… front=…` 前两图 `P-0MM PASS（9轴一致）`，立面报 `KeyError: '18'` 中断；原因：`expected_std()` 按workshop SUP-AXIS verbatim硬编码（数字16轴含`18`、缺`9/10/12/13`竖线、正/后仅`{1,11,18}`＋缝轴、后立面`105000-x`镜像），法国`1-6/A-C`无`18`直接KeyError；修复：ground/roof保留`XDIFF PASS`证据，立面判`XDIFF-不适用`记入运行记录，改用单锚点表（同一`bess-anchor.json`）＋分图`D3`（ground/roof 9/9、front/rear 6/6、gable 2/2）证明无漂移；规则：非workshop轴网跑`xdiff`前先看`--help`是否含SUP-AXIS verbatim字样，含则只对平面图跑（或不跑），立面一律`XDIFF-不适用`＋`D3`替代，禁止为过xdiff改轴网。
2. **`A-FRAM-STD` 模板残留D5（6×1）**：症状：6图`D5 WARN 1处`全是 `3D5E:Hall de production BESS - Fran × 3D5E:Plan du XXX`（同一句柄自碰撞），`render` 目检标题三行实际可读无重叠；原因：模板块属性`PROJECT/TITLE/SCALE`纵向1000间距 vs 字高750/1050/750，`D5`左基线近似算出`TITLE`顶（`-6000+1050=-4950`）与`PROJECT`底（`-5000`）重叠50mm，实际属性居中/右对齐并不重叠，属估算残留；修复：交付6图保留`WARN 1`＋运行记录注明“模板残留、目检可读、接受”；合图固定副本擦除`3D5E`重画定制框＋三题放右下`y fy0+3000/1500/500`（gaps 450/250mm），`D5 6×0`；规则：`D5`唯一残留是同一`3D5E`自碰撞且三题目检可读时可接受WARN放行；凡要求`D5 0`的交付必须走“擦块体重画框题”流程，禁止调模板块定义。
3. **W-OFF堆叠：D5-clear（44–154mm）≠视觉可读**：症状：首层南签`D-01[2000,-590]`与`W-OFF[750/2250,-590]`、`W-OFF`邻距1500 vs 字宽1560（60mm交叠）被D5报8处，交错到`y -590/-1190/-1790`后D5清0，但PNG里仍挤成绿团（44–154mm≈0.2–0.8mm纸面）；原因：D5只判bbox零交叠，154mm即放行，1:200下小于2mm纸面的行距视觉仍粘连；修复：合图副本南签拉到三层`-2500/-3600/-4500`（gaps 654/454mm≈2–3mm纸面）＋`D-02 x13000→12500`避泡（150→650mm），前立面南签`2790/3300/4000`（510–700mm）保持，`D5 0`＋PNG分行可读；规则：初方注记排版用两档——`D5-clear`（0mm放行）＋`visual-clear`（行距≥500mm≈2.5mm纸@1:200才算可读）；凡`--help`外的新签冲突先按500mm+拉行距，D5只是下限。
4. **注记压轴线/框：高程西移795mm档**：症状：4立面高程`-0.150[−2500,−150]`与`+-0.000[−2500,0]`纵向375mm重叠、且`x −2500→72`框压住`x=0`轴线与西墙（D5 text-text＋text-axis＋text-entity三连报）；原因：四高程同`x=-2500`一列，`-150/0`与`9500/10000`两对各差150/500mm小于字高525＋字宽2200–2572；修复：`-0.150/+9.500 x−7000→−7500`（与`+-0.000/+10.000 x−4500`拉开795mm≈4mm纸，轴0/墙0外2428mm+），`D5 4×0`；规则：同列高程注记必须交错两列（列距≥字宽＋500mm），且列框与最近轴线/墙线留≥2000mm净距；立面高程一律按此两列口径落笔。
5. **6合1定制居中框做法（INSERT文件块）**：症状：6原图框`A-FRAM-STD@[-8000,-8000]`（126×89m）装不下合图内容（首层含卡车/摘要达110×59m且南摘`-16500`/西车`-15000`框外）；原因：原框按单图居中，合图6幅需各自独立居中＋互不重叠；修复：固定副本擦`3D5E`重画定制框（内容＋10m sides/5m top-bottom：ground 130×69m `x[-25000,105000] y[-21500,47500]`、roof 99×58m、前/后102×28.5m、山墙67×28.5m）＋内框1500＋右下三题（450/250mm gaps），再`template + 6×INSERT {.tmp/fixed-*.dxf @ (0,0)/(150000,0)/(300000,0)/(0,100000)/(150000,100000)/(300000,100000)}`（150m列/100m行，24–71m gaps）得`bess-combined-6sheets.dxf`（6 inserts/28 blocks/0 skip）；规则：合图一律“固定副本（`.tmp/fixed-*`）＋文件块INSERT＋定制居中框”，原`outputs/`6文件SHA不动；`INSERT`必须走`command_line`脚本（`INSERT→文件→点→X→Y→rot`六行，`insert {name: path}`报`Block not found`），每`INSERT`的Y scale必须显式`1`（给`0`报`Value must be nonzero`且只建块定义不落插入）。
6. **Tier C-SKIP法国口径（empty-lib）**：症状：`library/` 6 GB全`present`，法国项目跑`review_spec.py`得`C1/C2/C4/C5 NEEDS-REVIEW`（GB命中34/34/16/13行），误导用中国防火/节能/屋面条文审法国厂房；原因：`review_spec.py`状态机无`SKIP-不适用`（只有`SKIP-待规范/损坏/扩展/豁免`），`present`即`NEEDS-REVIEW`；修复：`mkdir -p .tmp/empty-lib`＋极简`index.yaml(codes: [])`跑`review_spec.py --library-root .tmp/empty-lib`得`C1/C2/C4/C5/C6 SKIP-待规范×5`，运行记录批注`SKIP-不适用（法国项目，用户2026-12-11同意）`，`review_drawing.py`同理（`C3 SKIP`）；规则：凡非中国项目且`library/`仅有GB，一律用`--library-root`空库跑出`SKIP`再人工批注`SKIP-不适用`，禁止把GB命中行当法国结论，法国合规由负责人/BE承担。
7. **B11-WAIVE法国口径（4000/6000 vs 3000）**：症状：`review_spec.py` `B11 FAIL` 7项（`SD-01..05=4000`、`HW-S/HW-N=6000`超`(0,3000]`），`RESULT: BLOCKED`挡住开画；原因：B11阈值3000＝workshop源极值2400＋裕度，法国工业`sectional 4.0m`＋高侧窗带`6.0m`是标准做法；修复：运行记录写`B11 WAIVE`（检查ID＋用户原话“sectional 4.0W×4.5H共5樘、南北各5樘6.0m宽、准许开画、模糊处选标准项”＋日期2026-12-11），引`arch-review §5.3/§6`（用户spec优先于Tier B源规律），脚本仍exit 1、凭记录放行绘制；规则：Tier B源规律值与用户明确指定的外国标准冲突时，用户spec优先转`WAIVE`（须原话＋日期＋ID），脚本永不自转，`WAIVE`仍exit 1须调用方显式放行。
8. **浏览器源input-only记录法（QF-2）**：症状：法国ICPE/排烟/RE2020做法不明，不能臆测条文号；原因：`library/`无法国规范，`prompt-schema`默认全系中国workshop值（D1戊类/D2二级/D3 1:150等）；修复：`websearch`三组关键词（`ICPE 1510/2926 lithium`、`desenfumage R4216-13..16`、`RE2020 industriel 1er mai 2026`）只记URL＋日期＋命中行摘要入`NOTE §9`与运行记录，设计输入写“`classement ICPE selon quantites, dossier par specialiste`”“`des enfumage/CVC par BE`”“`thermique par BE`”，`building_class/fire_rating`省略（N/A注释）走`SKIP-不适用`；规则：无库规范一律“搜索→URL＋日期＋原文摘要→记为BE输入”，spec/图纸只写`par BE/selon quantites`类转交语，严禁把搜索命中行号写成设计结论的条文号。
9. **固定副本策略（原文件不动）**：症状：合图要改框改签，但派活要求`outputs/`旧6文件不动；原因：直接在`outputs/*.dxf`上`--in-place`会改SHA丢验收结论；修复：`cadcraft-cli run outputs/<orig>.dxf <fix cmds> --save .tmp/fixed-<orig>.dxf`（读原存新，原SHA`b7a5469a/6e74c923/ff73a59c/0a0f1718/3ef18b13/738527d6`终验match），合图只INSERT固定副本；规则：凡“旧不动＋新排版”一律读`outputs`写`.tmp/fixed-*`再INSERT，终验必跑`sha256sum outputs/*.dxf`对交付SHA。
10. **FACADE误插平面＋batch三漏（墙厚/幕墙/立管）**：症状：`batch_draw.py`给6图各122实体，但南北高窗10樘`FACADE [x,6750]`被插进首层平面（压R01/R02）、南墙厚画成300（`y100/-200`）非200、外天沟画进室内（`y100/500/39500/39900`）、`CW-ENT`与12立管全缺；原因：`batch`不分`--sheet`过滤`wall_ref=FACADE`、墙厚`WALL_THICK=300`写死、外沟按内沟公式`base±w/2`居中、不覆盖`curtain_walls`与`downspouts`；修复：首层擦`3D2A-3D33` 10高窗＋`3D49-3D4C` 4沟线重画（墙200：`S 0/200、N 39800/40000、W 0/200、E 74800/75000`；外沟室外：`S -400/0、N 40000/40400`；立管12×`circle r150` at spec；`CW-ENT A-ENTRY-01@[7500,0]`），屋面擦85留37重画脊沟管，立面擦121重画（开口全改矩形`pline`＋百叶`hatch {handles: ["{last}"], pattern: ANSI32, scale: 20}`）；规则：`batch`产物必须按表分图后处理——平面擦FACADE/内沟、屋面擦门窗隔墙柱、立面全擦重画；`WALL_THICK`≠200的项目一律擦8重画8；`hatch`紧跟边界`pline`用`{last}`链（实测`4E71` ANSI32关联成功）。
11. **PNG 3000长边：CLI convert不够，MCP render才够**：症状：`cadcraft-cli convert/out --export` PNG固定`2400×1600`（长边2400＜3000，不满足`QD-2`），且CLI无`render`子命令（`error: unknown command render`）；原因：CLI图片尺寸写死，`plot_style`白底只在MCP `render`有；修复：`execute`调`tools.cadcraft.render {width: 3200, height: <按框比>, path, [plot_style: "monochrome.ctb", background: "white"], [window: [[x0,y0],[x1,y1]]]}`，6单图`3200×2133`＋合图6窗（`1700/1870/900/900/1360/1360`）＋总览`3200×1070`，共26张全`file ... 3200 x ...`；规则：凡长边≥3000或白底`monochrome.ctb`或按窗居中，一律走MCP `render`（先`open`），CLI `convert`只作快速预览。
12. **房名长串＋包络重叠（R06/R07a同点）**：症状：`batch`房名取包络中心，`R06/R07a`同包络`2-3/A-B`同点`[22500,10000]`零距重叠，`R03/R04`长名（27字×0.7×750≈14m）15m间距交叠，`A6-annot WARN 11对`；原因：南条8m/北条6m无轴线，包络只能写`A-B/B-C`（20m），中心落在生产区而非条带内；修复：DXF房名缩成短码（`R01 480m2`等9–10字≈4.7–5.2m）＋移条带中心（`R05[7500,4000]/R06[20000,4000]/R07a[26000,4000]/R07b[67500,37000]`，`R01-R04 y20000→20500`避B轴），全名留`spec/areas.csv/NOTE`；规则：包络重叠或条带无轴时，DXF只放短码（≤10字）＋移实际条带中心，包络中心仅作初值，`A6-annot WARN`必须逐对消到`D5 0`（frame残留除外）。
