"""Add short breaths at sentence ends (speech itself untouched) and write captions and
phrase timings from the ElevenLabs word timings. Usage: retime.py raw.mp3 out.wav"""
import json, re, subprocess, sys
import numpy as np
raw, out = sys.argv[1:3]; SR = 44100
# (cut point inside an existing silence, seconds added)
CUTS = [(4.1, .20), (9.2, .40), (14.86, .60), (17.48, .20), (21.65, .20), (24.86, .60), (27.37, .20), (29.09, .65)]
# line -> word start/end times, from creative_get_flow_run_status
T = """This .08 .24|Christmas .32 .72|stocking .8 1.12|has 1.2 1.28|a 1.36 1.44|battery 1.52 1.92|in 1.96 2|it. 2.08 2.44|Guess 2.64 2.8|who 2.88 2.96|it's 3 3.12|waiting 3.28 3.44|for. 3.52 4.08
It's 4.4 4.56|a 4.64 4.72|real 4.88 5.04|US 5.12 5.36|patent 5.44 5.84|from 5.92 6|1996, 6.08 7.36|called 7.48 7.6|the 7.64 7.68|Santa 7.84 8.08|Claus 8.16 8.4|Detector. 8.48 9.15
You 9.44 9.52|hang 9.6 9.68|it 9.76 9.84|by 9.88 9.92|the 10 10.08|fireplace 10.16 10.72|and 10.8 10.88|run 10.96 11.04|a 11.08 11.12|ribbon 11.2 11.44|across 11.52 11.76|the 11.8 11.84|opening, 11.92 12.4
so 12.48 12.56|when 12.64 12.72|someone 12.88 13.04|tugs 13.08 13.36|it, 13.44 13.6|the 13.64 13.68|stocking 13.76 14.08|lights 14.16 14.4|up. 14.48 14.8
But 15.08 15.12|the 15.2 15.24|legal 15.28 15.52|claims 15.6 16|never 16.08 16.32|mention 16.4 16.72|Santa. 16.88 17.45
They 17.68 17.76|just 17.84 17.92|say 18 18.08|it 18.16 18.24|detects 18.44 18.72|when 18.88 19.3|"an 19.64 19.9|entity 20 20.32|enters 20.44 20.72|a 20.8 20.88|dwelling", 20.96 21.6
which 21.84 21.92|is 21.96 22|a 22.08 22.16|rather 22.36 22.56|formal 22.68 22.88|way 22.96 23.12|to 23.16 23.2|describe 23.28 23.6|a 23.68 23.76|man 23.84 23.92|with 24 24.16|presents. 24.2 24.8
The 25.12 25.2|patent 25.28 25.6|only 25.72 25.84|protects 25.92 26.4|how 26.52 26.64|it 26.72 26.8|works. 27 27.3|Catching 27.56 27.92|anyone 28.04 28.24|is 28.28 28.32|up 28.4 28.48|to 28.56 28.64|you. 28.76 29.05
So 29.36 29.44|who 29.52 29.6|do 29.64 29.68|you 29.76 29.92|know 30 30.08|who'd 30.12 30.32|hang 30.4 30.48|one 30.56 30.64|of 30.68 30.72|these? 30.8 31.2"""
a = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",raw,"-f","s16le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout, np.int16)
parts, p = [], 0
for t, add in CUTS:
    i = int(t*SR); print(f"cut {t}: peak {abs(a[i-900:i+900]).max()}/32768")
    s = a[p:i].astype(float); f = np.linspace(1,0,300); s[-300:] *= f
    if parts: s[:300] *= f[::-1]
    parts += [s, np.zeros(int(add*SR))]; p = i
s = a[p:].astype(float); s[:300] *= np.linspace(0,1,300); parts.append(s)
y = np.concatenate(parts).astype(np.int16)
subprocess.run(["ffmpeg","-y","-v","error","-f","s16le","-ac","1","-ar",str(SR),"-i","-",out],input=y.tobytes(),check=True)
m = lambda t: t + sum(add for c, add in CUTS if t > c)
lines = [[(w.rsplit(" ",2)[0], m(float(w.rsplit(" ",2)[1])), m(float(w.rsplit(" ",2)[2]))) for w in l.split("|")] for l in T.split("\n")]
script = [l.split() for l in open("script.txt").read().strip().split("\n")]
assert [[w[0] for w in l] for l in lines] == script
cards = []
for l in lines:
    cur = []
    for k, w in enumerate(l):
        cur.append(w); left = len(l)-k-1
        if re.search(r'[.,?!]"?,?$', w[0]) or (k+1 < len(l) and l[k+1][0].startswith('"')) or (len(cur) == 3 and left != 1) or len(cur) == 4: cards.append(cur); cur = []
    if cur: cards.append(cur)
ts = lambda x: f"{int(x//3600):02}:{int(x%3600//60):02}:{x%60:06.3f}".replace(".", ",")
with open("captions.srt","w") as f:
    for n, c in enumerate(cards):
        e = c[-1][2]+.15
        if n+1 < len(cards):
            nx = cards[n+1][0][1]-.02; e = nx if nx-e < .35 else e
        f.write(f"{n+1}\n{ts(c[0][1])} --> {ts(e)}\n{' '.join(w[0] for w in c).upper()}\n\n"); print(round(c[0][1],2), " ".join(w[0] for w in c))
json.dump({"duration": len(y)/SR, "phrases":[{"text":" ".join(w[0] for w in l),"start":round(l[0][1],2),"end":round(l[-1][2],2)} for l in lines]}, open("phrases.json","w"), indent=1)
print("duration", len(y)/SR)
