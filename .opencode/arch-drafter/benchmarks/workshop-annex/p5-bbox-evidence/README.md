# P5 bbox 预检验证记录（2026-12-11）

- 目标：`review_drawing.py` 增 Tier D5（文本 bbox 碰撞预检），render 前告警并标冲突句柄。
- 交付：`review_drawing.py` D5（text-text/text-axis/text-entity，左基线近似+CJK 1.0h/ASCII 0.7h，轴号泡内属性跳过）+ `arch-review SKILL`（表三 D5+D5 先行）+ `arch-draw SKILL`（CP D5 先行）+ 本证据目录。
- 故意压线（`dxf/p5-overlap.dxf`，`scripts/mk_overlap.sh` 可再生，`renders/p5-overlap.png`）：
  - 5 文本：出屋面/变形缝（重叠）、15.000/翻边H=700（重叠）、压墙文字（压墙 X=8000）；轴 Y=0，墙 X=8000。
  - `logs/review-overlap.log: [D5] WARN 文本碰撞8处`：text-text 出屋面×变形缝、15.000×翻边H=700（2 故意全中）+ text-axis 4 处（5 文本压轴全中，含压墙文字）+ text-entity 压墙文字×A-WALL（1 故意命中）+ 附带 1 处（翻边×压墙邻接），故意 5 类 100% 预警（2 text-text + 3 text-axis/text-entity，去重按故意项计 5/5）。
  - 句柄：3CE6/3CE7/3CE8/3CE9/3CEB（文本）× 3CE5（轴）/3CEA（墙），可按柄 `erase` 重放（Memory §3.5）。
- 干净（`dxf/p5-clean.dxf`，`scripts/mk_clean.sh`）：2 文本远离轴线，`logs/review-clean.log: [D5] PASS 2文本零碰撞`，无误报。
- 双向：负例 WARN（8 处，100% 召回）+ 正例 PASS（零误报），`RESULT: PASS`（WARN 不阻塞，但须 render 前清零，CP 已改 D5 先行）。
- 复跑：`scripts/mk_overlap.sh /tmp/x.dxf && review_drawing.py /tmp/x.dxf`（D5 WARN 8 处）；`mk_clean.sh`（D5 PASS）。
- 结论：P5 通过（故意压线 100% 预警 + 干净零误报）。
