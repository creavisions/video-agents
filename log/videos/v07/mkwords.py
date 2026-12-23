"""ElevenLabs word timestamps (generation ZeLMey7RcFaEWZWKMUbu, tags removed) -> words.json, phrases.json, captions.srt
   mkwords.py eleven.json   (the generation's "words" list as returned by the API)"""
import json, os, sys
E = json.load(open(sys.argv[1]))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W = [[w["text"], w["start"], w["end"]] for w in E if not (w["text"].startswith("[") or w["text"].endswith("]"))]
L = [l.strip() for l in open("script.txt") if l.strip()]
assert [w[0] for w in W] == " ".join(L).split(), "script and timestamps differ"
json.dump(W, open("words.json", "w"))
it = iter(W); P = []
for l in L:
    r = [next(it) for _ in l.split()]; P.append(dict(text=l, start=r[0][1], end=r[-1][2]))
json.dump(P, open("phrases.json", "w"), indent=1)
f = lambda x: f"00:00:{x:06.3f}".replace(".", ",")
open("captions.srt", "w").write("\n".join(f"{i+1}\n{f(p['start'])} --> {f(p['end'])}\n{p['text']}\n" for i, p in enumerate(P)))
