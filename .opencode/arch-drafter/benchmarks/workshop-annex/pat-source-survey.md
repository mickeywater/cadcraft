# 真图案 `.pat` 来源穷尽记录（Phase 4）

- 缺口：7 种真图案——5 种源命名填充（MUDST/碎沙/纤维材料/多孔材料/能通行的沼泽地，
  mapping §5.4）+ 2 种 LinePat 转制（岩棉板→`ARCH_INSL`、波浪线→`ARCH_WAVE`）。
- 结论速览：合法来源穷尽，无一可用（§1）；源 DXF 内嵌图案定义线技术可提但属天正私有数据，
  不批提取（§2）；裁决：转用户投放项（2026-12-11 总管代裁选项 A），mapping 保持 0.9.0；
  投放接口已写死且机制实测通过（§3，含 7 项验收入库标准）；挂卡记录见 §5。

## 1 穷尽记录（找过哪、为什么不行）

| # | 来源 | 排查 | 结论 |
|---|---|---|---|
| 1 | Web 公开 `.pat`（aibimtool、materialhaus、draftsperson.net、cadhatch、3dshouse 等保温/通用图案站） | "free download" 均未声明可再分发许可；且图案几何皆为欧美通用画法，与天正源图案（LinePat 细胞/中文命名图案）无一相合 | license 不明 + 几何失配（R4 线数必挂），排除 |
| 2 | 公开规范 GB/T 50001-2017 §9 图例 | 9.1.1 明确"只规定画法，不规定尺度比例"；条文配图为示意线形，无 `.pat` 行数据 | 任何数字转写皆为个人发明 = 编造，违反红线，排除 |
| 3 | 本机/仓库既有 `.pat` | `find` 仓库、`~/.config/cadcraft`、`~/.local/share/cadcraft`、`/usr/share`、`/opt` | 零 `.pat` 文件 |
| 4 | 引擎内置图案 | `hatch.patterns {}` 实测 24 种：SOLID/ANSI31–38/LINE/NET/NET3/DOTS/DASH/BRICK/SQUARE/CROSS/EARTH/GRASS/HONEY/ZIGZAG/AR-CONC/AR-SAND | 无一命中 7 种；借名替代 = 假冒，排除 |
| 5 | 用户投放（天正正版 `.pat`） | 需经总管转哥索取 | 待索取（候选项 A） |
| 6 | 源 DXF 内嵌定义线（code 78 系） | 地面图 31 个 HATCH 实体 21 个含 code 78（含 19 个多孔材料）；组码→`.pat` 行描述符转换为机械映射，技术可行 | 数据 = 天正私有图案定义；提取≈逆向厂商数据，不在"用户投放/公开规范/手册原文"三来源内，未经批准未动（候选项 B，已否决见 §2） |

## 2 裁决（已定：选项 A，转用户投放项）

- 裁决（2026-12-11，总管代裁）：选项 A——7 种真图案转用户投放项；
  mapping-schema 保持 0.9.0（Q3 升版条件"缺口收齐"未满足，不升）。
- B（从源 DXF code 78 机械提取）不批：数据血统 = 天正私有图案定义，
  不在允许三来源内；C（缺口留后票）不如 A 干净，不取。
- 投放后动作：按 §3 接口投放 → 逐项跑 §3 验收入库标准 → 全过则 mapping 升 1.0
  （md + json 同步 + changelog，Q3 口径）。

## 3 投放接口（已写死，机制实测通过）

- 位置与文件名：`assets/patterns/arch-drafter.pat`（单文件多图案，不存在则投放时新建；
  目录 `assets/patterns/` 同）。
- 图案名（7 个，须齐全）：`MUDST`、`碎沙`、`纤维材料`、`多孔材料`、`能通行的沼泽地`
  （源名原样保留，含中文）+ `ARCH_INSL`（岩棉板）+ `ARCH_WAVE`（波浪线）。
- 加载命令：`hatch {patternFile: "assets/patterns/arch-drafter.pat", pattern, scale}`
  或 `hatch.patterns {file: "assets/patterns/arch-drafter.pat"}` 预加载；
  scale 取 mapping §5.4 源实测值（多孔 75/100、碎沙 20、纤维 50、MUDST 50、沼泽 97.5；
  岩棉/波浪按间距 51.4/148 折算，投放验收时定）。
- 验收入库标准（7 项全过才入库，逐项留证据）：
  1. 文件就位：`assets/patterns/arch-drafter.pat` 存在且为合法 `.pat` 文本。
  2. 命名齐全：`hatch.patterns {file}` 返回含全部 7 个图案名，无 unknown pattern。
  3. 可绘制：7 图案各画一 sample 边界 hatch，零报错。
  4. R4 口径：每图案取一源同区包络，1000 框线数差 ≤2（机查定位 + 人工数线）。
  5. 目检：render 裁图与源基准同区对照，风格一致、无错乱。
  6. scale 对账：hatch scale 与 mapping §5.4 源实测值一致。
  7. 记录：投放来源（用户何时提供/何文件）+ 本 7 项证据写入运行记录。
- 缺图案时生产画法：只画精确边界（多段线闭合环，落对应图层），不套用任何近似图案
  （错图案≈编造）；运行记录逐项声明待投放；投放后按边界画 hatch + 真图案，复验 R4。
- 机制证据（进版本）：`benchmarks/workshop-annex/draw-evidence/`——`scripts/pat-if-test.sh`
  （完整再生指令）+ `renders/pat-if-test.png`（45° 渲染）+ `logs/pat-if-test.log`
 （hatch 建成输出全文）；测试图案 `TESTDIAG` 仅机制验证，不冒充真图案。

## 4 可复跑机查（只读）
```bash
# 引擎内置图案
cadcraft-cli run assets/template.dxf --cmd 'hatch.patterns {}'
# 源 HATCH 含 code 78 统计（地面图；31 实体 21 含，19 多孔材料）：逐 0/HATCH 实体扫组码 78
python3 - <<'EOF'
lines = open('inputs/功能辅房/功能车间-地面.dxf', encoding='utf-8', errors='replace').read().splitlines()
idxs = [i for i, l in enumerate(lines) if l.strip() == 'HATCH' and lines[i-1].strip() == '0']
n78 = 0
for i in idxs:
    j = i + 1
    while j < len(lines) - 1:
        if lines[j].strip() == '0':
            break
        if lines[j].strip() == '78':
            n78 += 1
            break
        j += 2
print('HATCH:', len(idxs), 'with code78:', n78)
EOF
```

## 5 挂卡记录（阻塞 + 已尝试渠道 + 裁决）

- 挂卡（Phase 4 自测完成时，needs-decision）：7 种真图案合法来源穷尽无果，
  已尝试渠道见 §1（Web 公开 .pat 5 站、GB/T 50001、本机仓库 find、引擎内置 24 种、
  源 DXF code 78 可行性探针）；code 78 系天正私有数据，未经批准未动一字节。
- 候选项：A 转用户投放（推荐）/ B 批准提取 code 78（需哥拍板）/ C 留后票。
- 裁决（2026-12-11，总管代裁）：选 A。mapping 保持 0.9.0；本记录 §2/§3 为准。
