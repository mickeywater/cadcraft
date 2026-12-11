# P3 多比例标注族验证记录（2026-12-11）

- 目标：模板预置 100/150/200 + leader 样式 + 图框块，gate1 G3 与 review D4 按 `drawing_scale` 动态校验。
- 交付：`assets/template.dxf`（9 样式+22 块）+ `mapping-schema.json/md` v0.9.2 + `gate1.py`/`review_drawing.py`（`--spec`/`--scale` 动态）+ `batch_draw.py` v1.1（族切换+箭头联动+图框）+ SKILL/rules 同步 + 本证据目录。
- 模板（`scripts/p3-upgrade-template.sh` 可复跑，`logs/dimstyle-list.log`/`template-info.log`/`audit.log`/`blocks-list.log`）：
  - 9 样式：STANDARD + `_TCH_ARCH&&50/100/150/200`（arrow 50/100/150/200，text 175/350/525/700，extE 125/250/375/500，extO 150/300/450/600，gap 50/100/150/200）+ `_TCH_LEADER&&50/100/150/200`（arrow 167/333/500/667，同族尺寸，DIMLDRBLK 空），当前 `_TCH_ARCH&&150`。
  - 22 块：21 + `A-FRAM-STD`（外框 126150×89100＋内框 1500 缩进＋PROJECT/TITLE/SCALE attdefs ZYWK 750/1050/750）。
  - 0 实体，`skipped=0, readNotes=[]`，`audit 0 errors`。
- 三比例出图（`specs/p3-spec-*.yaml`，`dxf/p3-out-*.dxf` 498KB×3，`renders/*.png` 107/110/113KB）：
  - 100：`RUN 1 次 288 实体`，`gate1-100.log: G3 PASS 含 _TCH_ARCH&&100`，`review-100.log: D4 PASS`，dims style=`_TCH_ARCH&&100`，frame SCALE=`1:100`。
  - 150：同上，G3/D4 PASS `&&150`，dims `&&150`，frame `1:150`。
  - 200：同上，G3/D4 PASS `&&200`，dims `&&200`，frame `1:200`。
  - 动态切 scale 全过：`gate1 --scale` 与 `review --spec` 均按 scale 取对应项，无硬编码；缺省（无参）回退 1:150 兼容（P1/P2 旧图仍 PASS）。
- 引线联动（`logs/leader-default.log`）：1:100 spec 省略 `arrow_size` 的 leader 取 `DIMASZ 333`（联动默认），显式 500 的仍 500。
- 复跑：`scripts/p3-upgrade-template.sh`（模板，已执行，备份 /tmp/template-p3-backup.dxf）；三比例 `batch_draw --run` + `gate1 --scale` + `review --spec`（见上）。
- 结论：P3 通过（三比例出图 + 动态校验全过 + 图框参数化）。
