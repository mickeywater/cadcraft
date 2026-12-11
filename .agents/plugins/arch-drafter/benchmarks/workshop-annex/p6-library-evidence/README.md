# P6 规范库验证记录（2026-12-11，投放关账）

- 目标：5 规范投放 + index 高频表关键词 + C1 豁免转 SKIP。
- 交付：`library/` 6/6 全投放（5 新归一目录 + `index.yaml` v1.2.0 5 槽 present）+ `review_spec.py`（C1 豁免 SKIP）+ `arch-review SKILL`（表二 C1）+ 本证据目录。
- 投放清单（哥 B 渠道 2026-12-11 到货，主仓 untracked 取用，`Zone.Identifier` 未进分支，主仓原文件未动）：
  - `GBT50001/GBT50001-2017.md`（226KB，5119 行，房屋建筑制图统一标准 2017）
  - `GBT50104/GBT50104-2010.md`（33KB，1065 行，建筑制图标准 2010）
  - `GB51245/GB51245-2017.md`（210KB，3647 行，工业建筑节能设计统一标准 2017）
  - `GB50345/GB50345-2012.md`（279KB，6120 行，屋面工程技术规范 2012）
  - `GB50033/GB50033-2013.md`（120KB，2821 行，建筑采光设计标准 2013）
  - 既有 `GB50016/GB50016-2014.md`（2018 修订版正文）不动。
- 关键词（`logs/keyword-hits-after.log`）：34 词命中 31（GB 50016 9/10 + 50001 6/6 + 50104 5/6 + 51245 4/4 + 50345 4/5 + 50033 3/3）；零命中 3 词为文件同义词差异（疏散宽度→净宽度 37 行、轴号→轴线 8 行、雨水斗→水落口 43 行），槽位仍 NEEDS-REVIEW（他词命中），人工比对注意同义词。
- 联动（`logs/review-normal-after.log`）：有门窗 spec，C1/C2 NEEDS-REVIEW 34 行，C4 NEEDS-REVIEW 16 行（原 SKIP），C5 NEEDS-REVIEW 13 行（原 SKIP），C6 SKIP-待扩展（缺窗高字段，schema 待扩展，非投放问题）；`RESULT: PASS`。
- 豁免（`specs/p6-waiver.yaml`，`logs/review-waiver-after.log`）：C1 SKIP-豁免（0 门窗）+ C2/C4/C5 NEEDS-REVIEW + C6 SKIP-待扩展；C1 复核通过（有门窗 NEEDS-REVIEW，无门窗 SKIP-豁免，双向正确）。
- 制图（`logs/review-drawing-C3-after.log`）：C3 GB/T 50001 NEEDS-REVIEW 21 行 + GB/T 50104 NEEDS-REVIEW 19 行（原双 SKIP），`RESULT: PASS`。
- 挂卡历史：免费来源穷尽挂卡见 `source-survey.md` §1–§2（已关闭），B 渠道到货关账见 §4。
- 复跑：`review_spec.py` 跑正常 spec（C4/C5 NEEDS-REVIEW）与 `specs/p6-waiver.yaml`（C1 SKIP-豁免）；`review_drawing.py` 跑任意 DXF（C3 双 NEEDS-REVIEW）。
- 结论：P6 通过（5 规范全投放可检索 + C1 豁免转 SKIP，6/6 present）。
