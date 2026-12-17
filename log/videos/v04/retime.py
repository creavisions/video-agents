"""Add short breaths at sentence ends (speech untouched, +3.5 dB to match #3) and write captions and phrase
timings from the ElevenLabs word timings (words.json). Usage: retime.py raw.mp3 out.wav"""
import json, re, subprocess, sys
import numpy as np
raw, out = sys.argv[1:3]; SR = 44100
CUTS = [(11.3, .30), (18.0, .15), (28.4, .35), (32.35, .35)]  # (cut point inside an existing silence, seconds added)
a = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",raw,"-af","volume=3.5dB","-f","s16le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout, np.int16)
parts, p = [], 0
for t, add in CUTS + [(len(a)/SR, 0)]:
    i = int(t*SR); s = a[p:i].astype(float)
    if add: print(f"cut {t}: peak {abs(a[i-900:i+900]).max()}/32768"); s[-300:] *= np.linspace(1,0,300)
    if p: s[:300] *= np.linspace(0,1,300)
    parts += [s, np.zeros(int(add*SR))]; p = i
y = np.concatenate(parts).astype(np.int16)
subprocess.run(["ffmpeg","-y","-v","error","-f","s16le","-ac","1","-ar",str(SR),"-i","-",out],input=y.tobytes(),check=True)
m = lambda t: t + sum(add for c, add in CUTS if t > c)
it = iter(json.load(open("words.json"))); lines = []
for l in open("script.txt").read().strip().split("\n"):
    row = []
    for w in l.split():
        g, s, e = next(it); assert g.replace("...", ",") == w, (g, w); row.append((w, m(s), m(e)))
    lines.append(row)
DUR = len(y)/SR + 1.2; END = DUR - 1.8
cards = []
for n, l in enumerate(lines):
    if n == len(lines)-1: cards.append(l); break
    cur = []
    for k, w in enumerate(l):
        cur.append(w); left = len(l)-k-1
        if re.search(r'[.,?!]"?[.,]?$', w[0]) or (k+1 < len(l) and l[k+1][0].startswith('"')) or (len(cur) == 3 and left != 1 and not (k+2 < len(l) and l[k+2][0].startswith(chr(34)))) or len(cur) == 4: cards.append(cur); cur = []
    if cur: cards.append(cur)
ts = lambda x: f"{int(x//3600):02}:{int(x%3600//60):02}:{x%60:06.3f}".replace(".", ",")
with open("captions.srt","w") as f:
    for n, c in enumerate(cards):
        e = c[-1][2]+.15
        if n+1 < len(cards):
            nx = cards[n+1][0][1]-.02; e = nx if nx-e < .35 else e
        e = min(e, END)  # the end card takes over the question
        f.write(f"{n+1}\n{ts(c[0][1])} --> {ts(e)}\n{' '.join(w[0] for w in c).upper()}\n\n"); print(round(c[0][1],2), round(e,2), " ".join(w[0] for w in c))
json.dump({"duration": len(y)/SR, "phrases":[{"text":" ".join(w[0] for w in l),"start":round(l[0][1],2),"end":round(l[-1][2],2)} for l in lines]}, open("phrases.json","w"), indent=1)
print("narration", len(y)/SR, "video", DUR, "end card", END)
