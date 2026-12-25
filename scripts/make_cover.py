#!/usr/bin/env python3
"""Make a CreaVisions cover / thumbnail (1080x1920 JPEG) in the Archive Pop v2 look.

Usage:
  make_cover.py drawing.png "IT FAILED TWICE" "US PATENT 3,142,599 · 1964" out.jpg [--highlight TWICE] [--scale 1.08]

Title: ink Anton on paper, max 2 lines, one word with the red marker stroke (--highlight, or the last word).
Stamp: red outline rubber stamp, as in the video. The drawing is inked onto the paper, with no white box.
"""
import argparse
import textwrap

import cv2
import numpy as np

import render_short as r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("title")
    ap.add_argument("stamp")
    ap.add_argument("out")
    ap.add_argument("--highlight", default=None)
    ap.add_argument("--scale", type=float, default=1.08)
    a = ap.parse_args()

    f = r.paper_background()
    ink, _ = r.ink_layer(a.image)
    red, _ = r.place(ink * 0.22, a.scale, 0, 7, 220)
    full, _ = r.place(ink, a.scale, 0, 0, 215)
    f = f * (1 - red[..., None]) + r.RED * red[..., None]
    f = f * (1 - full[..., None]) + r.INK * full[..., None]

    lines = [l.replace("\u00a0", " ") for l in textwrap.wrap(a.title.upper().replace("4 A.M.", "4\u00a0A.M."), 12)]   # keep "4 A.M." on one line
    if len(lines) > 2:
        raise SystemExit("title too long: 2 lines of about 12 characters at most")
    hl = (a.highlight or a.title.split()[-1]).upper().strip(".,!?")
    size = 200
    probe = r.ImageDraw.Draw(r.Image.new("RGBA", (1, 1)))
    while max(probe.textlength(l, font=r.ImageFont.truetype(r.ANTON, size)) for l in lines) > 960:
        size -= 5
    im, pos = r.text_sprite(lines, r.ANTON, size, r.INK_RGB + (255,), spacing=int(size * 0.28))
    x = (r.W - im.width) / 2
    d = r.ImageDraw.Draw(im)
    for (lx, ly, fn), l in zip(pos, lines):
        k = l.find(hl)                                   # the highlight may be one word or several ("4 A.M")
        if k >= 0 and (k == 0 or l[k - 1] == " "):
            x0 = x + lx + d.textlength(l[:k], font=fn)
            y = int(190 + ly + size * 1.24)
            cv2.rectangle(f, (int(x0 - 4), y), (int(x0 + d.textlength(hl, font=fn) + 4), y + 20), r.RED.tolist(), -1)
    r.blit(f, np.array(im), x, 190)
    st = r.make_stamp(a.stamp)
    r.blit(f, st, (r.W - st.shape[1]) / 2, 1640)
    cv2.imwrite(a.out, np.clip(f, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
    print("cover", a.out)


if __name__ == "__main__":
    main()
