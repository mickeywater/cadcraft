# 三联渲染窗口参数（源 DXF 与生成 DXF 同窗同分辨率重渲染）

- 分辨率：2400×1600（引擎默认，`--window` 按矩形无畸变居中适配）。
- 命令形：`cadcraft-cli run <dxf> --export <out.png> --window=x0,y0,x1,y1`。
- 窗口取源实体包络＋~3% 余量；远置残留（11111/66D55C 等）窗外自动忽略。

| 图 | 中文源 | window(x0,y0,x1,y1) |
|---|---|---|
| gable-elevation-2 | 山墙2.dxf | -8300,-34000,17000,-14300 |
| gable-elevation-1 | 山墙1.dxf | -9400,-8100,16500,10700 |
| roof-plan | 功能车间-屋面.dxf | -4600,-5400,106300,11000 |
| rear-elevation | 功能车间-后立面图.dxf | -7500,-9300,113500,9600 |
| front-elevation | 功能车间-正立面图.dxf | -7500,-9300,113200,13500 |
| ground-floor-plan | 功能车间-地面.dxf | -4600,-5400,106800,11000 |

- 源重渲染：`outputs/acceptance/src-rerender/<英文>.png`（6 张，2400×1600）。
- 交叉 sanity：与 `reference-renders/` 目检内容一致（构件/注记/图题齐全、无裁切）；本窗更紧（分辨率更高），属预期内。
