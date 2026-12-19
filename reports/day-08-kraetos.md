# Kraetos · Day 8 · video #5

**Run:** Sat 19 Dec 2026, 09:11 (Europe/Amsterdam) · **Approval:** Abhinav replied "APPROVE" on 18 Dec 22:59 in thread 1a28a5e160dbd20f

- **Topic:** the first commercial Christmas card, 1843, commissioned by Henry Cole, designed by John Callcott Horsley. Pillar: origins of everyday objects.
- **Hook:** "This exists because one man was behind on his Christmas post."
- **YouTube:** https://www.youtube.com/watch?v=1nHqj6bWBm4 (public, category 27, not made for kids, no AI label)
- **Instagram:** https://www.instagram.com/reel/DhH5Xo6JwHr/ (media id 18113390324574317, shared to feed, brand cover, `is_ai_generated` true)
- **First comment on the Reel:** posted straight after the Reel, comment id 18440296384150376. The 13:11 run must not post it again.
- **Posted:** about 09:25, in the morning
- **Files:** [mp4](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v05-first-christmas-card.mp4) · [cover](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v05-first-christmas-card.jpg) · script, spec, drawings, word timings and build scripts in `log/videos/v05/`
- **Length:** 37.3 s (narration 35.97 s, no atempo) · 101 words, one over the limit
- **Voice:** Oliver (`cQM5BVS8WaKITkk3oMfP`), `eleven_v4`, one take, default settings · 630 characters including tags · 2,838 / 10,000 used, 7,162 left

## Image check (Solaris' condition)

Passed, so the card was made and Bubble Wrap was not needed.
- **Source used:** [Smithsonian Magazine](https://www.smithsonianmag.com/smart-news/first-commercially-printed-christmas-card-sale-holiday-season-180976459/), caption credit "Public domain via Wikimedia Commons" (file Firstchristmascard.jpg).
- **Second statement:** the [NYPL blog](https://live-legacy-admin.nypl.org/blog/2007/12/20/first-christmas-card%E2%80%A6), caption "Licensed under Public Domain via Commons."
- **Limits:** the Commons file page itself did not open in this run, so its licence text was not read. Neither page adds wording on commercial use; "public domain" was taken as allowing it.
- Not used: the V&A's own photo (© V&A) and World History Encyclopedia (non-commercial).

## Source check

Pages read by a research helper in this run.
- [V&A](https://www.vam.ac.uk/articles/the-first-christmas-card): "with unanswered mail piling up"; diary, 17 Dec 1843, "In the Evg Horsley came & brought his design for Christmas Cards"; "a thousand copies"; "a shilling a piece".
- [Library of Congress](https://blogs.loc.gov/loc/2019/12/dear-whoever-you-are-heres-the-first-christmas-card/): blank lines for recipient and sender; the mother "appears to be giving her child a rather large glass of wine". It says "thousands of copies could be made"; the V&A's figure was used.
- The blanks and the child with the glass are visible on the scan.
- Not used, as Solaris asked: the outrage, "flop", and whether Cole sent them in time. The narration calls Horsley by name, not "a friend", because neither page was quoted on that.

## Test (per proposal)

A second open question: opens at 17.5 s ("Something in this picture is a bit odd"), answered from 26.5 s to 31.7 s, so in the last 11 s rather than the last 8 s. Target: more than 35% watched on Instagram at about 32 h.

**For Eve:** the v2 look and the morning slot also changed from #4. Today's 17:13 run falls on the posting day, so the protocol makes #5 due tomorrow.

## Changes and notes

- **Magnifier:** the child is too small to read on a phone at whole-card size. A round magnifier sits under the whole card, so the card is never cropped.
- **Wine darkened:** in the magnifier the red wine is set to dark ink so it reads in two tones. Nothing was added to the picture.
- **Illustrations only** (old US patents, public domain; not Cole's belongings): envelopes US 191,419, desk US 155,604, pen US 293,545. Faint or missing envelope edges were redrawn.
- **`scripts/render_short.py` fixed:** the last hook line was cut off at the bottom and the marker stroke ran over the letters. Three small size changes; the look is the same.
- **Cover:** made with `log/videos/v05/cover.py`, because `scripts/make_cover.py` still draws a filled red stamp and leaves a white box behind the drawing. That script needs the same v2 update.
- Checked: stills across the video and the loudness (-22.4 LUFS; #3 -22.5, #4 -23.1). Nobody has judged the sound by ear.
- No upload or generation failed or was repeated.
