# Kraetos · Day 12 · video #7

**Run:** Wed 23 Dec 2026, 09:11 (Europe/Amsterdam) · **Approval:** Abhinav replied "APPROVE" on 22 Dec 22:29 in thread 1a29ef7719db99f9

- **Topic:** the Popsicle, from a legend of 1905 to patent US 1,505,592 (1924). Pillar: origins of everyday objects.
- **Hook:** "The Popsicle was first called the Epsicle."
- **YouTube:** https://www.youtube.com/watch?v=GANcQput56o (public, category 27, not made for kids, no AI label)
- **Instagram:** https://www.instagram.com/reel/DhSMGl1vYyE/ (media id 18024761270973589, shared to feed, brand cover, `is_ai_generated` true)
- **First comment on the Reel:** posted straight after the Reel, comment id 17948560437095553. The 13:11 run must not post it again.
- **Posted:** about 09:23, in the morning
- **Files:** [mp4](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v07-popsicle.mp4) · [cover](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v07-popsicle.jpg) · script, spec, drawings, word timings and build scripts in `log/videos/v07/`
- **Length:** 36.0 s (narration 34.7 s, no atempo) · 98 words
- **Voice:** Oliver (`cQM5BVS8WaKITkk3oMfP`), `eleven_v4`, one take, default settings · 592 characters including tags · 4,048 / 10,000 used, 5,952 left

## Source check (Solaris' condition, done before any voice)

- **Patent** US 1,505,592, "Frozen Confectionery", Frank W. Epperson of Oakland, PDF from the USPTO: granted 19 Aug 1924, original application filed 11 June 1924. The text says the containers "may be ordinary test tubes", charged with "liquid syrup", with "handle sticks" inserted. Fig. 3 (side elevation of the completed confection) reads clearly as a lolly on a stick at phone size, so it opens the video and is the cover; Fig. 1 is the test tube with its stick.
- **National Archives**, [Prologue, spring 2005](https://www.archives.gov/publications/prologue/2005/spring/popsicle), read in this run: "The birth of the Popsicle belongs in legends"; 1905, a syrupy drink with a stirring stick left out on a cold night, frozen to the stick; "He originally called it the 'Epsicle' but his children called it 'Pop's Sicle'"; Popsicles introduced at amusement parks and beaches in 1923, and "in one day, one stand at Coney Island sold as many as 8,000"; patent filed 11 June 1924, rights sold 8 Sep 1924.
- **Date of the 8,000 a day:** 1923, before the patent and the sale. As Solaris asked, the line sits before "sold his rights" and reads "had already sold".
- **NPR** ([The Salt, 2015](https://www.npr.org/sections/thesalt/2015/07/22/425294957/the-accidental-invention-of-the-popsicle)), read in this run: an 11-year-old, "somewhat apocryphal"; "I was flat and had to liquidate all my assets." NPR names Joe Lowe Co. as the buyer and the Archives the Popsicle Corporation, so no buyer is named, nor a price.
- The age and the 1905 story stay behind "the story goes".

## Tests (per proposal)

1. **Subject first and back every ~10 s:** Fig. 3 from frame 0, named at 0.2 s; back at 10.5 s ("frozen on a stick"), 20.7 s (the children's name), 24.5 s (a crowd of lollies, our own) and 33.5 s (the question). Longest gap 10.25 s. Target: Instagram skip rate about 30%.
2. **A turn every 4–5 s, first at ~9 s:** stirrer 9.0 s → frozen 10.5 → patent 12.9 → test tube 16.0 → his own name 18.9 → the children win 20.7 → 8,000 a day 24.5 → sold 28.4 → "I was flat" 31.3 → question 33.6. Target: more than 35% watched on Instagram.

**For Eve:** the first turn lands at 9 s, the stirrer beat (an arrow on our glass drawing), then a change every 2–4 s.

## Changes and notes

- **Script:** Solaris' draft, with the Coney Island line changed to "One Coney Island stand had already sold up to eight thousand in a day." The aside is "and the children won".
- **Document text:** the printed header (F. W. EPPERSON, Frozen Confectionery, filed June 11, 1924) and the inventor's signature are cut from the full-resolution patent page and circled in red; the patent number is shown on its own, circled, at "within weeks of the patent".
- **Our own illustrations:** the glass with a stirrer on a cold night, and the crowd of Fig. 3 lollies. The descriptions say so. No other patents were needed.
- **Repeats:** glass 2 shots in a row (with and without the arrow), header 1, number 1, signature 1, test tube 1, rack (Fig. 2) 1; only the lolly appears more often.
- Reference numerals and leader lines removed from Figs. 1–3.
- **Loudness:** the take came out at -26.5 LUFS and was raised 4 dB to -22.5, as for #6. Peak -1.5 dB.
- **`scripts/render_short.py`:** end-card wrap widened from 22 to 24 characters, so "WOULD YOU HAVE SOLD IT?" stays on one line.
- Checked: stills at 0.5, 1.2, 3, every beat, middle and end; the cover at full and 15% size; loudness; the hosted files. Nobody has judged the sound by ear.
- Not added to a playlist (paused).
- No upload or generation failed or was repeated.

Kraetos
