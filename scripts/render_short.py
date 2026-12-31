#!/usr/bin/env python3
"""Render a CreaVisions short in the "Archive Pop" v2 style from a shot spec.

    render_short.py spec.json out.mp4

The spec (paths relative to the spec file):

{
  "narration": "narration.wav",          # final audio (after any atempo)
  "words": "words.json",                 # [[word, start, end], ...] (ElevenLabs timestamps or align_captions.py)
  "hook": "A hat that says hello",       # title card for the first 2.6 s
  "hook_mark": "hello",                  # word that gets the red marker underline (optional)
  "stamp": "US PATENT 556,248 · 1896",   # red rubber stamp, top
  "stamps": [{"text": "445 DAYS", "t": 0.25}, {"text": "355 DAYS", "t": 2.6}],   # or: a counter that re-thumps (v10)
  "end_line": "Would you wear one?",     # line under the CREAVISIONS wordmark on the end card
  "final_card": 8, "hold_last": 2.3,     # optional (v11): last 8 words as one caption card, held 2.3 s after the last word
  "shots": [
    {"image": "hat.png", "start": 0.0, "motion": "draw",
     "callouts": [{"type": "circle", "x": 0.52, "y": 0.30, "r": 0.14, "at": 0.8}]},
    {"image": "spring.png", "start": 5.3, "motion": "pop"}
  ]
}

Motions (every one is gentle; the drawing stays whole and readable, never a tight crop):
  draw   the line art inks itself in over ~1 s, then drifts
  pop    the object springs in (scale and a small settle), then drifts
  slide  the object slides in from the right, then drifts
  swing  the object sways slowly, like something hanging or turning
  drift  a slow push-in of at most 6 %
  hold   stays exactly where a finished drift ends (for step-by-step changes to the same drawing)
Callouts: "circle" (draws itself, red) or "arrow" (x, y = tip; "from": [x, y] = tail), in image-relative units.

The type system (never mixed): captions = white Anton with an ink outline, the spoken word in highlighter yellow;
hook = ink Anton on paper with a red marker stroke; stamp = red outline rubber stamp, slightly rotated;
document text = the source itself, shown as an object. No text sits on a filled box.
"""
import json
import math
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "brand", "fonts")
ANTON = os.path.join(FONTS, "Anton-Regular.ttf")
BITTER = os.path.join(FONTS, "Bitter-Variable.ttf")

W, H, FPS = 1080, 1920, 30
PAPER = np.array([224, 237, 243], np.float32)   # BGR of #F3EDE0
INK = np.array([22, 22, 22], np.float32)
RED = np.array([46, 59, 230], np.float32)       # BGR of #E63B2E
RED_RGB = (230, 59, 46)
INK_RGB = (22, 22, 22)

VIS_CX, VIS_CY, VIS_W, VIS_H = 540, 900, 900, 880   # the drawing's box: room for stamp above, captions below
HOOK_END, END_CARD = 2.6, 1.8


def ease_out(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def ease_back(x, s=1.6):
    x = min(max(x, 0.0), 1.0) - 1
    return x * x * ((s + 1) * x + s) + 1


# ---------- background ----------
def paper_background():
    rng = np.random.default_rng(7)
    bg = np.ones((H, W, 3), np.float32) * PAPER
    grain = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.2)
    fibres = cv2.GaussianBlur(rng.normal(0, 1, (H // 8, W // 8)).astype(np.float32), (0, 0), 2)
    fibres = cv2.resize(fibres, (W, H))
    bg += (grain * 3.0 + fibres * 4.0)[..., None]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.75)) ** 2)
    bg *= (1 - 0.10 * np.clip(d, 0, 1.4) ** 2)[..., None]
    return np.clip(bg, 0, 255)


# ---------- objects ----------
def ink_layer(path):
    """Line art -> ink alpha (dark = opaque), fitted into the drawing box at natural, uncropped size."""
    g = cv2.imread(path, cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255.0
    a = np.clip((0.92 - g) / 0.62, 0, 1)                 # paper-white -> 0, ink -> 1
    ys, xs = np.where(a > 0.15)
    if len(xs):                                          # trim empty margins so every drawing fills its box alike
        pad = 12
        a = a[max(ys.min() - pad, 0): ys.max() + pad, max(xs.min() - pad, 0): xs.max() + pad]
    s = min(VIS_W / a.shape[1], VIS_H / a.shape[0])
    a = cv2.resize(a, (max(1, int(a.shape[1] * s)), max(1, int(a.shape[0] * s))), interpolation=cv2.INTER_AREA)
    rng = np.random.default_rng(3)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
    order = (xx / a.shape[1]) * 0.55 + (yy / a.shape[0]) * 0.45 + rng.normal(0, 0.04, a.shape).astype(np.float32)
    order = (order - order.min()) / (order.max() - order.min())
    return a, order


def place(alpha, scale, rot, dx, dy):
    """Affine-place an object layer onto the full frame, centred on the drawing box."""
    h, w = alpha.shape
    m = cv2.getRotationMatrix2D((w / 2, h / 2), rot, scale)
    m[0, 2] += VIS_CX - w / 2 + dx
    m[1, 2] += VIS_CY - h / 2 + dy
    return cv2.warpAffine(alpha, m, (W, H), flags=cv2.INTER_LINEAR, borderValue=0), m


def shot_state(motion, t, d):
    """scale, rotation (deg), dx, dy, opacity, ink reveal progress"""
    drift = 1.0 + 0.06 * ease_out(t / max(d, 0.1)) ** 0.8
    if motion == "pop":
        k = ease_back(t / 0.45)
        return 0.7 + 0.3 * k + (drift - 1), (1 - ease_out(t / 0.5)) * -4, 0, 0, min(t / 0.18, 1), 1
    if motion == "slide":
        k = ease_out(t / 0.45)
        return drift, 0, (1 - k) * 420, 0, min(t / 0.2, 1), 1
    if motion == "swing":
        return drift, 3.2 * math.sin(2 * math.pi * t / 2.4), 0, 0, min(t / 0.15, 1), 1
    if motion == "draw":
        return drift, 0, 0, 0, 1, min(t / 1.0, 1)
    if motion == "hold":
        return 1.06, 0, 0, 0, 1, 1
    return drift, 0, 0, 0, min(t / 0.12, 1), 1  # drift


# ---------- text sprites (rendered once) ----------
def text_sprite(lines, font_path, size, fill, stroke=0, stroke_fill=None, spacing=8):
    f = ImageFont.truetype(font_path, size)
    probe = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    boxes = [probe.textbbox((0, 0), l, font=f, stroke_width=stroke) for l in lines]
    w = max(b[2] - b[0] for b in boxes) + 80                # side room for the halo
    lh = size + spacing
    im = Image.new("RGBA", (w, lh * len(lines) + 20 + int(size * 0.4)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pos = []
    for i, (l, b) in enumerate(zip(lines, boxes)):
        x = (w - (b[2] - b[0])) / 2 - b[0]
        d.text((x, 10 + i * lh), l, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
        pos.append((x, 10 + i * lh, f))
    return im, pos


def wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        if len(cur) + len(w_) + (1 if cur else 0) > n and cur:
            lines.append(cur)
            cur = w_
        else:
            cur = (cur + " " + w_).strip()
    lines.append(cur)
    return lines


def make_hook(text, mark):
    lines = wrap(text.upper(), 13)
    im, pos = text_sprite(lines, ANTON, 128, INK_RGB + (255,), spacing=6)
    mark_box = None
    if mark:
        d = ImageDraw.Draw(im)
        for (x, y, f), l in zip(pos, lines):
            words = l.split()
            n_ = len(mark.split())                       # a mark may span several words, e.g. "4 A.M."
            for i in range(len(words) - n_ + 1):
                w_ = " ".join(words[i:i + n_])
                if w_.strip(".,!?").upper() == mark.strip(".,!?").upper():
                    pre = " ".join(words[:i]) + (" " if i else "")
                    x0 = x + d.textlength(pre, font=f)
                    mark_box = (x0 - 4, y + 128 + 26, x0 + d.textlength(w_.rstrip(".,!?"), font=f) + 4, y + 128 + 40)
    a = np.array(im)
    halo = cv2.dilate(a[..., 3], np.ones((25, 25), np.uint8))
    halo = cv2.GaussianBlur(halo, (0, 0), 9).astype(np.float32)
    out = np.zeros_like(a)
    out[..., :3] = (243, 237, 224)
    out[..., 3] = np.clip(halo * 1.4, 0, 255).astype(np.uint8)        # soft paper halo, not a box
    al = a[..., 3:4].astype(np.float32) / 255
    out[..., :3] = (a[..., :3] * al + out[..., :3] * (1 - al)).astype(np.uint8)
    out[..., 3] = np.maximum(out[..., 3], a[..., 3])
    return out, mark_box


def make_stamp(text):
    f = ImageFont.truetype(ANTON, 46)
    probe = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    b = probe.textbbox((0, 0), text, font=f)
    w, h = b[2] - b[0] + 56, b[3] - b[1] + 40
    im = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 10, 10 + w, 10 + h], radius=8, outline=RED_RGB + (255,), width=5)
    d.rounded_rectangle([18, 18, 2 + w, 2 + h], radius=5, outline=RED_RGB + (150,), width=2)
    d.text((10 + 28 - b[0], 10 + 20 - b[1]), text, font=f, fill=RED_RGB + (255,))
    im = im.rotate(3, resample=Image.BICUBIC, expand=True)
    a = np.array(im).astype(np.float32)
    rng = np.random.default_rng(11)                       # worn rubber-stamp ink
    wear = cv2.GaussianBlur(rng.random(a.shape[:2]).astype(np.float32), (0, 0), 1.5)
    a[..., 3] *= np.clip(0.55 + wear, 0, 1) * 0.92
    return a.astype(np.uint8)


def make_end_card(line):
    card = Image.new("RGBA", (W, 700), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    f1, f2 = ImageFont.truetype(ANTON, 150), ImageFont.truetype(ANTON, 70)
    wm = "CREAVISIONS"
    d.text(((W - d.textlength(wm, font=f1)) / 2, 120), wm, font=f1, fill=INK_RGB + (255,))
    d.rectangle([(W - 560) / 2, 330, (W + 560) / 2, 344], fill=RED_RGB + (255,))
    y = 390
    for l in wrap(line.upper(), 24):   # 24: "WOULD YOU HAVE SOLD IT?" stays on one line (v07)
        d.text(((W - d.textlength(l, font=f2)) / 2, y), l, font=f2, fill=RED_RGB + (255,))
        y += 86
    return np.array(card)


def blit(frame, sprite, x, y, opacity=1.0, scale=1.0):
    """Alpha-blend an RGBA sprite (RGB order) onto a BGR float frame at top-left (x, y)."""
    if scale != 1.0:
        sprite = cv2.resize(sprite, (max(1, int(sprite.shape[1] * scale)), max(1, int(sprite.shape[0] * scale))))
        x -= (sprite.shape[1] - sprite.shape[1] / scale) / 2
        y -= (sprite.shape[0] - sprite.shape[0] / scale) / 2
    x, y = int(round(x)), int(round(y))
    h, w = sprite.shape[:2]
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x0 >= x1 or y0 >= y1:
        return
    s = sprite[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32)
    a = (s[..., 3:4] / 255.0) * opacity
    frame[y0:y1, x0:x1] = frame[y0:y1, x0:x1] * (1 - a) + s[..., 2::-1] * a


# ---------- captions (ASS) ----------
def ass_time(t):
    t = max(t, 0)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02}:{t % 60:05.2f}"


def write_ass(words, path, end_t, final_card=0, hold_last=0.4):
    """2-4 words per card, broken at punctuation; the word being spoken turns highlighter yellow.
    final_card=N makes the last N words one card (a takeaway line); hold_last = seconds the last card stays after
    its last word (v11; default 0.4 as before)."""
    cards, cur = [], []
    body = len(words) - final_card if final_card else len(words)
    for i, w_ in enumerate(words[:body]):
        cur.append(i)
        if w_[0][-1] in ".,?!:;" or len(cur) == 3:
            cards.append(cur)
            cur = []
    if cur:
        cards.append(cur)
    if final_card:
        cards.append(list(range(body, len(words))))
    head = (
        "[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\n\n"
        "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, "
        "MarginL, MarginR, MarginV, Encoding\n"
        "Style: Cap,Anton,104,&H00FFFFFF,&H00FFFFFF,&H00161616,&H64161616,0,0,0,0,100,100,1,0,1,7,4,2,80,80,470,1\n\n"
        "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )
    ev = []
    for n, c in enumerate(cards):
        c_start = words[c[0]][1]
        c_end = words[cards[n + 1][0]][1] if n + 1 < len(cards) else min(words[c[-1]][2] + hold_last, end_t)
        for j, wi in enumerate(c):
            s = c_start if j == 0 else words[wi][1]
            e = words[c[j + 1]][1] if j + 1 < len(c) else c_end
            if e <= s:
                continue
            parts = []
            for k in c:
                t = words[k][0].upper()
                parts.append("{\\c&H3FD2FF&}" + t + "{\\c&HFFFFFF&}" if k == wi else t)
            pop = "{\\fscx92\\fscy92\\t(0,90,\\fscx100\\fscy100)}" if j == 0 else ""
            ev.append(f"Dialogue: 0,{ass_time(s)},{ass_time(e)},Cap,,0,0,0,,{pop}{' '.join(parts)}")
    open(path, "w").write(head + "\n".join(ev) + "\n")


# ---------- main ----------
def main():
    spec_path, out = sys.argv[1:3]
    base = os.path.dirname(os.path.abspath(spec_path))
    spec = json.load(open(spec_path))
    rel = lambda p: p if os.path.isabs(p) else os.path.join(base, p)

    narration = rel(spec["narration"])
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                narration], capture_output=True, text=True).stdout) + END_CARD - 0.4
    words = json.load(open(rel(spec["words"])))
    shots = sorted(spec["shots"], key=lambda s: s["start"])
    layers = {s["image"]: ink_layer(rel(s["image"])) for s in shots}
    bg = paper_background()
    hook, mark_box = make_hook(spec.get("hook", ""), spec.get("hook_mark")) if spec.get("hook") else (None, None)
    # stamps: one fixed stamp ("stamp", thumps in at 0.25 s) or a timed counter ("stamps": [{"text", "t"}],
    # each one re-thumps in place of the last at its own time; v10)
    if spec.get("stamps"):
        stamps = [(max(float(x["t"]), 0.25), make_stamp(x["text"])) for x in sorted(spec["stamps"], key=lambda x: x["t"])]
    elif spec.get("stamp"):
        stamps = [(0.25, make_stamp(spec["stamp"]))]
    else:
        stamps = []
    end = make_end_card(spec.get("end_line", ""))
    ass = os.path.join(base, "_captions.ass")
    write_ass(words, ass, dur - END_CARD, spec.get("final_card", 0), spec.get("hold_last", 0.4))

    enc = subprocess.Popen([
        "ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "-", "-i", narration,
        "-filter_complex", f"[0:v]subtitles={ass}:fontsdir={FONTS}[v];[1:a]apad[a]",
        "-map", "[v]", "-map", "[a]", "-t", f"{dur:.2f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)

    n_frames = int(math.ceil(dur * FPS))
    end_start = dur - END_CARD
    for fi in range(n_frames):
        t = fi / FPS
        frame = bg.copy()
        idx = max(i for i, s in enumerate(shots) if s["start"] <= t + 1e-6) if t >= shots[0]["start"] else 0
        s = shots[idx]
        s_end = shots[idx + 1]["start"] if idx + 1 < len(shots) else end_start
        lt = t - s["start"]
        alpha, order = layers[s["image"]]
        sc, rot, dx, dy, op, reveal = shot_state(s.get("motion", "drift"), lt, s_end - s["start"])
        a = alpha * op
        if reveal < 1:
            a = a * np.clip((reveal * 1.15 - order) / 0.08, 0, 1)
        if t >= end_start:                                   # end card: drawing fades back to a watermark
            a = a * (1 - 0.82 * ease_out((t - end_start) / 0.35))
        full, m = place(a.astype(np.float32), sc, rot, dx, dy)
        red, _ = place((a * 0.22).astype(np.float32), sc, rot, dx + 7, dy + 5)   # misregistered red print
        frame = frame * (1 - red[..., None]) + RED * red[..., None]
        frame = frame * (1 - full[..., None]) + INK * full[..., None]

        # callouts, in image coordinates mapped through the same transform
        for c in s.get("callouts", []):
            ct = lt - c.get("at", 0.4)
            if ct <= 0 or t >= end_start:
                continue
            k = ease_out(ct / 0.4)
            h_, w_ = alpha.shape
            px, py = (m @ np.array([c["x"] * w_, c["y"] * h_, 1]))
            ov = np.zeros((H, W), np.float32)
            if c.get("type", "circle") == "circle":
                r = c.get("r", 0.12) * max(w_, h_) * sc
                cv2.ellipse(ov, (int(px), int(py)), (int(r * 1.08), int(r)), -8, -90, -90 + 360 * k, 1.0, 10, cv2.LINE_AA)
            else:
                fx, fy = (m @ np.array([c["from"][0] * w_, c["from"][1] * h_, 1]))
                ex, ey = fx + (px - fx) * k, fy + (py - fy) * k
                cv2.line(ov, (int(fx), int(fy)), (int(ex), int(ey)), 1.0, 10, cv2.LINE_AA)
                if k > 0.95:
                    ang = math.atan2(py - fy, px - fx)
                    for da in (2.6, -2.6):
                        cv2.line(ov, (int(px), int(py)),
                                 (int(px + 44 * math.cos(ang + da)), int(py + 44 * math.sin(ang + da))), 1.0, 10, cv2.LINE_AA)
            frame = frame * (1 - ov[..., None]) + RED * ov[..., None]

        # stamp (thumps in at 0.25 s, or at each counter time), hidden on the end card
        cur = [x for x in stamps if x[0] <= t]
        if cur and t < end_start:
            t0, stamp = cur[-1]
            k = ease_out((t - t0) / 0.18)
            first = len(cur) == 1
            blit(frame, stamp, (W - stamp.shape[1]) / 2, 120, opacity=k if first else 1.0, scale=1.25 - 0.25 * k)

        # hook title card with red marker stroke
        if hook is not None and t < HOOK_END:
            k_in = ease_out(t / 0.25)
            k_out = 1 - ease_out((t - (HOOK_END - 0.25)) / 0.25) if t > HOOK_END - 0.25 else 1
            hx, hy = (W - hook.shape[1]) / 2, 300 - 30 * (1 - k_in)
            blit(frame, hook, hx, hy, opacity=k_in * k_out)
            if mark_box:
                mk = ease_out((t - 0.35) / 0.35)
                if mk > 0:
                    x0, y0, x1, y1 = mark_box
                    ov = np.zeros((H, W), np.float32)
                    xe = x0 + (x1 - x0) * mk
                    cv2.rectangle(ov, (int(hx + x0), int(hy + y0)), (int(hx + xe), int(hy + y1)), 1.0, -1)
                    ov = cv2.GaussianBlur(ov, (0, 0), 1.2) * 0.95 * k_out
                    frame = frame * (1 - ov[..., None]) + RED * ov[..., None]

        if t >= end_start:
            blit(frame, end, 0, 560, opacity=ease_out((t - end_start) / 0.3))

        enc.stdin.write(np.clip(frame, 0, 255).astype(np.uint8).tobytes())
    enc.stdin.close()
    enc.wait()
    os.remove(ass)
    print(f"rendered {out} ({dur:.1f}s)")


if __name__ == "__main__":
    main()
