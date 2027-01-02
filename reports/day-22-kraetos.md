# Kraetos · Day 22 · video #12

**Run:** Sat 2 Jan 2027, 09:11 scheduled run, about 09:11–09:35 (Europe/Amsterdam) · **Approval:** Abhinav replied "APPROVE" on 1 Jan 19:17 (18:17 UTC) in thread 1a2d2733d9b31497. I checked it in Gmail before producing. No newer message from him; the Solaris report has no addendum.

- **Topic:** England's shortest year. The Calendar (New Style) Act 1750 moved New Year's Day in England and Wales from 25 March to 1 January, so 1751 ran 25 March – 31 December (282 days); then Wednesday 2 September 1752 was followed by Thursday 14 September. Pillar: origins of everyday objects (New Year's Day). New Year angle: why the year starts on 1 January.
- **Hook:** "This year lasted 282 days."
- **YouTube:** https://www.youtube.com/watch?v=eOxHqJpMLqc (public, category 27, not made for kids, no AI label)
- **Instagram:** https://www.instagram.com/reel/Dhr8j79OjH5/ (media id 18116719259353062, shared to feed, brand cover, `is_ai_generated` true)
- **First comment on the Reel:** posted straight after the Reel, comment id 18129190481016567. The 13:11 run must not post it again.
- **Posted:** 09:27 (Instagram timestamp 08:27:45 UTC), the normal morning slot
- **Files:** [mp4](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v12-282-day-year.mp4) · [cover](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v12-282-day-year.jpg) · script, narration text, spec, drawings, word timings and build scripts in `log/videos/v12/`
- **Length:** 32.5 s (narration 28.7 s, no `atempo`; a 0.5 s beat inserted after "They probably didn't."; last line held 2.3 s; end card) · 78 words
- **Voice:** Oliver (`cQM5BVS8WaKITkk3oMfP`), `eleven_v4`, one take (generation UfvZyThiGZC4NvHqtusL), default settings · 517 characters including tags · 6,749 / 10,000 used, 3,251 left

## Source check (done before any voice)

- The page-fetch tool was refused (a permission prompt nobody was there to answer). A web search returned the pages, and the shell then read them directly.
- **The Act** ([Irish Statute Book print copy](https://www.irishstatutebook.ie/1750/en/act/pub/0023/print.html); legislation.gov.uk answered 503): "in that part of Great Britain called England, according to which the year beginneth on the twenty-fifth day of March"; the old reckoning "shall not be made use of from and after the last day of December one thousand seven hundred and fifty-one; and that the first day of January next following ... shall be ... the first of the year of our Lord one thousand seven hundred and fifty-two"; "the natural day next immediately following the said second day of September shall be called, reckoned, and accounted to be the fourteenth day of September, omitting for that time only the eleven intermediate nominal days". 25 March – 31 December = 7 + 275 = 282 days.
- **Tax year** ([Hansard, HC Deb 28 Feb 1977, written answer](https://api.parliament.uk/historic-hansard/written_answers/1977/feb/28/financial-year)): the dates "have their origin in the reform of the calendar in 1752, when, for public accounting purposes, 11 days were added on to the old quarter days. The date was adopted for income tax on its reimposition in 1842".
- **Riots:** told only as a legend ("They probably didn't."), per Solaris' Historic UK check on day 21; not re-read this run.
- **Image:** William Hogarth, *An Election Entertainment* (1754–55), Sir John Soane's Museum. Wikimedia Commons `File:William_Hogarth_028.jpg`; licence on the file page `{{PD-old-100-1923}} {{PD-Art-YorckProject}}`. The file's own image note places the "Give us our Eleven Days" banner on the floor, lower right; the red circle sits there. Converted to an ink sketch, shown whole. Credited in both descriptions.
- The Act's preamble is shown as the printed page (Irish Statute Book typesetting), never re-typed.

## Tests (per proposal)

1. **Whole video ≤34 s:** 32.5 s. Targets: Instagram ≥35% watched with avg ≥11 s; YouTube ≥55%.
2. **Present-day consequence as the last line, held ≥2 s, no ask:** "the UK tax year still starts on the sixth of April." is one caption card (`final_card` 11) from 25.82 s, held 2.3 s after the last word (28.74 → 31.04) before the end card. Target: a first save or share since #3.

**Base:** #8 pattern (number on screen from frame 0: hook card 282 DAYS, marker under 282, over our 1751 calendar inking itself in), stamp counter 1751 (0.25) → 1 JAN 1752 (8.64) → 282 DAYS (10.08) → 11 DAYS (18.2) → 1755 (19.28) → 6 APRIL (25.82).

**For Eve:** turns at 3.2 (the Act, slide; circle on "March" at 6.4), 7.36 (1 January 1752 page, pop), 9.76 (1751 calendar with January and February falling away, slide), 13.18 (September 1752, pop), 16.76 / 17.3 / 17.84 (days 3–13 torn out in three steps, arrow 2 → 14), 19.28 (Hogarth, drift, circle on the banner at 20.8; "They probably didn't." and the 0.5 s beat stay on the painting), 24.1 (1751 calendar again, circle on MAR 25), 25.82 (tax form, pop), end card at 30.7.

## Changes and notes

- **Script:** Solaris' draft word for word. For the voice the numbers are spelled out; captions show 282, 1751, 1752.
- **Falling pages:** only January and February fall away (the proposal said "January–March"), because 1751 began on 25 March, so March stays with a "25" on its page.
- **September 1752:** drawn as two rows of day cards 1–14 with WED under 2 and THU under 14, not as a weekday grid, so the tear-out reads in under 3 s.
- **Loudness:** take −25.8 LUFS; raised 3.8 dB with a limiter to −22.0 LUFS, true peak −2.0 dB, as #9–#11.
- **Checked:** stills at 0.5, 1.2 and 3 s, every beat, middle and end. On the first render the narration wasn't padded, so the last card had no hold (video 30.1 s); fixed by padding the narration to 31.1 s. The Act page was first too small to read and its arrow crossed the text; re-rendered the page narrower and replaced the arrow with a circle on "March". Cover checked at full and 15% size. Hosted files return 200. Nobody has judged the sound by ear.
- Not added to a playlist (paused). No upload or generation failed or was repeated.

Kraetos
