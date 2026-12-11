#!/usr/bin/env python3
"""三联视觉对比脚本：原图 | 生成图 | 红蓝差异叠合图。

用法：python3 triptych.py <ref.png> <gen.png> <out.png> [--tolerance N]

- ref.png：原图渲染（基准）；gen.png：生成图渲染（须同视口/同分辨率，不同尺寸自动缩放到 ref 并告警）。
- out.png：三联拼图（REF | GEN | DIFF），红＝原图独有像素，蓝＝生成图独有像素，灰＝共有，中黑＝皆无。
- 前景判定：灰度亮度 > 60；--tolerance N：gen 前景膨胀 N 像素再匹配（容忍 N px 抖动，默认 0 严格）。
- 依赖：仅标准库＋PIL。退出码：0 成功 / 1 失败 / 2 用法错误。
"""
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageChops, ImageFilter
except ImportError:
    print("error: 需要 PIL（pip install pillow）", file=sys.stderr)
    sys.exit(1)

HELP = """用法：triptych.py <ref.png> <gen.png> <out.png> [--tolerance N]

输出「原图 | 生成图 | 红蓝差异叠合图」三联 PNG，并打印差异统计。
差异图例：红(255,40,40)＝原图独有，蓝(60,140,255)＝生成图独有，灰(200)＝共有，深灰(25)＝皆无。
前景判定：灰度 > 60。--tolerance N（默认 0）：gen 前景先膨胀 N px 再匹配。
退出码：0 成功 / 1 失败 / 2 用法错误。"""

FG_THRESH = 60
GAP, LABEL_H = 8, 28
BG = (34, 34, 34)
RED = (255, 40, 40)
BLUE = (60, 140, 255)
GRAY = (200, 200, 200)
DARK = (25, 25, 25)


def load_rgb(p):
    im = Image.open(p)
    if im.mode in ("RGBA", "LA"):
        bg = Image.new("RGB", im.size, (0, 0, 0))
        bg.paste(im, mask=im.split()[-1])
        im = bg
    return im.convert("RGB")


def fg_mask(im):
    return im.convert("L").point(lambda v: 255 if v > FG_THRESH else 0)


def main(argv):
    args = []
    tol = 0
    i = 1
    n = len(argv)
    while i < n:
        a = argv[i]
        if a == "--tolerance":
            if i + 1 >= n:
                print("error: --tolerance 需要整数", file=sys.stderr)
                return 2
            try:
                tol = int(argv[i + 1])
            except ValueError:
                print("error: --tolerance 需要整数", file=sys.stderr)
                return 2
            i += 2  # swallow the option value so it never joins positionals
        elif a in ("-h", "--help"):
            print(HELP)
            return 0
        elif a.startswith("--"):
            print(f"error: 未知选项 {a}\n{HELP}", file=sys.stderr)
            return 2
        else:
            args.append(a)
            i += 1
    if len(args) != 3:
        print(HELP, file=sys.stderr)
        return 2
    ref_p, gen_p, out_p = args
    try:
        ref = load_rgb(ref_p)
        gen = load_rgb(gen_p)
    except FileNotFoundError as e:
        print(f"error: 文件不存在：{e.filename}", file=sys.stderr)
        return 1
    except Exception as e:  # noqa: BLE001 - report and exit
        print(f"error: 读取失败：{e}", file=sys.stderr)
        return 1
    if gen.size != ref.size:
        print(f"warn: 尺寸不一致（ref {ref.size} vs gen {gen.size}），gen 缩放至 ref",
              file=sys.stderr)
        gen = gen.resize(ref.size, Image.LANCZOS)
    w, h = ref.size
    f_ref = fg_mask(ref)
    f_gen = fg_mask(gen)
    if tol > 0:
        f_gen_d = f_gen.filter(ImageFilter.MaxFilter(tol * 2 + 1))
    else:
        f_gen_d = f_gen
    px_ref = f_ref.load()
    px_gen = f_gen_d.load()
    diff = Image.new("RGB", (w, h))
    px = diff.load()
    n_red = n_blue = n_both = 0
    for y in range(h):
        for x in range(w):
            r = px_ref[x, y] > 0
            g = px_gen[x, y] > 0
            if r and g:
                px[x, y] = GRAY
                n_both += 1
            elif r:
                px[x, y] = RED
                n_red += 1
            elif g:
                px[x, y] = BLUE
                n_blue += 1
            else:
                px[x, y] = DARK
    total = w * h
    canvas = Image.new("RGB", (w * 3 + GAP * 2, h + LABEL_H), BG)
    canvas.paste(ref, (0, LABEL_H))
    canvas.paste(gen, (w + GAP, LABEL_H))
    canvas.paste(diff, (w * 2 + GAP * 2, LABEL_H))
    dr = ImageDraw.Draw(canvas)
    dr.text((8, 6), "REF (source render)", fill=(255, 255, 255))
    dr.text((w + GAP + 8, 6), "GEN (generated render)", fill=(255, 255, 255))
    dr.text((w * 2 + GAP * 2 + 8, 6), "DIFF (red=ref-only, blue=gen-only)", fill=(255, 255, 255))
    try:
        Path(out_p).parent.mkdir(parents=True, exist_ok=True)
        canvas.save(out_p)
    except Exception as e:  # noqa: BLE001
        print(f"error: 写出失败：{e}", file=sys.stderr)
        return 1
    fg_union = n_red + n_blue + n_both
    print(f"ref={ref_p} gen={gen_p} size={w}x{h} tolerance={tol}")
    print(f"ref-only(red)={n_red} gen-only(blue)={n_blue} both={n_both} "
          f"union={fg_union} diff-ratio={(n_red + n_blue) / fg_union if fg_union else 0:.4f}")
    print(f"wrote {out_p}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
