# 真图案 `.pat` 来源穷尽记录（Phase 4）

- 缺口：7 种真图案——5 种源命名填充（MUDST/碎沙/纤维材料/多孔材料/能通行的沼泽地，
  mapping §5.4）+ 2 种 LinePat 转制（岩棉板→`ARCH_INSL`、波浪线→`ARCH_WAVE`）。
- 结论速览：合法来源穷尽，无一可用（§1）；源 DXF 内嵌图案定义线技术可提但属天正私有数据，
  不在票据允许三来源内，待裁决（§2）；投放接口已写死且机制实测通过（§3）。

## 1 穷尽记录（找过哪、为什么不行）

| # | 来源 | 排查 | 结论 |
|---|---|---|---|
| 1 | Web 公开 `.pat`（aibimtool、materialhaus、draftsperson.net、cadhatch、3dshouse 等保温/通用图案站） | "free download" 均未声明可再分发许可；且图案几何皆为欧美通用画法，与天正源图案（LinePat 细胞/中文命名图案）无一相合 | license 不明 + 几何失配（R4 线数必挂），排除 |
| 2 | 公开规范 GB/T 50001-2017 §9 图例 | 9.1.1 明确"只规定画法，不规定尺度比例"；条文配图为示意线形，无 `.pat` 行数据 | 任何数字转写皆为个人发明 = 编造，违反红线，排除 |
| 3 | 本机/仓库既有 `.pat` | `find` 仓库、`~/.config/cadcraft`、`~/.local/share/cadcraft`、`/usr/share`、`/opt` | 零 `.pat` 文件 |
| 4 | 引擎内置图案 | `hatch.patterns {}` 实测 24 种：SOLID/ANSI31–38/LINE/NET/NET3/DOTS/DASH/BRICK/SQUARE/CROSS/EARTH/GRASS/HONEY/ZIGZAG/AR-CONC/AR-SAND | 无一命中 7 种；借名替代 = 假冒，排除 |
| 5 | 用户投放（天正正版 `.pat`） | 需经总管转哥索取 | 待索取（候选项 A） |
| 6 | 源 DXF 内嵌定义线（code 78 系） | 地面图 31 个 HATCH 实体 21 个含 code 78（含 19 个多孔材料）；组码→`.pat` 行描述符转换为机械映射，技术可行 | 数据 = 天正私有图案定义；提取≈逆向厂商数据，不在"用户投放/公开规范/手册原文"三来源内，未经批准不动（候选项 B 待裁） |

## 2 待裁决事项

- A）转用户投放项：哥提供天正 `.pat`（或指定合法图案文件），按 §3 接口投放验收，
  本票 mapping 保持 0.9.0（推荐：干净）。
- B）批准从源 DXF code 78 机械提取 5 种 hatch 图案 + 从 LinePat 块定义转制 2 种
  （精确复刻；但数据血统 = 天正私有，需哥拍板自担风险）。
- C）缺口留待 Phase 5/后票：保持占位（§3）+ 0.9.0，R4②（线数）暂挂。
- 无论选哪项：严禁以借名替代/示意转写冒充真图案（已排除 §1.1/1.2/1.4）。

## 3 投放接口（已写死，机制实测通过）

- 位置：`assets/patterns/arch-drafter.pat`（单文件多图案；5 种源名原样保留，
  2 种新名 `ARCH_INSL`/`ARCH_WAVE`）。
- 加载：`hatch {patternFile, pattern, scale}` 或 `hatch.patterns {file}` 预加载；
  scale 取 mapping §5.4 源实测值（多孔 75/100、碎沙 20、纤维 50、MUDST 50、沼泽 97.5、
  岩棉间距 51.4/波浪 148 折算）。
- 验证：sample 边界 hatch → render 目检 + R4 口径（1000 框线数差 ≤2）即 ACCEPT。
- 缺图案时：画精确边界 + 内置图案临占位 + 运行记录逐项声明；投放后
  `hatchedit {pattern: <真图案>}` 原位替换，复验 R4。
- 机制证据：`patternText` 自定义 45° 图案在 template.dxf 上一次跑通并渲染正确
  （Phase 4 自测，产物留 `.tmp/pat-if-test.png`，测试图案 `TESTDIAG` 不进版本）。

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
