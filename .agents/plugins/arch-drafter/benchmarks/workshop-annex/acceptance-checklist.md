# acceptance-checklist.md — workshop-annex 6 图逐图质量清单（Phase 5）

> 配套：`acceptance-prompt.md`（§B.1 spec＋§B.4 SUP 表为唯一数据源）。判定符号：✅ 通过 / ❌ 拦截返工 / ⚠️ 留痕通过（WARN 级）。
> 顺序：gable-elevation-2 → gable-elevation-1 → roof-plan → rear-elevation → front-elevation → ground-floor-plan。
> 每图四维：G1 程序化（gate1＋info＋xdiff）/ G2 边画边校（记录＋R1–R6）/ G3 三联视觉 / G4 盲测红线（执行记录）。
> 实体数口径：各图标题实体数＝gate1 报告的 DXF 实体总数（权威口径，含 hatch/边界/遮罩/标注子实体；初版按 SUP 行估算者已按实数修正，其中 GF 7020 系多零笔误，应为 701）。

## AC-A 场景 A 实质一致清单（生成 spec vs 验收 prompt §B.1 spec）

| # | 一致项 | 判定 |
|---|---|---|
| A1 | 顶层：schema/spec_version "0.4.0"/7 域齐全无多余键 | ✅/❌ |
| A2 | 数字轴 16 条（id＋position 全等，缺 2/17）/字母轴 3 条/无号轴 7 条（含 applies_to） | ✅/❌ |
| A3 | 柱 11 FZH（at/type/scale 全等）/梁支撑 [] | ✅/❌ |
| A4 | 标高 8 条（key/value/label 全等）/facade_axis_lines {} | ✅/❌ |
| A5 | 房间 10 间（name/bounds/level/fire_note/字高全等，含车间1重名） | ✅/❌ |
| A6 | 外墙 4 段/隔墙 3 条（PW1/PW3/PW4，无 PW2）/幕墙 CW1 13＋CW2 2＋CW3 7（含 rotation/scale）/做法 6 条原文 | ✅/❌ |
| A7 | 门 10 樘（mark/width/block/at/mirror/rotation/wall_ref 全等）/窗 12 樘（MC1 实测 3 点/BL1 87350 实测/百叶互锁）/label_rule 全等 | ✅/❌ |
| A8 | 屋面：roof_type/坡度 19 对/斗 6/管 3/溢流 22 实测/gutters G2W/G2E/M1（含 center_mm） | ✅/❌ |
| A9 | VRF 19 实测（含 rotation）/管 19 起止/洁具 24（含 rotation，G1/G2/G3 calc 标签连续紧邻）/消防 []/留洞 []/散水 800/地坪 true/台阶 1/图题/说明 4 条 | ✅/❌ |
| A10 | provenance 标签一致（user/Dn/calc/surveyed）；默认清单 9/11（D3/D4 未触发）；待定 0 项 | ✅/❌ |
| A11 | `validate_spec.py` PASS；G3 中点 ＋25 披露在记录中；运行记录含 33 问答＋校验全文 | ✅/❌ |

任一 ❌ → 场景 A 不通过，返工 Grill（最多补问 2 轮/字段）后重验。

## AC-G2 gable-elevation-2（82 实体）

| # | 项 | 期望（来源） | 判定 |
|---|---|---|---|
| G2-01 | G1：gate1 G1–G4 PASS；info 零跳过零警告 | 脚本输出 | ✅/❌ |
| G2-02 | 轴网：A 长线（DOTE→Continuous 落 NUM）＋C 短线（源无长线）＋气泡 A/C＋连线 | SUP-AXIS | ✅/❌ |
| G2-03 | 轮廓：墙/幕墙/节点 8 PL＋HATCH 4（ANSI33＋ANSI37×3，REAL） | SUP-GABLE2 | ✅/❌ |
| G2-04 | 标高三角 16 线＋数值 4（5.400/6.000/-0.150/±0.000） | SUP-ANNO-GABLE2 | ✅/❌ |
| G2-05 | 标注 8（链值 300/9000/300/9600＋150/5400/600/6150） | SUP-DIMS | ✅/❌ |
| G2-06 | 做法 14 字＋引线 7＋圈 4（内容齐，布局允差） | SUP-ANNO-GABLE2 | ✅/⚠️ |
| G2-07 | 图题 5（A/~ /C/轴立面图/1:150，源字高）＋下划线＋索引圈 2＋地坪宽 100 | SUP-ANNO/SITE | ✅/❌ |
| G2-08 | G2：CP1–CP4 记录＋R1–R6 自检表 | run 日志 | ✅/❌ |
| G2-09 | G3：三联（轮廓/轴号/填充/文字/配色） | 三联图 | ✅/❌ |

## AC-G1 gable-elevation-1（104 实体）

| # | 项 | 期望（来源） | 判定 |
|---|---|---|---|
| G1-01 | G1：gate1＋info | 脚本输出 | ✅/❌ |
| G1-02 | 轴网：C/A 气泡（镜像位）＋连线 2（无 DOTE 长线，源如此） | SUP-AXIS | ✅/❌ |
| G1-03 | 轮廓/HATCH 同 G2（偏移 ＋200） | SUP-GABLE1 | ✅/❌ |
| G1-04 | 标高三角双侧（32 线）＋数值 8 | SUP-ANNO-GABLE1 | ✅/❌ |
| G1-05 | 标注 12（底链＋左右双侧链） | SUP-DIMS | ✅/❌ |
| G1-06 | 做法 14＋引线/圈（允差同 G2-06） | SUP-ANNO-GABLE1 | ✅/⚠️ |
| G1-07 | 图题 5（C~A 序）＋下划线＋索引圈 2＋地坪 | SUP-ANNO/SITE | ✅/❌ |
| G1-08 | G2 记录＋R1–R6 | run 日志 | ✅/❌ |
| G1-09 | G3 三联 | 三联图 | ✅/❌ |
## AC-RF roof-plan（195 实体）

| # | 项 | 期望（来源） | 判定 |
|---|---|---|---|
| RF-01 | G1：gate1＋info | 脚本输出 | ✅/❌ |
| RF-02 | 轴网 16＋4 无号＋字母 3＋气泡 19＋连线 23 | SUP-AXIS/anchor | ✅/❌ |
| RF-03 | 沟：G2W/G2E 北沟带（内线新建＋外借墙线）＋M1 双线（y4250/4750）；无南沟 | spec＋mapping | ✅/❌ |
| RF-04 | 斗 6 块＋雨水圈 7 整圆＋RD6 3/4 弧；3 无斗圆不画；ZDHJ 2 线 | SUP-ROOF-RAIN | ✅/❌ |
| RF-05 | 屋脊 ANSI32 ×5 REAL＋轮廓/看线＋A-WATER 竖线＋CDCC 框 | SUP-ROOF | ✅/❌ |
| RF-06 | 条带 S1（沼泽边界＋15 ticks）＋N1（纤维边界＋框线）＋ANSI32 小块 | SUP-ROOF-STRIP | ✅/❌ |
| RF-07 | 坡度 19 对（字位 spec＋三角 mapping 表，5% 字 rot90） | spec/mapping | ✅/❌ |
| RF-08 | 注记：6.000×3＋女儿墙顶×2＋括号×4；屋面名×3（SUP-ROOM） | SUP-ANNO-ROOF | ✅/❌ |
| RF-09 | 标注 0（源无，不画） | — | ✅/❌ |
| RF-10 | G2 记录＋R1–R6 | run 日志 | ✅/❌ |
| RF-11 | G3 三联（沟/斗/圈弧/条带/坡度/填充边界） | 三联图 | ✅/❌ |

## AC-RE rear-elevation（489 实体）

| # | 项 | 期望（来源） | 判定 |
|---|---|---|---|
| RE-01 | G1：gate1＋info | 脚本输出 | ✅/❌ |
| RE-02 | 轴号 18（镜像公式＋2/17，7 轴 y 特例）＋连线 22＋AD 9（横 2＋竖 7） | SUP-AXIS | ✅/❌ |
| RE-03 | 7 窗线套（框/内框/V 棂/1430 框）＋7 遮罩＋MC1 块 3（spec） | SUP-ELEV-REAR | ✅/❌ |
| RE-04 | BL1：线框 2＋ANSI32 hatch（spec paint 打 SUP 框内） | spec＋SUP | ✅/❌ |
| RE-05 | 入口块 2（spec CW2）＋CUR-01 块 2（SUP 坐标） | spec＋SUP | ✅/❌ |
| RE-06 | 墙/幕墙/看线分格（1500）/台阶/灯具板/门扇/窗线/节点/符号 | SUP-ELEV-REAR | ✅/❌ |
| RE-07 | 填充：ANSI 系 REAL＋碎沙/MUDST×4/纤维 BOUNDARY | SUP-ELEV-REAR | ✅/❌ |
| RE-08 | 溢流口 22 圆 r75（spec 坐标） | spec | ✅/❌ |
| RE-09 | 标注 42（底链/双侧链/窗/BL1/顶分格链） | SUP-DIMS | ✅/❌ |
| RE-10 | 标高 9＋图题 5（18~1 序，源字号）＋索引圈 2＋下划线 | SUP-ANNO-REAR | ✅/❌ |
| RE-11 | 做法 81＋引线/圈（内容齐，布局允差；引线指最近圈/板） | SUP-ANNO-REAR | ✅/⚠️ |
| RE-12 | 房名：门廊/连廊-1/-2（SUP-ROOM） | SUP-ROOM | ✅/❌ |
| RE-13 | 地坪宽 100 三段 | SUP-SITE-ELEV | ✅/❌ |
| RE-14 | G2 记录＋R1–R6 | run 日志 | ✅/❌ |
| RE-15 | G3 三联（窗/百叶/墙/填充/溢流/注记） | 三联图 | ✅/❌ |
## AC-FE front-elevation（486 实体）

| # | 项 | 期望（来源） | 判定 |
|---|---|---|---|
| FE-01 | G1：gate1＋info | 脚本输出 | ✅/❌ |
| FE-02 | 轴号 16＋连线 20＋AD 10（横 3＋竖 7） | SUP-AXIS | ✅/❌ |
| FE-03 | 端部幕墙网格（竖挺三线 8 组＋横档三线 4 组） | SUP-ELEV-FRONT | ✅/❌ |
| FE-04 | 门廊幕墙分格 17＋样条 15（spline.cv 全控制点）＋图层1框 10 | SUP-ELEV-FRONT/SPLINE | ✅/❌ |
| FE-05 | 墙/幕墙线＋A-LINE＋地坪/门廊坪 | SUP-ELEV-FRONT/SITE | ✅/❌ |
| FE-06 | 填充：ANSI/LINE REAL＋碎沙×4/沼泽 BOUNDARY | SUP-ELEV-FRONT | ✅/❌ |
| FE-07 | 标注 26（底链/双侧链） | SUP-DIMS | ✅/❌ |
| FE-08 | 标高 9＋图题 5（1~18 序）＋索引圈 2＋下划线 | SUP-ANNO-FRONT | ✅/❌ |
| FE-09 | 房名门廊＋LOGO/位置 4 条（SUP-ANNO） | SUP-ROOM/ANNO | ✅/❌ |
| FE-10 | 做法 104＋引线/圈（允差同 RE-11） | SUP-ANNO-FRONT | ✅/⚠️ |
| FE-11 | G2 记录＋R1–R6 | run 日志 | ✅/❌ |
| FE-12 | G3 三联（幕墙/门廊/样条/填充/注记） | 三联图 | ✅/❌ |

## AC-GF ground-floor-plan（701 实体）

| # | 项 | 期望（来源） | 判定 |
|---|---|---|---|
| GF-01 | G1：gate1＋info（零杂层：LinePat 禁插，保温走边界） | 脚本输出 | ✅/❌ |
| GF-02 | 轴网 16＋7 无号（含分段跨度）＋字母 3＋气泡 19＋连线 22（缺 x0） | SUP-AXIS | ✅/❌ |
| GF-03 | 外墙/卫生墙分段 124＋隔墙 51＋0 垛 2＋门窗附属 14 | SUP-WALLS | ✅/❌ |
| GF-04 | 保温/波浪边界（墙线为界，只画边界） | SUP-WALLS/§.pat | ✅/❌ |
| GF-05 | 钢柱 38 矩＋封口 38 线＋_FZH 11（FZ3/FZ9 拉伸） | SUP-COLS/CAP/spec | ✅/❌ |
| GF-06 | 门 10 块（rotation 精确）＋窗 8 块＋编号 14（SUP-TAG；NONE 不编号） | spec＋SUP-TAG | ✅/❌ |
| GF-07 | MQ1/MQ2/MD1824 独立 TEXT | SUP-TAG | ✅/❌ |
| GF-08 | 幕墙：CW1 13＋CW3 7（插入＋遮罩翻向） | spec | ✅/❌ |
| GF-09 | 洁具 24 块（rotation 精确；G3 中点 ＋25 披露）＋隔断 61＋台盆/管井框 | spec＋SUP-FIXT | ✅/❌ |
| GF-10 | VRF 19（rotation/镜像精确）＋垫座 38（local 规则）＋管 19＋套管 3＋窗洞 X 矩 | spec＋SUP-SLEEVE | ✅/❌ |
| GF-11 | 雨水 11 圈＋TG_Y 3 管 | SUP-RAIN-G | ✅/❌ |
| GF-12 | 填充：多孔 19 BOUNDARY＋SOLID 8 REAL＋平墙 ANSI33 REAL＋三角 SOLID | SUP-HATCH-G | ✅/❌ |
| GF-13 | 散水 12＋看线 stub＋零散（门扇/窗线/r10 圈/设备框/tick） | SUP-SITE-G/MISC | ✅/❌ |
| GF-14 | 房名 10＋戊 4 对（SUP-ROOM）＋标高 6＋三角 6＋说明 3＋门廊框 | SUP-ROOM/ANNO | ✅/❌ |
| GF-15 | 标注 0（源无，不画） | — | ✅/❌ |
| GF-16 | G2 记录＋R1–R6 | run 日志 | ✅/❌ |
| GF-17 | G3 三联（墙/柱/门窗/幕墙/洁具/VRF/填充/注记） | 三联图 | ✅/❌ |

## AC-G 门禁总验（6 图齐后）

| # | 门禁 | 程序 | 通过标准 | 判定 |
|---|---|---|---|---|
| G-01 | 门禁一程序化 | `gate1.py`×6＋`info`×6＋xdiff 6 图 | 全 PASS；XDIFF: PASS | ✅/❌ |
| G-02 | 门禁二校对 | 6×`run-*.log`＋review 输出＋R1–R6 表 | 记录完整；FAIL/BLOCKED 零残留 | ✅/❌ |
| G-03 | 门禁三视觉 | 三联脚本×6（同视口/分辨率）＋逐项核对 | AC-G2/G1/RF/RE/FE/GF 全 ✅（⚠️ 仅做法布局） | ✅/❌ |
| G-04 | 门禁四盲测 | 场景 A（AC-A 全 ✅）＋场景 B（本表全 ✅）＋红线执行记录 | 双过；禁读零违反 | ✅/❌ |
| G-05 | 回修清单 | repair-closeout §1 五项＋DFR | 销账记录齐，复验过 | ✅/❌ |
| G-06 | 交付完整 | prompt＋checklist＋三联脚本＋结论＋证据包（版本内齐）＋outputs 清单（ls-R＋SHA256SUMS 同值声明） | 版本内文件齐，`git status` 干净，outputs 清单可复核 | ✅/❌ |

## AC-L 遗留与容差（非拦截，见 repair-closeout §6）

L1 `.pat` 未投放（降级边界，不阻塞）；L2 做法引线布局允差；L3 钢柱包络矩形（亚像素）；
L4 垫座规则精确（uniform 简化未用）；L5 G3 中点 ＋25（三联判定）；L6 后立面 verbatim 并存；
L7 零散线 verbatim；L8 前立面 y0 重线双画。

## AC-Z 验收结论栏

- 场景 A：____（PASS/FAIL） 场景 B：____/6 通过（各图：G2__/G1__/RF__/RE__/FE__/GF__）
- 门禁：G1__/G2__/G3__/G4__ 回修清单：__/5 销账
- 总结论：____（6/6 通过宣告完成 / 打回返工项：____）
- 未决事项：.pat 投放（L1）＋____________
- 验收人/日期：____________

（全文完。）
