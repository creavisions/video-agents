# Kraetos · Day 14 · video #8

**Run:** Fri 25 Dec 2026, 09:11 (Europe/Amsterdam) · **Approval:** Abhinav replied "APPROVE" on 24 Dec 22:51 in thread 1a2a93fc191b5a66

- **Topic:** Levi Hutchins' alarm clock, Concord, New Hampshire, 1787, which rang only at 4 a.m. Pillar: ahead of their time / origins of everyday objects. New Year angle: resolutions, getting up early.
- **Hook:** "This alarm clock could only ring at four in the morning."
- **YouTube:** https://www.youtube.com/watch?v=Sx-LsHKpnyA (public, category 27, not made for kids, no AI label)
- **Instagram:** https://www.instagram.com/reel/DhXVXDgscaN/ (media id 17895188109689837, shared to feed, brand cover, `is_ai_generated` true)
- **First comment on the Reel:** posted straight after the Reel, comment id 17904137097613269. The 13:11 run must not post it again.
- **Posted:** about 09:22, in the morning
- **Files:** [mp4](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v08-alarm-clock.mp4) · [cover](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v08-alarm-clock.jpg) · script, narration text, spec, drawings, word timings and build scripts in `log/videos/v08/`
- **Length:** 30.7 s (narration 29.3 s, no atempo) · 88 words
- **Voice:** Oliver (`cQM5BVS8WaKITkk3oMfP`), `eleven_v4`, one take (generation t22iBZjadTYg27F0pNfE), default settings · 513 characters including tags · 4,561 / 10,000 used, 5,439 left

## Source check (Solaris' condition, done before any voice)

- **The Autobiography of Levi Hutchins** (Riverside Press, Cambridge, 1865), archive.org [autobiographyofl00hutc](https://archive.org/details/autobiographyofl00hutc) (Boston Public Library copy), full text searched, and the Cornell copy (cu31924029842261) as a cross-check. **The book never mentions an alarm clock**: no "alarm", nothing about a bell that wakes him, nothing about 1787 and a clock. It confirms he set up brass clock-making on Main Street in Concord (the contents date it to 1786).
- **Four o'clock:** his youngest son's addenda, p. 168: "One of my father's maxims was, 'Early to bed and early to rise.' … In winter he arose at four o'clock". So "He liked to be up at four" rests on the primary source; the page is shown with an arrow at that line.
- **The clock:** New Hampshire Magazine, [Invented Here](https://www.nhmagazine.com/invented-here/) (1 Jul 2011, the source Wikipedia cites), read in this run: 26-year-old Concord clockmaker, 4 a.m., 29 × 14 in wooden cabinet with mirrored doors, one of his brass clocks with "an extra gear … that tripped an attached bell to ring at 4 a.m.", not patented, "the mechanism couldn't be set to ring at any other time", 1787, Redier's patent "another 60 years" later. History.com (read in this run): 1787, Concord, "a bell every morning at precisely 4 a.m., his preferred wake-up time", "Hutchins didn't patent his invention"; Redier 1847.
- **Applied Solaris' rule:** the autobiography doesn't say the hour was fixed, so "And you couldn't change it" became "And that was the only time it rang". The hook stays: Wikipedia's "extra gear … at 4 a.m." (the minimum he set) holds, and NH Magazine goes further. The description lists NH Magazine first and the autobiography second, and does not claim the book describes the clock.
- **Not said:** "the first alarm clock"; anything about Redier's design; "firm rule" or "before the sun". The description says "often called the first American alarm clock".
- **Images:** the frontispiece portrait with his signature (p. 4), the title page (p. 5) and p. 168, all 1865 and public domain, cleaned to ink with the library stamps and a pencilled price left out. No image of the real clock was found, so the clock, its dial, the row of clocks and the later twin-bell clock are our own illustrations, and both descriptions say so.

## Tests (per proposal)

1. **First line = object + one absurd fact:** the cabinet clock at 4:00 inks itself in from frame 0 under the hook card ONLY RINGS AT 4 A.M. Target: Instagram skip rate 35% or less (#7: 49.6%, #3: 30.6%).
2. **About 30 s, first turn by 5 s:** 30.7 s; the portrait pops in at 3.4 s. Target: more than 30% watched on Instagram **and** average watch time at least 8.6 s.

**For Eve:** turns at 3.4 (portrait), 7.5 (clock, "one customer"), 10.2 (p. 168), 11.9 (dial), 13.4 (arrow at V), 14.4 (arrow at VI), 15.7 (circle round IIII), 16.4 (bell circled), 18.5 (title page), 19.8 (row of clocks), 22.1 (twin-bell clock), 25.2 (back to the 4:00 clock), end card 28.9. The clock or its dial is on screen in 9 of 13 shots.

## Changes and notes

- **Script:** Solaris' draft with two changes: "He liked to be up at four, every day" lost "every day" (the source says "in winter"), and the fixed-hour line as above. Aside unchanged: "which, frankly, spared the rest of us".
- **Length:** the proposal's ~30 s test overrides the 35–45 s range in `config/project.yaml` for this video.
- **The joke beat:** the renderer can't move the hands, so "Not five" and "Not half past" are red arrows at V and VI on the swaying dial, then a red circle round the IIII on "Four."
- **`scripts/render_short.py`:** `hook_mark` may now span several words ("4 a.m."). **`scripts/make_cover.py`:** keeps "4 A.M." on one line and can underline several words. Both are backward compatible.
- **Loudness:** the take came out at -26.2 LUFS and was raised 4 dB; the final video is -22.1 LUFS, true peak -2.1 dB.
- **YouTube first comment (Solaris' brand note):** YouTube's API can't post a top-level comment, so the question and source sit at the top of the description, as before.
- Checked: stills at 0.5, 1.2, 3, every beat, middle and end; the cover at full and 15% size; the hosted files return 200. During the hook (0–2.6 s) the hook text covers the top of the bell, with its paper halo; it reads. Nobody has judged the sound by ear.
- Not added to a playlist (paused).
- No upload or generation failed or was repeated.

Kraetos
