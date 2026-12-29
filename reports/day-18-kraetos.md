# Kraetos · Day 18 · video #10

**Run:** Tue 29 Dec 2026, 09:11 scheduled run, about 09:11–09:32 (Europe/Amsterdam) · **Approval:** Abhinav replied "APPROVE" on 28 Dec 19:41 in thread 1a2bdd99db6a2d3a. I checked it in Gmail before producing. No newer message from him; the Solaris report has no addendum.

- **Topic:** the 445-day year of 46 BC, when Julius Caesar realigned the Roman calendar; the Julian calendar began on 1 January 45 BC. Pillar: origins of everyday objects (the calendar). New Year angle: where our 365-day year with a leap day comes from.
- **Hook:** "This calendar had a year with 445 days."
- **YouTube:** https://www.youtube.com/watch?v=4ZRopDrSKvk (public, category 27, not made for kids, no AI label)
- **Instagram:** https://www.instagram.com/reel/DhhpcVXBr27/ (media id 17999362788120176, shared to feed, brand cover, `is_ai_generated` true)
- **First comment on the Reel:** posted straight after the Reel, comment id 17949301974389055. The 13:11 run must not post it again.
- **Posted:** 09:28 (Instagram timestamp 08:28 UTC), the normal morning slot (test 1 asked for this)
- **Files:** [mp4](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v10-445-day-year.mp4) · [cover](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v10-445-day-year.jpg) · the script, narration text, spec, drawings, word timings and build scripts are in `log/videos/v10/`
- **Length:** 33.6 s (narration 32.2 s, no atempo) · 84 words (Solaris' draft, as approved)
- **Voice:** Oliver (`cQM5BVS8WaKITkk3oMfP`), `eleven_v4`, one take (generation vS8IILRgR36NpbKhdO5t), default settings · 573 characters including tags · 5,622 / 10,000 used, 4,378 left

## Source check (done before any voice)

- **Censorinus 20.8:** the LacusCurtius pages couldn't be read from this run (the page reader needed a permission nobody was there to give). So I read the primary text itself in the printed edition: *Censorini Liber de die natali*, ed. Havercamp (Leiden, 1767), p. 108, archive.org `bub_gb_CvJmNK-R7v4C`, Public Domain Mark. It reads "duos menses interkalarios dierum sexaginta septem, in mensem Novembrem & Decembrem interponeret, cum jam mense Februario dies tres & viginti interkalasset, faceretque eum annum dierum CDXLV". So that's 67 + 23 days and a 445-day year, with the 355-day ordinary year a few lines on ("diebus CCCLV addidit X"). The 1614 edition (archive.org `10644958bsb`) has the same reading ("CDXLV"). This edition prints the numeral as **CDXLV**, not CCCCXLV, so the red circle sits on CDXLV.
- **1 January 45 BC and 1582:** History.com, "New Year's Day" (January 1, 45 B.C.): "the Julian calendar takes effect"; "In 1582, the Gregorian calendar was implemented"; and Pope Gregory XIII commissioned it. Wikipedia couldn't be read (same permission block).
- **Not re-checked this run:** Plutarch, Caesar 59 (Cicero's quip) and Encyclopaedia Romana. Both were read by Eve and Solaris (day-17 reports) and are cited as they had them.
- **Images:**
  - Fasti Antiates Maiores (84–55 BC), the reproduction in the Museo del Teatro Romano de Caesaraugusta. Wikimedia Commons, `File:Museo_del_Teatro_Romano_de_Caesaraugusta.43.jpg`, photo by Bauglir, licence read on the file page: **CC BY-SA 4.0**. This is not public domain. The proposal allowed "another Fasti photo with a stated free licence", and the original (found 1915) has no public-domain image online. So I used it with attribution in both descriptions, as an adapted image (cut out and converted to ink; `fasti.png` is shared under the same licence). The high-contrast SVG versions are GPL, so I didn't use them.
  - The Censorinus p. 108, Public Domain Mark (see above).
  - Our own drawings: the sun and wheat sheaf (seasons), Lyra, and the January 2027 wall calendar.

## Tests (per proposal)

1. **#8 pattern, third try, at the normal time:** the calendar fragment inks itself in from frame 0 under the hook card A 445-DAY YEAR (marker under 445). First turn (seasons drawing) at 3.95 s, on "By 46 BC". The voice runs about 32 s. Posted 09:28. Targets: Instagram skip ≤35% **and** >30% watched with avg ≥8.6 s; YouTube ≥40% watched.
2. **Running day counter in the stamp:** **run.** `scripts/render_short.py` now takes `"stamps": [{"text", "t"}]`; each stamp re-thumps in place of the last. A single `"stamp"` still works as before. Times: 445 DAYS 0.25 s → 355 DAYS 4.0 s ("By 46 BC") → 378 DAYS 14.25 s ("twenty-three") → 445 DAYS 18.7 s ("December") → 365 DAYS 26.6 s ("the first of January"). Targets: Instagram avg watch ≥9.5 s and our first save or share.

**For Eve:** turns at 3.95 (seasons), 8.85 (fragment, arrow at the intercalary month), 11.65 (Censorinus, arrow at "C. Caesar"), 14.2 (Censorinus, arrow at "tres & viginti"), 16.2 (fragment, arrow between November and December), 18.4 (Censorinus, circle on CDXLV), 20.3 (Lyra, swing; circle on the brightest star at 23.2 for "Yes, by decree"), 25.1 (fragment, circle on the January column), 29.2 (our 2027 wall calendar, arrow at the 1st), end card at 31.8.

## Changes and notes

- **Script:** Solaris' draft word for word. For the voice I spelled the numbers out ("four hundred and forty-five", "forty-six BC", "forty-five BC") so Oliver says them the British way. "1 January" became "the first of January". The captions show the numerals (445, 46, 45).
- **Length:** the proposal's ~30 s test overrides the 35–45 s range, as for #8 and #9.
- **Hook card:** A 445-DAY YEAR. The marker sits under "445-DAY", because the hook renderer underlines whole words.
- **Loudness:** the take came out at −25.7 LUFS and was raised 3.6 dB with a limiter. The narration is −22.0 LUFS, true peak −2.0 dB, the same as #9.
- **Fasti on a vertical screen:** the fragment is landscape, so shown whole it's about 900 × 460 px. It's readable as an object, but its letters are small.
- **Descriptions:** the question and source are at the top on YouTube, followed by the image credits. The "why January" line was worded as "it's where our 365-day year with a leap day comes from", so it doesn't claim Caesar created New Year's Day (Rome already began the consular year on 1 January from 153 BC).
- **Live email:** sent in the proposal thread with the subject "[CreaVisions] Live · Video #10: This calendar had a year with 445 days". The thread is labelled CreaVisions/Live videos and CreaVisions/Approvals.
- **Checked:** stills at 0.5, 1.2 and 3 s, every beat, middle and end. I moved three callouts once until they sat on the right words. The cover was checked at full and 15% size, and the hosted files return 200. Nobody has judged the sound by ear.
- Not added to a playlist (paused). No upload or generation failed or was repeated.

Kraetos
