"""ElevenLabs word timings (tags removed) -> words.json, phrases.json, captions.srt"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
T="Bubble .08 .32 Wrap .4 .64 was .76 .88 rubbish 1.04 1.36 at 1.4 1.44 its 1.52 1.68 first 1.8 1.92 two 2 2.08 jobs. 2.24 2.8 Job 3.04 3.2 one: 3.28 3.84 wallpaper. 4 4.72 In 4.96 5.12 1957, 5.16 6.4 two 6.48 6.56 inventors 6.64 7.12 sealed 7.2 7.44 two 7.52 7.68 pieces 7.76 8.08 of 8.16 8.24 plastic 8.28 8.64 shower 8.72 9.04 curtain 9.12 9.36 together, 9.44 9.92 with 10.04 10.16 air 10.24 10.32 bubbles 10.4 10.72 trapped 10.76 10.96 inside. 11.04 11.72 Textured 12 12.48 walls, 12.56 13.12 for 13.2 13.28 people 13.36 13.6 who 13.68 13.76 find 13.84 14 paint 14.16 14.48 too 14.64 14.8 quiet. 14.96 15.46 It 16.08 16.24 didn't 16.32 16.48 take 16.56 16.72 off. 16.8 17.32 Job 17.6 17.76 two: 17.84 18.48 greenhouse 18.6 18.96 insulation. 19.04 19.88 They 20.08 20.16 tested 20.24 20.56 it. 20.64 20.96 It 21.12 21.2 didn't 21.28 21.44 work. 21.52 22.08 Then 22.32 22.56 IBM 22.72 23.12 needed 23.2 23.44 to 23.48 23.52 ship 23.6 23.76 a 23.84 23.92 delicate 24 24.32 new 24.4 24.48 computer. 24.56 25.36 Finally, 25.6 26.24 a 26.28 26.32 job 26.48 26.72 for 26.76 26.8 bubbles. 26.96 27.56 So 27.84 27.92 it 28 28.08 wasn't 28.16 28.32 a 28.4 28.48 bad 28.6 28.72 invention. 28.8 29.6 It 29.64 29.68 just 29.76 29.92 kept 30 30.08 applying 30.16 30.56 for 30.6 30.64 the 30.72 30.8 wrong 30.92 31.04 jobs. 31.28 31.76 Though 31.84 32.08 one 32.16 32.24 inventor's 32.32 32.88 son, 33.04 33.28 about 33.44 33.6 five, 33.68 34.16 had 34.28 34.4 already 34.64 34.88 found 35 35.12 the 35.2 35.28 best 35.4 35.52 one. 35.6 36.16 Pop 36.24 36.32 it, 36.4 36.8 or 36.84 36.88 save 37.04 37.2 it? 37.28 37.68".split()
W=[[T[i],float(T[i+1]),float(T[i+2])] for i in range(0,len(T),3)]
L=[l.strip() for l in open("script.txt") if l.strip()]
sc=" ".join(L).split(); assert [w[0] for w in W]==sc
json.dump(W,open("words.json","w"))
it=iter(W);P=[]
for l in L:
    r=[next(it) for _ in l.split()]; P.append(dict(text=l,start=r[0][1],end=r[-1][2]))
json.dump(P,open("phrases.json","w"),indent=1)
f=lambda x:f"00:00:{x:06.3f}".replace(".",",")
open("captions.srt","w").write("\n".join(f"{i+1}\n{f(p['start'])} --> {f(p['end'])}\n{p['text']}\n" for i,p in enumerate(P)))
