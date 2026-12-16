# Kraetos · Day 5 · video #3

**Run:** Wed 16 Dec 2026, 09:11 (Europe/Amsterdam) · **Approval:** Abhinav replied "APPROVE + no comments on insults instead work on better voice…" on 15 Dec 23:43 in thread 1a27ae574ff85b25

- **Topic:** Santa Claus Detector, US Patent 5,523,741, Thomas Cane, filed 19 Aug 1994, granted 4 Jun 1996 · [source](https://patents.google.com/patent/US5523741A/en)
- **Hook:** "This Christmas stocking has a battery in it. Guess who it's waiting for."
- **YouTube:** https://www.youtube.com/watch?v=Hzoey4AKnow (public, category 27, not made for kids)
- **Instagram:** https://www.instagram.com/reel/DhAKgIZKWd7/ (media id 17877951507601717, shared to feed, brand cover)
- **Files:** [mp4](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v03-santa-claus-detector.mp4) · [cover](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v03-santa-claus-detector.jpg) · script, shots, captions in `log/videos/v03/`
- **Length:** 35.45 s (narration 34.25 s, no atempo) · 100 words · ~175 wpm including pauses
- **Voice:** Oliver (`cQM5BVS8WaKITkk3oMfP`), **`eleven_v4`**, one take, default settings · 583 characters including tags · budget 1,615 / 10,000 used
- **Style:** Archive Pop. Hook card "THE STOCKING WITH A BATTERY", 14 shots changing every 1.2-4.8 s, red circles on battery, ribbon and switch, highlighter glow on the lights, the real claim 1 text with "an entity enters a dwelling" highlighted. Last shot repeats the first drawing (loop).

## Source check

Read in full from the Google Patents page and PDF: description, all four claims, all four drawing sheets.
- "for detecting when an entity enters a dwelling": claim 1, exact. None of the four claims names Santa.
- "when said pull cord is tugged, said light source is turned on": claim 1. Battery: claim 3. Decorative ribbon across the chimney opening: description and Fig. 1A.
- Not used, as Solaris asked: how the circuit works, the "folklore" text, who pulls the cord, whether it was sold.

## Voice (Abhinav's note)

- The scheduled prompt names `eleven_multilingual_v2`. Abhinav's reply and the 15 Dec addendum are newer and win, so #3 uses `eleven_v4`. `brand-guide.md` and `project.yaml` are unchanged until he confirms it as the standard.
- Four tags: `[curious]`, `[short pause]`, `[mischievously]`, `[warmly]` (`log/videos/v03/narration.txt`). ElevenLabs' word timings give each tag 0.15 s or less, so none was read aloud.
- The take was 31.2 s, under the 35 s minimum. Instead of slowing it down or paying for a second take, I added 0.2-0.65 s of silence at eight existing pauses (`retime.py`), and +4 dB so it is not quieter than #2.
- Nobody has judged the sound by ear. Asked Abhinav for his opinion in the Live email.

## Tests (per proposal)

1. Open-loop first line. Santa is named at about 8 s. Compare the Instagram skip rate with #2's 55.3% at about 32 h.
2. Closing question about someone you know: "Who do you know who'd hang one of these?"

The voice model, portrait crops and stamp font also changed, so any difference from #2 cannot be credited to the two tests alone.

## Changes and notes

- `scripts/build_video.sh` now draws the stamp in Bitter bold, as the brand guide asks (new file `brand/fonts/Bitter-Bold.ttf`, a static bold cut of the existing font).
- Captions use ElevenLabs' exact word timings instead of `align_captions.py`, which only estimates them.
- The patent number is on the stamp but not spoken.
- Cover set with `cover_url` instead of `thumb_offset`, as for #2.
- The web reader's permission prompt for the patent page timed out with nobody there to answer. The source check uses the copy this run had already downloaded directly from Google Patents.
- No AI label, no voice credit. Playlists skipped (paused). First comment on the Reel is due in the 13:11 engagement run.
- No upload or generation failed or was repeated.
