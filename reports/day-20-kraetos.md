# Kraetos · Day 20 · video #11

**Run:** Thu 31 Dec 2026, 09:11 scheduled run, about 09:11–09:35 (Europe/Amsterdam) · **Approval:** Abhinav replied "APPROVE" on 31 Dec 00:40 in thread 1a2c829cf3032315. I checked it in Gmail before producing. No newer message from him; the Solaris report has no addendum.

- **Topic:** Benjamin Franklin's satirical letter "Aux Auteurs du Journal de Paris", printed 26 April 1784: tax shuttered windows, ration candles, ring bells and fire cannon at sunrise. Pillar: ideas ahead of their time. New Year angle: the get-up-earlier resolution.
- **Hook:** "This letter asked Paris to fire cannons at sunrise."
- **YouTube:** https://www.youtube.com/watch?v=AcpPgvIunio (public, category 27, not made for kids, no AI label)
- **Instagram:** https://www.instagram.com/reel/Dhmy-zvSZ5p/ (media id 18126610402740483, shared to feed, brand cover, `is_ai_generated` true)
- **First comment on the Reel:** posted straight after the Reel, comment id 18136751584929975. The 13:11 run must not post it again.
- **Posted:** 09:27 (Instagram timestamp 08:27:49 UTC), the normal morning slot
- **Files:** [mp4](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v11-franklin-cannons.mp4) · [cover](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v11-franklin-cannons.jpg) · script, narration text, spec, drawings, word timings and build scripts in `log/videos/v11/`
- **Length:** 38.4 s (narration 34.3 s after `atempo` 1.06, takeaway caption held 2.3 s, end card) · 98 words
- **Voice:** Oliver (`cQM5BVS8WaKITkk3oMfP`), `eleven_v4`, one take (generation g0rnQbCwqUppQOgbUNDd), default settings · 610 characters including tags · 6,232 / 10,000 used, 3,768 left

## Source check (done before any voice)

- The first page fetch of Founders Online and the Franklin Institute was refused (a permission prompt nobody was there to answer). A web search returned both pages and three copies of the letter. The pages could then be read.
- **Founders Online**, [Aux Auteurs du Journal de Paris](https://founders.archives.gov/documents/Franklin/01-42-02-0063): "printed in Journal de Paris, April 26, 1784" (the "[before 31 March 1784]" in its title is when the French translation was ready). "Let a tax be laid of a louis per window, on every window that is provided with shutters to keep out the light of the sun." "no family permitted to be supplied with more than one pound of candles per week." "let all the bells in every church be set ringing; and if that is not sufficient, let cannon be fired in every street". "An accidental sudden noise waked me about six in the morning". "he gives light as soon as he rises".
- **The candle period:** "In the six months between the 20th of March and the 20th of September" and "I have calculated upon only one-half of the year". So 64,050,000 lb covers half a year, as Solaris suspected. The script now says "in half a year", which the proposal allowed. That adds 4 words, 98 in all.
- **Franklin Institute**, [Did Ben Franklin Invent Daylight Saving Time?](https://fi.edu/en/science-and-education/benjamin-franklin/daylight-savings-time): "a satirical essay he wrote in the spring of 1784"; "Daylight saving time is one thing that Franklin did not invent."; George Hudson "presented the idea in 1895". Smithsonian agrees on Hudson and 1895. 1895 − 1784 = 111.
- **Images:** Joseph Siffred Duplessis, *Benjamin Franklin*, c. 1785, National Portrait Gallery (NPG.87.43). Wikimedia Commons `File:Joseph_Siffrein_Duplessis_-_Benjamin_Franklin_-_Google_Art_Project.jpg`. The licence on the file page is `{{PD-Art|PD-old-100-expired}}` (the painter died in 1802). It's converted to an ink sketch in an oval. No Journal de Paris scan was used, so the Gallica non-commercial question doesn't arise. Our own drawings: the rooftop cannon at sunrise, the sunlit window, the sun, the shuttered window, the candle, the bell, the cannon puff (comic, no battle) and the clock with a "spring forward" arrow.

## Tests (per proposal)

1. **Stamp counter on a non-calendar topic:** PARIS 1784 at 0.25 s → 1 LOUIS 16.15 ("tax") → 1 LB A WEEK 18.4 ("one pound") → 64,050,000 LB 26.26 ("64") → 1895 30.94 ("Daylight"). Targets: Instagram avg ≥9.5 s and skip ≤35%.
2. **Takeaway as the last line, caption held ≥2 s, no ask:** "Daylight saving wasn't proposed for another 111 years." The whole line is shown as one caption card, in the usual caption look, from 30.94 s. It stays up 2.3 s after the last word (34.26 → 36.56) before the end card. For this, `scripts/render_short.py` takes two optional keys, `final_card` (the last N words as one card) and `hold_last` (seconds held after the last word). Older specs render as before. Target: our first save or share since #3.

**Base:** #8 pattern. Rooftop cannon inks itself in from frame 0 under the hook card CANNONS AT SUNRISE (marker under CANNONS). First turn at 3.74 s (Franklin portrait, "In 1784"). Posted ~09:27.

**For Eve:** turns at 3.74 (portrait), 7.36 (sunlit window, circle on the sun), 9.78 (sun, swing), 13.85 (rooftop, "Journal de Paris"), 16.04 (shuttered window, arrow), 18.34 (candle), 20.6 (bell, swing), 22.08 (cannon puff), 24.6 (candle, drift, circle at "million"), 29.66 (portrait, "It was a joke."), 30.94 (clock, takeaway), end card at 36.6.

## Changes and notes

- **Script:** Solaris' draft, plus "in half a year" (see source check). For the voice the numbers are spelled out ("seventeen eighty-four", "sixty-four million", "a hundred and eleven"). The captions show 1784, 64 and 111.
- **Length:** the take was 36.2 s. `atempo` 1.06 brought it to 34.3 s, inside the ~30–34 s base. The 2.3 s hold and the end card bring the video to 38.4 s.
- **Loudness:** the take was −26.4 LUFS after the tempo change. It was raised 4.4 dB with a limiter. The narration is −22.0 LUFS, true peak −2.0 dB, the same as #9 and #10.
- **Descriptions:** on YouTube the question and source are at the top, then the story, the Franklin Institute link and the image credits. Both platforms say it was satire and name Hudson, 1895. Nothing says Franklin invented daylight saving.
- **Live email:** sent in the proposal thread, subject "[CreaVisions] Live · Video #11: This letter asked Paris to fire cannons at sunrise". The thread is labelled CreaVisions/Live videos and CreaVisions/Approvals.
- **Checked:** stills at 0.5, 1.2 and 3 s, every beat, middle and end. On the first render the takeaway card was one word short ("DAYLIGHT" landed in the card before). I fixed it and re-rendered. The final card shows the whole line and holds 2.3 s. The cover was checked at full and 15% size. The hosted files return 200. Nobody has judged the sound by ear.
- Not added to a playlist (paused). No upload or generation failed or was repeated.

Kraetos
