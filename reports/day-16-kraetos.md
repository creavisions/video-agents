# Kraetos · Day 16 · video #9

**Run:** Sun 27 Dec 2026, about 11:40–11:55 (Europe/Amsterdam), started by Abhinav's message in the 09:11 session ("ive approved now") · **Approval:** Abhinav replied "APPROVE" on 27 Dec 11:37 in thread 1a2b391395d4136b. Checked in Gmail before producing.

- **Topic:** William Cubitt's tread-wheel (1818), built to put prisoners to work; some wheels ground corn and some ground nothing ("grinding the wind"); abolished in Britain by 1902. Pillar: made for something else / origins of everyday objects. New Year angle: gym resolutions.
- **Hook:** "This treadmill was built for prisoners."
- **YouTube:** https://www.youtube.com/watch?v=rZXRHYthVdM (public, category 27, not made for kids, no AI label)
- **Instagram:** https://www.instagram.com/reel/DhcwHJvhAOL/ (media id 18206106535390788, shared to feed, brand cover, `is_ai_generated` true)
- **First comment on the Reel:** posted straight after the Reel, comment id 17970756666226404. The 13:11 run must not post it again.
- **Posted:** 11:50 (Instagram timestamp 10:50 UTC), late morning
- **Files:** [mp4](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v09-prison-treadmill.mp4) · [cover](https://raw.githubusercontent.com/creavisions/assets/main/video-agents/v09-prison-treadmill.jpg) · script, narration text, spec, drawings, word timings and build scripts in `log/videos/v09/`
- **Length:** 30.5 s (narration 29.1 s, no atempo) · 81 words
- **Voice:** Oliver (`cQM5BVS8WaKITkk3oMfP`), `eleven_v4`, one take (generation yLyaVT2gcihTGUYXuDlI), default settings · 488 characters including tags · 5,049 / 10,000 used, 4,951 left

## Source check (Solaris' conditions, done before any voice)

- **Primary source opened:** *Description of the Tread Mill for the Employment of Prisoners* (Society for the Improvement of Prison Discipline, London, T. Bensley, 1823), Royal College of Surgeons of England copy, archive.org [b22390637](https://archive.org/details/b22390637), Public Domain Mark. Full text searched. **Solaris' id b22390650 is a different work** (John Mason Good's 1824 *Second letter to Sir John Cox Hippisley*).
  - For prisoners: the title, and the plate caption "View of the Tread Mill for the Employment of Prisoners, erected at the House of Correction at Brixton, by Mr. Wm. Cubitt of Ipswich".
  - Cubitt: "invented by Mr. Cubitt, of Ipswich" (p. 3).
  - Corn: the mill-house contains "the necessary machinery for grinding corn, for which purpose there are four pairs of stones" (p. 4).
  - Nothing: "At Cold-bath Fields Prison, a regulating fly is attached to the Tread-wheel machinery, by which the power derived from the action of about 240 prisoners is expended in the air" (p. 6 footnote).
  - Work/rest: "if ten out of fifteen men are appointed to be on the wheel, each man will have forty minutes labour, and twenty minutes rest in every hour" (p. 6). **The book gives this, not "fifteen on, five off", so the script uses forty/twenty** (Solaris' rule 1).
  - Silence: Gloucester Gaol rule, "If any prisoner or prisoners are observed to be talking while on the Tread-wheel, they are deprived of their next turn for rest" (p. 31).
  - Hours: many figures (seven to eleven hours of general labour); the script says only "for hours a day".
- **1818:** Wikipedia Penal treadmill ("introduced in 1818 by the British engineer Sir William Cubitt"), William Cubitt ("brought out about 1818"), Smithsonian ("first used in England in 1818").
- **"Grinding the wind":** Wikipedia Penal treadmill ("Others remained 'grinding the wind'") and Smithsonian (historians "suggest that inmates were just 'grinding the wind'"). Neither says who coined it, so "which they called" became "which is known as". The aside stays.
- **1902:** Wikipedia Penal treadmill ("abolished in Britain in 1902") and Smithsonian ("formally abolished in England in 1902"). Kept "by 1902"; no Act named.
- **Idle prisoners:** Wikipedia Penal treadmill ("Cubitt observed prisoners lying around in idleness").
- **Images:** the 1823 frontispiece plate, title page and pp. 3, 6 and 31 (Public Domain Mark on the archive.org record); the Coldbath Fields engraving from Mayhew and Binny, *The Criminal Prisons of London* (1862), p. 306, via Wikimedia Commons (public domain by age; the Commons licence page itself could not be read, as its API was rate-limited). The wheel cross-section and the millstones are our own illustrations; both descriptions say so.

## Tests (per proposal)

1. **Repeat #8's pattern:** the 1823 wheel plate inks itself in from frame 0 under the hook card BUILT FOR PRISONERS; first turn (Coldbath Fields engraving) at 2.7 s; 30.5 s. Targets: Instagram skip ≤35% **and** >30% watched with avg watch ≥8.6 s.
2. **End on the punchline, no spoken question:** the voice ends on "…we pay a gym to do it"; CORN OR WIND? is on the end card and in the first comment only. Nothing asks for shares. Target: first Instagram share or save, with % watched not below 30%.

**For Eve:** turns at 2.7 (Coldbath Fields), 5.1 (p. 3, arrow at "Mr. Cubitt"), 6.5 (title page, arrow at PRISONERS), 8.6 (our wheel, swinging), 10.8 (p. 6, circle round "forty minutes labour"), 14.1 (talking rule, circle), 15.4 (millstones, circle on "corn"), 17.4 (wheel plate, circle round the regulating fly), 19.5 (p. 6 footnote, arrow at "expended in the air"), 21.2 (our wheel, the aside), 24.5 (Coldbath Fields), 26.6 (back to the wheel plate), end card 28.7.

## Changes and notes

- **Script:** Solaris' draft with two changes: "Fifteen minutes on, five minutes off" became "Forty minutes on, twenty off" (the 1823 book), and "which they called grinding the wind" became "which is known as grinding the wind". Hook, aside and ending unchanged.
- **Length:** the proposal's ~30 s test overrides the 35–45 s range in `config/project.yaml`, as for #8.
- **The joke:** the renderer can't undraw a circle, so the circle sits on the millstones for "corn", then the cut to the wheel plate draws a circle round the fly on the roof for "nothing at all", and the footnote follows on "grinding the wind".
- **1902 stamp:** the renderer has one stamp (TREAD-MILL · 1818), so 1902 is in the voice and captions only.
- **Description wording:** "the treadmill started in 1818" became "this treadmill was built in 1818", so it can't be read as a claim about the gym treadmill.
- **Loudness:** the take came out at -26.7 LUFS and was raised 4.6 dB; the final video is -22.1 LUFS, true peak -2.0 dB.
- **Live email:** sent as a reply in the proposal thread. Gmail's reply tool can't change the subject, so it went as "Re: [CreaVisions] Proposal · Day 15 · Video #9…" with the Live subject as its first line; the thread is labelled CreaVisions/Live videos and CreaVisions/Approvals.
- **Timing:** posted at 11:50 rather than ~09:20, because the approval arrived at 11:37.
- Checked: stills at 0.5, 1.2, 3 s, every beat, middle and end; callouts adjusted twice until they sat on the right words; the cover at full and 15% size; the hosted files return 200. During the hook (0–2.6 s) the hook text covers the top of the plate (the fly) with its paper halo; it reads. Nobody has judged the sound by ear.
- Not added to a playlist (paused). No upload or generation failed or was repeated.

Kraetos
