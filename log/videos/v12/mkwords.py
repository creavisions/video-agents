"""ElevenLabs word timestamps (generation UfvZyThiGZC4NvHqtusL) -> words.json, phrases.json, captions.srt.
Tags removed; spoken numbers merged into the numerals the captions show (two hundred and eighty-two -> 282,
seventeen fifty-one -> 1751, seventeen fifty-two -> 1752). No atempo (take 28.2 s). A 0.5 s beat of silence was
inserted in the audio at 23.55 s (after "didn't."), so later words shift by 0.5 s. mkwords.py eleven-words.json"""
import json, os, sys
E = json.load(open(sys.argv[1])); GAP_AT, GAP = 23.55, 0.5
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sh = lambda t: t + GAP if t >= GAP_AT else t
W = [[w["text"], sh(w["start"]), sh(w["end"])] for w in E if not (w["text"].startswith("[") and w["text"].endswith("]"))]
out, i = [], 0
while i < len(W):
    seq = [w[0] for w in W[i:i+4]]
    if seq == ["two", "hundred", "and", "eighty-two"]: out.append(["282", W[i][1], W[i+3][2]]); i += 4; continue
    if seq[:2] == ["seventeen", "fifty-one"]: out.append(["1751", W[i][1], W[i+1][2]]); i += 2; continue
    if seq[:2] == ["seventeen", "fifty-two,"]: out.append(["1752,", W[i][1], W[i+1][2]]); i += 2; continue
    out.append(W[i]); i += 1
L = [l.strip() for l in open("script.txt") if l.strip()]
assert [w[0] for w in out] == " ".join(L).split(), ([w[0] for w in out], " ".join(L).split())
json.dump(out, open("words.json", "w"))
it = iter(out); P = []
for l in L:
    r = [next(it) for _ in l.split()]; P.append(dict(text=l, start=round(r[0][1], 3), end=round(r[-1][2], 3)))
json.dump(P, open("phrases.json", "w"), indent=1)
f = lambda x: f"00:00:{x:06.3f}".replace(".", ",")
open("captions.srt", "w").write("\n".join(f"{i+1}\n{f(p['start'])} --> {f(p['end'])}\n{p['text']}\n" for i, p in enumerate(P)))
