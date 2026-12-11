# P6 规范库验证记录（2026-12-11）

- 目标：5 规范投放 + index 高频表关键词 + C1 豁免转 SKIP。
- 交付：`library/index.yaml` v1.1.0（GB 50016 增 3 定位词）+ `review_spec.py`（C1 豁免 SKIP）+ `arch-review SKILL`（表二 C1）+ 本证据目录；5 规范投放挂卡（见 `source-survey.md`）。
- 关键词（`logs/keyword-search.log`）：`表3.1.1` 3 行（L311/L313/L318）、`表3.3.1` 3 行（L411/L413/L418）、`助燃气体` 15 行（L29/L179/L321…），检索命中 100%。
- 联动（`logs/review-normal.log`）：有门窗 spec，C1/C2 `NEEDS-REVIEW 命中34行`（7 旧词 + 3 新词，`max_hits_per_keyword=3`），人工比对口径不变。
- 豁免（`specs/p6-waiver.yaml` 0 门窗 + `r6_waiver`，`logs/review-waiver.log`）：validate WARN 放行 R6 + `C1 SKIP-豁免（…请关联楼层复核疏散）`，C2 仍 NEEDS-REVIEW；无冗长疏散门证据，符合 P6。
- 投放：5 规范合法免费来源穷尽无果（openstd 工程建设未纳入 + 禁再分发条款 + Web license 不明 + 本地零文件），挂卡待总管裁决转用户投放（沿 GB 50016 先例），详见 `source-survey.md`；裁决前 5 槽保持 `missing`，Tier C 保持 `SKIP-待规范`（不编造）。
- 复跑：`review_spec.py specs/p6-waiver.yaml`（C1 SKIP-豁免）与 `../p2-schema-evidence/specs/v050-demo.yaml`（C1 NEEDS-REVIEW 34 行）；关键词 `grep` 见上。
- 结论：P6 部分通过（索引+豁免全过，投放挂卡待裁决，不编造）。
