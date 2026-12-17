#!/usr/bin/env python3
"""Estimate word timings from narration audio without a speech recogniser.

Splits the audio into voiced spans (ffmpeg silencedetect), then spreads the
script's words across voiced time in proportion to their spoken length.
Pauses are matched to punctuation where possible, so captions stay in sync
at phrase level. Outputs captions (SRT, 2-4 words per card) and a JSON list
of phrase timings that the shot list can use.

Usage:
  align_captions.py narration.wav script.txt out.srt out_phrases.json [--spoken "556,248=five fifty-six two forty-eight"]
"""
import json
import re
import subprocess
import sys

NUM_WORDS = {"1896": "eighteen ninety six"}


def voiced_spans(audio, noise="-35dB", min_sil=0.22):
    out = subprocess.run(
        ["ffmpeg", "-i", audio, "-af", f"silencedetect=n={noise}:d={min_sil}", "-f", "null", "-"],
        capture_output=True, text=True).stderr
    dur = float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", audio],
        capture_output=True, text=True).stdout)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    spans, t = [], 0.0
    for s, e in zip(starts, ends + [dur] * (len(starts) - len(ends))):
        if s > t:
            spans.append((t, s))
        t = e
    if t < dur - 0.05:
        spans.append((t, dur))
    return spans, dur


def weight(word, spoken):
    w = spoken.get(word.strip(".,?!:;"), word)
    return len(re.sub(r"[^A-Za-z0-9 ]", "", w)) + 1.5


def main():
    audio, script, srt_out, phr_out = sys.argv[1:5]
    spoken = dict(NUM_WORDS)
    for a in sys.argv[5:]:
        if "=" in a:
            k, v = a.split("=", 1)
            spoken[k.strip(".,")] = v
    text = open(script).read().split("\n")
    lines = [l.strip() for l in text if l.strip()]
    words, line_of = [], []
    for i, l in enumerate(lines):
        for w in l.split():
            words.append(w)
            line_of.append(i)
    spans, dur = voiced_spans(audio)
    voiced = sum(e - s for s, e in spans)
    ws = [weight(w, spoken) for w in words]
    tot = sum(ws)

    def at(v):  # voiced-time offset -> real time
        for s, e in spans:
            if v <= e - s:
                return s + v
            v -= e - s
        return dur

    times, acc = [], 0.0
    for w in ws:
        a = acc
        acc += w / tot * voiced
        times.append((at(a), at(acc)))

    # Snap: words ending in punctuation should end where a real pause starts.
    gaps = [(spans[k][1], spans[k + 1][0]) for k in range(len(spans) - 1)]
    # Global monotonic match (DP) of punctuation boundaries to pauses, so one
    # early mismatch cannot shift every later caption.
    bounds = [i for i, w in enumerate(words[:-1]) if re.search(r"[.,?!:;]$", w)]
    nb, ng = len(bounds), len(gaps)
    anchors = [(-1, 0.0, 0.0)]  # (word index, end time, next start)
    if nb and ng:
        INF = float("inf")
        SKIP = 3.0  # cost of leaving a boundary unmatched
        # dp[b][g]: best cost for first b boundaries using first g gaps
        dp = [[INF] * (ng + 1) for _ in range(nb + 1)]
        bk = [[None] * (ng + 1) for _ in range(nb + 1)]
        for g in range(ng + 1):
            dp[0][g] = 0.0
        for b in range(1, nb + 1):
            est = times[bounds[b - 1]][1]
            for g in range(0, ng + 1):
                best, how = dp[b - 1][g] + SKIP, "skipb"
                if g > 0:
                    if dp[b][g - 1] < best:
                        best, how = dp[b][g - 1], "skipg"
                    c = dp[b - 1][g - 1] + abs(gaps[g - 1][0] - est)
                    if c < best:
                        best, how = c, "match"
                dp[b][g], bk[b][g] = best, how
        b, g, matched = nb, ng, []
        while b > 0:
            how = bk[b][g]
            if how == "match":
                matched.append((bounds[b - 1], gaps[g - 1]))
                b, g = b - 1, g - 1
            elif how == "skipg":
                g -= 1
            else:
                b -= 1
        for i, (gs, ge) in reversed(matched):
            anchors.append((i, gs, ge))
    anchors.append((len(words) - 1, spans[-1][1], None))
    for (i0, _, t0), (i1, t1, _) in zip(anchors, anchors[1:]):
        seg = list(range(i0 + 1, i1 + 1))
        sw = sum(ws[j] for j in seg) or 1
        sub = [(max(s, t0), min(e, t1)) for s, e in spans if e > t0 and s < t1]
        sv = sum(e - s for s, e in sub) or (t1 - t0)

        def at2(v):
            for s, e in sub:
                if v <= e - s:
                    return s + v
                v -= e - s
            return t1
        a = 0.0
        for j in seg:
            b = a + ws[j] / sw * sv
            times[j] = (at2(a), at2(b))
            a = b

    # Captions: break at punctuation or every 3 words.
    cards, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        if re.search(r"[.,?!:;]$", w) or len(cur) == 3:
            cards.append(cur)
            cur = []
    if cur:
        cards.append(cur)

    def ts(x):
        h, m = int(x // 3600), int(x % 3600 // 60)
        return f"{h:02}:{m:02}:{x % 60:06.3f}".replace(".", ",")

    with open(srt_out, "w") as f:
        for n, c in enumerate(cards, 1):
            s, e = times[c[0]][0], times[c[-1]][1]
            if n < len(cards):
                e = max(e, times[cards[n][0]][0] - 0.02)
            txt = " ".join(words[i] for i in c).upper()
            f.write(f"{n}\n{ts(s)} --> {ts(e)}\n{txt}\n\n")

    phrases = []
    for i, l in enumerate(lines):
        idx = [k for k, li in enumerate(line_of) if li == i]
        phrases.append({"text": l, "start": round(times[idx[0]][0], 2), "end": round(times[idx[-1]][1], 2)})
    json.dump({"duration": dur, "phrases": phrases}, open(phr_out, "w"), indent=1)
    # Word timings in the same format ElevenLabs timestamps give ([word, start, end]), for render_short.py.
    wpath = phr_out.rsplit(".", 1)[0] + "-words.json"
    json.dump([[w, round(a, 3), round(b, 3)] for w, (a, b) in zip(words, times)], open(wpath, "w"))
    print(json.dumps(phrases, indent=1))


if __name__ == "__main__":
    main()
