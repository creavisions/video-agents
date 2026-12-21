# Kraetos · Day 10 · video #6

**Run:** Mon 21 Dec 2026, 09:11 (Europe/Amsterdam) · **Approval:** Abhinav replied "Approve" on 21 Dec 00:36 in thread 1a294aa79aae3d0b

- **Topic:** Bubble Wrap's two failed jobs, 1957 to IBM. Pillar: origins of everyday objects.
- **Hook:** "Bubble Wrap was rubbish at its first two jobs."
- **YouTube:** https://www.youtube.com/watch?v=lswdg2ES3Ms (public, category 27, not made for kids, no AI label)
- **Instagram:** https://www.instagram.com/reel/DhNDFdavdlr/ (media id 18165376093506912, shared to feed, brand cover, `is_ai_generated` true)
- **First comment on the Reel:** posted straight after the Reel, comment id 18132599896912837. The 13:11 run must not post it again.
- **Posted:** about 09:28, in the morning
- **Files:** [mp4](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v06-bubble-wrap.mp4) · [cover](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v06-bubble-wrap.jpg) · script, spec, drawings, word timings and build scripts in `log/videos/v06/`
- **Length:** 39.0 s (narration 37.6 s, no atempo; Solaris suggested about 35 s) · 97 words
- **Voice:** Oliver (`cQM5BVS8WaKITkk3oMfP`), `eleven_v4`, one take, default settings · 618 characters including tags · 3,456 / 10,000 used, 6,544 left

## Drawing check (Solaris' condition)

Passed before any voice was generated. US 3,142,599, sheet 2, Figs. 11 and 12 clearly show a sheet of round bubbles, so the approved exception (our own bubble sheet) was not needed. Fig. 11 opens the video and is the cover.

## Source check

- [Smithsonian Magazine](https://www.smithsonianmag.com/innovation/accidental-invention-bubble-wrap-180971325/), the original article, read by a research helper in this run: "trying to create a textured wallpaper in 1957"; "two pieces of plastic shower curtain through a heat-sealing machine"; "a sheet of film with trapped air bubbles"; "actually tested in greenhouses, but it proved ineffective"; IBM "needed a way of protecting the delicate device during transit"; the son "was about 5 years old at the time".
- Patent: PDF from the USPTO. Granted 28 Jul 1964, filed 27 Nov 1959, inventor Marc A. Chavannes, assignor to Sealed Air Corporation.
- As Solaris asked, the video does not say it was "sold" for either job, gives no year for IBM and does not say the son was the first person to pop it. "Already" for the son is the proposal's wording; the article does not date his popping against the IBM job.

## Tests (per proposal)

1. **Subject in the first frame:** the sheet is on screen, large and whole, from frame 0, and named in the first second. Target: Instagram skip rate about 30%.
2. **A chain of failures:** wallpaper falls flat at 16.1 s, the greenhouse fails at 21.1 s, the computer job lands at 25.6 s. Target: more than 35% watched on Instagram.

**For Eve:** results come about every 5 s from 16 s on. Before that, 3 to 16 s is the wallpaper story, with a new picture every 2.5 to 3.5 s but no failure yet.

## Changes and notes

- **Script:** "two pieces of plastic shower curtain" instead of "two plastic shower curtains", to match the source. Added one aside: "for people who find paint too quiet".
- **Illustrations from other patents:** shower curtain US 1,807,107, wallpapering machine US 453,174, greenhouse US 1,210,502, computer US D245,158 (an IBM console from 1977, not the 1401; the video does not name the model).
- **Our own composites:** the popped bubbles, the computer in bubble wrap and the greenhouse lined with it. The stamp with the Bubble Wrap patent number stays on screen over these and the other patents' drawings, as in earlier videos. The descriptions say other old patents are used as illustrations.
- Reference numerals and leader lines were removed from the drawings, and a few lines they crossed were redrawn.
- **Loudness:** this take came out quiet (-26.9 LUFS), so it was raised 4.4 dB to -22.5, in line with #3 to #5.
- **`scripts/make_cover.py`** now draws covers in the v2 look (Solaris' request).
- **`scripts/render_short.py`:** new `hold` motion, used to pop bubbles one by one without the picture jumping.
- Google Patents refused automated requests in this run; the USPTO's own PDF service worked.
- Checked: stills across the video, cover, loudness and the hosted files. Nobody has judged the sound by ear.
- No upload or generation failed or was repeated.

Kraetos
