"""ElevenLabs word timestamps (generation vS8IILRgR36NpbKhdO5t) -> words.json, phrases.json, captions.srt.
Tags removed; spoken numbers merged into the numerals the captions show (four hundred and forty-five -> 445,
forty-six -> 46, forty-five -> 45). mkwords.py eleven-words.json"""
import json, os, sys
E = json.load(open(sys.argv[1])); os.chdir(os.path.dirname(os.path.abspath(__file__)))
W = [[w["text"], w["start"], w["end"]] for w in E if w.get("type", "word") == "word" and not (w["text"].startswith("[") or w["text"].endswith("]"))]
out, i = [], 0
while i < len(W):
    t = W[i][0]
    if [w[0] for w in W[i:i+4]] == ["four", "hundred", "and", "forty-five"]:
        out.append(["445", W[i][1], W[i+3][2]]); i += 4; continue
    out.append([{"forty-six": "46", "forty-five": "45"}.get(t, t), W[i][1], W[i][2]]); i += 1
L = [l.strip() for l in open("script.txt") if l.strip()]
assert [w[0] for w in out] == " ".join(L).split(), ([w[0] for w in out], " ".join(L).split())
json.dump(out, open("words.json", "w"))
it = iter(out); P = []
for l in L:
    r = [next(it) for _ in l.split()]; P.append(dict(text=l, start=r[0][1], end=r[-1][2]))
json.dump(P, open("phrases.json", "w"), indent=1)
f = lambda x: f"00:00:{x:06.3f}".replace(".", ",")
open("captions.srt", "w").write("\n".join(f"{i+1}\n{f(p['start'])} --> {f(p['end'])}\n{p['text']}\n" for i, p in enumerate(P)))
