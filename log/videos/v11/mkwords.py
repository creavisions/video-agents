"""ElevenLabs word timestamps (generation g0rnQbCwqUppQOgbUNDd) -> words.json, phrases.json, captions.srt.
Tags removed; spoken numbers merged into the numerals the captions show (seventeen eighty-four -> 1784,
sixty-four -> 64, hundred and eleven -> 111). Times divided by the atempo factor. mkwords.py eleven-words.json 1.06"""
import json, os, sys
E = json.load(open(sys.argv[1])); K = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W = [[w["text"], w["start"] / K, w["end"] / K] for w in E if w.get("type", "word") == "word" and not (w["text"].startswith("[") or w["text"].endswith("]"))]
out, i = [], 0
while i < len(W):
    seq = [w[0] for w in W[i:i+3]]
    if seq[:2] == ["seventeen", "eighty-four,"]: out.append(["1784,", W[i][1], W[i+1][2]]); i += 2; continue
    if seq == ["hundred", "and", "eleven"]: out.append(["111", W[i][1], W[i+2][2]]); i += 3; continue
    out.append([{"sixty-four": "64"}.get(W[i][0], W[i][0]), W[i][1], W[i][2]]); i += 1
L = [l.strip() for l in open("script.txt") if l.strip()]
assert [w[0] for w in out] == " ".join(L).split(), ([w[0] for w in out], " ".join(L).split())
json.dump(out, open("words.json", "w"))
it = iter(out); P = []
for l in L:
    r = [next(it) for _ in l.split()]; P.append(dict(text=l, start=round(r[0][1], 3), end=round(r[-1][2], 3)))
json.dump(P, open("phrases.json", "w"), indent=1)
f = lambda x: f"00:00:{x:06.3f}".replace(".", ",")
open("captions.srt", "w").write("\n".join(f"{i+1}\n{f(p['start'])} --> {f(p['end'])}\n{p['text']}\n" for i, p in enumerate(P)))
