# CreaVisions brand guide (video-agents)

**Channel:** CreaVisions (YouTube) · @thecreavisions (Instagram)
**Promise:** Short, funny, true stories from the archive of human ingenuity. Learn something real in 45 seconds, smile while you do.
**Tone:** Educational first, with dry British wit. Curious, warm, a little cheeky, never mean. Inspiring where the story earns it.

## Content scope

Patents are the launch format, not a cage. Any topic works if it fits all four:

1. **True and checkable** (a primary source: patent, archive, paper, museum record)
2. **A surprise** in the first 2 seconds
3. **A smile**: a funny detail, an absurd consequence or a wry line
4. **A takeaway**: the viewer leaves knowing one real thing

**New pillars (Abhinav, 26 Dec 2026, start 8 Jan 2027):**
- **How it works**: the mechanism inside an object, shown by animating its patent or technical drawing step by step (a lock, a zip, a tower crane, a toilet siphon). Hook is the surprising part of the mechanism.
- **What if**: a real fork in history or a physics question, answered with sources (what if Bell had lost the telephone patent race; what if the Romans had used Hero's steam engine). Facts first; the speculation is labelled as speculation and kept to what experts actually say.

Good neighbours to patents: forgotten inventors, odd scientific experiments, the origin of everyday objects, failed products, historical "life hacks", ideas that were 100 years early. Eve proposes, Solaris filters, Abhinav approves.

## Seasonal theme: New Year (Abhinav, 22 Dec 2026)

From the next proposal until **Thursday 7 Jan 2027**, every topic has a New Year angle: celebrating, toasting, counting down, timekeeping, fresh starts or resolutions. It must still pass all four scope tests above (true, surprising, funny, a real takeaway) and have a checkable primary source. From 8 Jan, back to the normal pillar mix.

Starting points for Eve to check (verify every claim and find the patent or record first): the champagne cork wire cage (muselet), early party noisemakers and blowouts, the Times Square ball drop (first in 1907), firework and rocket patents, alarm clocks and early time-keeping devices, calendars and diaries, early fitness and diet gadgets for resolutions.

## Voice

- **Narrator:** "Oliver", British male, ElevenLabs voice id `cQM5BVS8WaKITkk3oMfP`, model `eleven_v4`, default voice settings, one take. Standard since 16 Dec 2026, after Abhinav preferred it in video #3.
- **Delivery:** natural and human. Use a few direction tags where the mood changes (#3 had four: `[curious]`, `[short pause]`, `[mischievously]`, `[warmly]`). Keep tags out of captions.
- **Pace:** lively, about 165 words per minute. If the take runs long, speed up with `atempo` (max 1.15×) rather than rewriting.
- **Writing style:** British spelling, written as someone would say it: contractions and a mix of short and longer sentences, not clipped fragments. One wry aside per video ("which, frankly, is a lot of effort for a hello"). No sarcasm at real people's expense.

## Look: "Archive Pop" v2 (from video #5, Abhinav 17 Dec 2026)

Real archive drawings brought to life on printed paper. Four colours only, one fixed job for each, nothing random.

| Element | Spec |
| --- | --- |
| Paper (background) | `#F3EDE0` with fine grain and a soft vignette |
| Ink (drawings, hook, outlines) | `#161616` |
| Signal red (stamp, hook marker stroke, circles, arrows, end-card question) | `#E63B2E` |
| Highlighter yellow (the spoken word in captions, nothing else) | `#FFD23F` |
| Font | **Anton**, upper case, for every piece of on-screen text (`brand/fonts/Anton-Regular.ttf`) |
| Boxes | No text ever sits on a filled box. |

### The type system: each role has one look, always the same

| Role | Look | Where |
| --- | --- | --- |
| **Captions** (what Oliver says) | White Anton with an ink outline and soft shadow; the word being spoken turns highlighter yellow (Abhinav, 17 Dec 2026) | Lower third, above the platform buttons |
| **Hook** (0–2.6 s) | Ink Anton on the paper with a soft paper halo, one key word underlined by a red marker stroke that draws in | Top third |
| **Source stamp** | Red outline rubber stamp, slightly rotated, worn ink; thumps in at 0.25 s | Top centre |
| **Document text** (quotes, signatures, dates) | Never re-typed: show the source itself as an object and point at it with a red circle or arrow | In the drawing area |
| **End card** | CREAVISIONS in ink, red rule, the question in red | Centre |

### Motion: the drawings are the actors

Drawings are converted to ink on our paper (no white page edges) and shown **whole, at natural size**: no tight crops, push-ins of at most 6 %. Every shot gets one motion:

- **draw**: the line art inks itself in (great for the hook and reveals)
- **pop**: the object springs in and settles
- **slide**: the object slides in from the right
- **swing**: the object sways slowly (hanging, turning or moving things)
- **drift**: a slow push-in

Signature details: the yellow spoken word, a faint red "misprint" offset behind every drawing, red circles and arrows that draw themselves, and a cut every 2–5 s.

Built by `scripts/render_short.py` from a shot spec (see its header). The old `build_video.sh` look (yellow boxes) is retired.

### Thumbnails and covers (1080×1920, also used as the Reel cover)

- 3–5 words in Anton, max 2 lines, one word with the red marker stroke (`scripts/make_cover.py`).
- The single most surprising drawing, large and whole.
- Red stamp with the year.
- Must read at 15% size on a phone grid.

### Later option (needs budget)

Fully animated or AI-generated objects (vidIQ or ElevenLabs video generation) would cost credits per clip. Raise it at the Day 30 review, not before.

## Captions and descriptions

- **YouTube title:** the hook line, under 60 characters, ends with `#shorts`.
- **Description / caption:** 2–3 sentences of story, the question, the source link, 3–5 hashtags.
- Turn on Instagram's own AI label on every Instagram post (Abhinav, 17 Dec 2026). Do **not** add an AI label on YouTube. Do **not** add voice credits or mention in captions or descriptions that the voice is AI.

## Things we never do

- Invent facts, quotes or dates.
- Use other creators' clips, copyrighted music or a real person's voice.
- Mock real people or groups.
