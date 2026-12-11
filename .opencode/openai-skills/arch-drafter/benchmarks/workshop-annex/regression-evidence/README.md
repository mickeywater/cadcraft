# 全量回归验证记录（2026-12-11，P1–P7 完工）

- 方法：`Agentia/evals/cadcraft-phase{0..5}/run.sh` 跑基线（`/home/shuipeijun/projects/cadcraft`，`c322f4c`）与本分支（`openchamber/cadcraft-p1-p7`，P7 HEAD），逐项比对 PASS/FAIL。
- 结果（`logs/eval-phase*-{base,ours}.log`，提交后 `git-clean` 恢复 PASS）：
  - Phase0：基线 5/6（C5 root-clean FAIL：README+triptych 预存）= 本分支 5/6（同 C5），零退化。
  - Phase1：基线 8/9（C6 同上）= 本分支 8/9（同 C6；C1 template-info PASS 新模板零跳过，C3 mapping PASS 0.9.2），零退化。
  - Phase2：基线 7/8（C6 同上）= 本分支 7/8（同 C6；C1 prompt-yaml PASS 183 键 v0.5.0，C4 grill-run PASS），零退化。
  - Phase3：基线 9/10（C8 同上）= 本分支 9/10（同 C8；C2 index PASS v1.1.0），零退化。
  - Phase4：基线 8/9（C7 同上）= 本分支 8/9（同 C7；C4 plugin-validate PASS 含 logo），零退化。
  - Phase5：基线 6/12（C3 缺 PIL 环境 + C4/C6/C7/C8 输出缺 + C10 README，预存）= 本分支 6/12（同 6 项），零退化。
- 自测：`building-spec.yaml` v0.4.0 `validate PASS`（1 compat WARN）+ `build_anchor ANCHOR: PASS`（A6-annot WARN 4 对）+ `review_spec RESULT: PASS`；`triptych.py` 缺 PIL 与基线同（环境，不记工人）。
- 结论：全量回归零退化（FAIL 项与基线逐项一致，无新增 FAIL，无丢失 PASS）。
