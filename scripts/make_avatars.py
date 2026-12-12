#!/usr/bin/env python3
"""Draw the team's illustrated avatars (flat 'Archive Pop' portraits) into team/avatars/."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "team", "avatars")
FONT = os.path.join(HERE, "..", "brand", "fonts", "Anton-Regular.ttf")
S = 1024
PAPER, INK, RED, HL = (243, 237, 224), (22, 22, 22), (230, 59, 46), (255, 210, 63)

def base(bg):
    im = Image.new("RGB", (S, S), PAPER); d = ImageDraw.Draw(im)
    d.ellipse([0, 0, S, S], fill=bg); return im, d

def person(d, skin, hair, top, hairstyle, extra=None):
    cx = S // 2
    d.rounded_rectangle([cx - 330, 760, cx + 330, 1200], radius=220, fill=top)          # shoulders
    d.rectangle([cx - 70, 600, cx + 70, 790], fill=skin)                                 # neck
    d.polygon([(cx - 120, 760), (cx, 860), (cx + 120, 760)], fill=PAPER)                 # collar
    if hairstyle == "long":
        d.rounded_rectangle([cx - 230, 230, cx + 230, 780], radius=200, fill=hair)
    d.ellipse([cx - 180, 240, cx + 180, 660], fill=skin)                                 # head
    d.ellipse([cx - 205, 400, cx - 160, 480], fill=skin); d.ellipse([cx + 160, 400, cx + 205, 480], fill=skin)  # ears
    if hairstyle == "short":
        d.chord([cx - 190, 210, cx + 190, 520], 180, 360, fill=hair)
        d.rectangle([cx - 190, 360, cx - 150, 430], fill=hair); d.rectangle([cx + 150, 360, cx + 190, 430], fill=hair)
    elif hairstyle == "long":
        d.chord([cx - 195, 215, cx + 195, 520], 180, 360, fill=hair)
        d.polygon([(cx - 60, 250), (cx + 190, 250), (cx + 190, 400)], fill=hair)
    elif hairstyle == "swept":
        d.chord([cx - 190, 200, cx + 190, 500], 170, 370, fill=hair)
        d.polygon([(cx - 190, 330), (cx + 60, 230), (cx + 190, 330), (cx + 190, 260), (cx - 100, 200)], fill=hair)
    for ex in (cx - 70, cx + 70):                                                        # eyes
        d.ellipse([ex - 16, 440, ex + 16, 472], fill=INK)
    d.arc([cx - 60, 500, cx + 60, 580], 20, 160, fill=INK, width=12)                     # smile
    if extra: extra(d, cx)

def glasses(d, cx):
    for ex in (cx - 70, cx + 70):
        d.ellipse([ex - 55, 410, ex + 55, 505], outline=INK, width=12)
    d.line([cx - 15, 455, cx + 15, 455], fill=INK, width=10)

def beard(d, cx):
    d.chord([cx - 175, 430, cx + 175, 680], 0, 180, fill=(60, 42, 30))
    d.arc([cx - 60, 520, cx + 60, 590], 20, 160, fill=PAPER, width=12)

def badge(im, text, fill, fg):
    d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, 92)
    w = d.textlength(text, font=f); x0 = (S - w) / 2 - 40
    d.rounded_rectangle([x0, 880, x0 + w + 80, 1010], radius=30, fill=fill)
    d.text((x0 + 40, 885), text, font=f, fill=fg)

def finish(im, name):
    mask = Image.new("L", (S, S), 0); ImageDraw.Draw(mask).ellipse([0, 0, S, S], fill=255)
    out = Image.new("RGBA", (S, S), (0, 0, 0, 0)); out.paste(im, (0, 0), mask)
    out.resize((512, 512), Image.LANCZOS).save(os.path.join(OUT, name + ".png"))

im, d = base(RED); person(d, (224, 172, 128), (40, 30, 24), INK, "short", beard); badge(im, "KRAETOS", HL, INK); finish(im, "kraetos")
im, d = base((45, 140, 150)); person(d, (241, 200, 170), (120, 60, 30), (250, 250, 250), "long", glasses); badge(im, "EVE", HL, INK); finish(im, "eve")
im, d = base(HL); person(d, (198, 140, 100), (200, 200, 205), (40, 50, 90), "swept", glasses); badge(im, "SOLARIS", RED, (255, 255, 255)); finish(im, "solaris")
im, d = base(INK); d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, 380)
w = d.textlength("AS", font=f); d.text(((S - w) / 2, 200), "AS", font=f, fill=PAPER); badge(im, "ABHINAV · PM", HL, INK); finish(im, "abhinav")
print("ok")
