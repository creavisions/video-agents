#!/usr/bin/env python3
"""Make a CreaVisions cover / thumbnail (1080x1920 JPEG) in the Archive Pop style.

Usage:
  make_cover.py source_crop.png "A HAT THAT SAYS HELLO" "US PATENT 556,248 · 1896" out.jpg [--highlight HELLO]

The --highlight word (or the last word of the title) gets the red marker stroke, as in the video's hook.
"""
import argparse
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "brand", "fonts")
PAPER, INK, RED, HL = (243, 237, 224), (22, 22, 22), (230, 59, 46), (255, 210, 63)
W, H = 1080, 1920


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("title")
    ap.add_argument("stamp")
    ap.add_argument("out")
    ap.add_argument("--highlight", default=None)
    a = ap.parse_args()

    im = Image.new("RGB", (W, H), PAPER)
    src = Image.open(a.image).convert("RGB")
    src.thumbnail((1000, 1180))
    im.paste(src, ((W - src.width) // 2, 640 + (1180 - src.height) // 2))
    d = ImageDraw.Draw(im)

    anton = ImageFont.truetype(os.path.join(FONTS, "Anton-Regular.ttf"), 150)
    bitter = ImageFont.truetype(os.path.join(FONTS, "Bitter-Variable.ttf"), 44)
    try:
        bitter.set_variation_by_name("Bold")
    except Exception:
        pass

    words = a.title.upper().split()
    hl = (a.highlight or words[-1]).upper()
    lines = textwrap.wrap(" ".join(words), 12)[:2]
    y = 150
    for line in lines:
        x = (W - d.textlength(line, font=anton)) / 2
        for wd in line.split():
            wl = d.textlength(wd + " ", font=anton)
            if wd.strip(".,!?") == hl:
                bw = d.textlength(wd, font=anton)
                d.rectangle([x - 4, y + 178, x + bw + 4, y + 196], fill=RED)   # red marker stroke, no box
            d.text((x, y), wd, font=anton, fill=INK)
            x += wl
        y += 190

    sw = d.textlength(a.stamp, font=bitter)
    sx, sy = (W - sw) / 2, 1850 - 70
    d.rectangle([sx - 24, sy - 14, sx + sw + 24, sy + 62], fill=RED)
    d.text((sx, sy), a.stamp, font=bitter, fill="white")
    d.text((40, 40), "CREAVISIONS", font=ImageFont.truetype(os.path.join(FONTS, "Anton-Regular.ttf"), 44), fill=INK)
    im.save(a.out, "JPEG", quality=90)
    print("cover", a.out)


if __name__ == "__main__":
    main()
