# Kraetos · Day 3 · video #2

**Run:** Mon 14 Dec 2026, 09:11 (Europe/Amsterdam) · **Approval:** Abhinav replied "APPROVE" on 13 Dec 21:07 in thread 1a2709835ab0f8fe

- **Topic:** Abraham Lincoln, US Patent 6,469 "Buoying Vessels Over Shoals", filed 10 Mar 1849, granted 22 May 1849 · [source](https://patents.google.com/patent/US6469A/en)
- **Hook:** "One US president holds a patent. It's for a boat with water wings."
- **YouTube:** https://www.youtube.com/watch?v=n5r9vYpsiR8 (public, category 27, not made for kids)
- **Instagram:** https://www.instagram.com/reel/Dg7A7Vmu1x6/ (media id 18241131487320078, shared to feed, cover from v02-lincoln-patent.jpg)
- **Files:** [mp4](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v02-lincoln-patent.mp4) · [cover](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v02-lincoln-patent.jpg) · script, shots, captions in `log/videos/v02/`
- **Length:** 37.8 s (narration 36.6 s, no atempo) · 93 words · ~152 wpm
- **Voice:** Oliver (`cQM5BVS8WaKITkk3oMfP`), `eleven_multilingual_v2`, one take · 512 characters · budget 1,032 / 10,000 used
- **Style:** Archive Pop. Hook card "A PRESIDENT'S PATENT", red stamp "US PATENT 6,469 · 1849", highlighter captions, red circles on the chambers (2.2 s and 27.9 s), end card "GENIUS, OR SHOULD HE HAVE STUCK TO POLITICS?". 13 shots, changing every 1.8-3.7 s. Last shot repeats the first frame (loop).

## Source check

Read on Google Patents (primary): title "Buoying vessels over shoals", Abraham Lincoln of Springfield, Illinois; Letters Patent No. 6,469 dated 22 May 1849, application filed 10 Mar 1849. Buoyant chambers with plank or metal top and bottom and "india-rubber cloth" sides, expanded or contracted by turning a main shaft with ropes, by steam or by hand, so vessels pass over bars "without discharging their cargoes". Drawings: Fig. 1 expanded, Fig. 2 contracted, Fig. 3 section.

"Only US president to hold a patent" and "patent model in the Smithsonian": Solaris's sources plus search results from smithsonianmag.com ("Abraham Lincoln Is the Only President Ever to Have a Patent") and the Smithsonian catalogue (si.edu, "Abraham Lincoln's Patent Model", nmah_213141). This run could not open those pages: web fetch needed an approval and those hosts are blocked from the shell. So the script leaves out the stranded-boat origin story and "never built", which I could not check myself.

## Tests (per proposal)

1. Reveal by second 8: circled chambers on screen at 2.2 s, "water wings" at 3.1 s.
2. ~35 s / ~85 words: 37.8 s / 93 words (within 85-100 and 35-45 s).

## What changed from the proposal, and other notes

- Cover reads "LINCOLN'S BOAT PATENT", not "LINCOLN'S FORGOTTEN PATENT": `make_cover.py` wraps at 12 characters and keeps only 2 lines, so the proposed title would lose "PATENT". Highlighter on PATENT, red stamp 1849.
- YouTube title is "One US president holds a patent #shorts" (the full hook is over 60 characters).
- Instagram cover set with `cover_url` (the brand cover) instead of `thumb_offset`, because the cover image is not a frame of the video.
- No AI label, no voice credit on either post.
- Nothing failed.
