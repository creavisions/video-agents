"""ElevenLabs word timings (tags removed) -> words.json, phrases.json, captions.srt"""
import json
S="/home/claude/video-agents/log/videos/v05/"
T="This .16 .24 exists .32 .8 because .88 1.2 one 1.28 1.44 man 1.52 1.68 was 1.76 1.92 behind 2 2.24 on 2.28 2.32 his 2.4 2.56 Christmas 2.8 3.04 post. 3.24 3.92 London, 4.16 4.56 1843. 4.64 6.08 Henry 6.24 6.4 Cole's 6.52 6.8 unanswered 6.88 7.28 letters 7.36 7.68 are 7.76 7.84 piling 7.88 8.24 up. 8.32 8.88 His 8.96 9.04 shortcut? 9.12 9.69 The 10.27 10.32 first 10.4 10.64 commercial 10.72 11.2 Christmas 11.4 11.6 card. 11.68 12.32 On 12.4 12.48 the 12.52 12.56 17th 12.64 13.04 of 13.08 13.12 December, 13.2 13.84 John 13.96 14.08 Horsley 14.16 14.64 brings 14.68 14.88 him 14.92 14.96 the 15.04 15.12 design. 15.36 15.92 But 16 16.16 look 16.28 16.4 closely. 16.48 17.44 Something 17.52 17.84 in 17.88 17.92 this 18 18.08 picture 18.16 18.4 is 18.48 18.56 a 18.72 18.8 bit 18.88 18.96 odd. 19.04 19.76 Cole 19.92 20.08 has 20.16 20.24 a 20.32 20.4 thousand 20.48 20.88 printed, 21.08 21.44 a 21.52 21.6 shilling 21.64 21.92 each, 22.04 22.32 with 22.4 22.48 blanks 22.52 22.8 for 22.88 22.96 the 23 23.04 names. 23.24 23.84 Heartfelt, 24 24.56 with 24.64 24.72 the 24.8 24.88 writing 25.08 25.28 done 25.4 25.52 for 25.6 25.76 you. 25.84 25.95 Spotted 26.48 26.8 it? 26.88 27.44 That's 27.52 27.68 a 27.76 27.84 mother 28 28.16 who 28.2 28.24 appears 28.32 28.72 to 28.76 28.8 be 28.84 28.88 giving 28.96 29.12 a 29.28 29.39 small 29.49 29.6 child 29.8 30 a 30.08 30.16 large 30.24 30.48 glass 30.64 30.8 of 30.88 30.96 wine. 31.16 31.68 So 31.76 31.84 a 31.92 32 warm 32.08 32.24 tradition 32.32 32.72 began 32.8 33.12 as 33.16 33.2 a 33.36 33.41 way 33.47 33.52 to 33.6 33.76 save 33.88 34 time. 34.08 34.8 Card 35 35.2 or 35.28 35.36 text? 35.56 35.95".split()
W=[[T[i],float(T[i+1]),float(T[i+2])] for i in range(0,len(T),3)]
sc=open(S+"script.txt").read().split(); assert [w[0] for w in W]==sc,[(a[0],b) for a,b in zip(W,sc) if a[0]!=b]
json.dump(W,open(S+"words.json","w"))
it=iter(W);P=[]
for l in open(S+"script.txt"):
    r=[next(it) for _ in l.split()]; P.append(dict(text=l.strip(),start=r[0][1],end=r[-1][2]))
json.dump(P,open(S+"phrases.json","w"),indent=1)
f=lambda x:f"00:00:{x:06.3f}".replace(".",",")
open(S+"captions.srt","w").write("\n".join(f"{i+1}\n{f(p['start'])} --> {f(p['end'])}\n{p['text']}\n" for i,p in enumerate(P)))
