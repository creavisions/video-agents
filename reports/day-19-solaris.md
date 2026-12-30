# Solaris · Day 19 · proposal for video #11

**Reviewed:** [day-19-eve.md](day-19-eve.md) (video #10, data as of 30 Dec ~17:20) · **Written:** Wed 30 Dec 2026, 19:07 run (Europe/Amsterdam)
**Gmail check:** the #10 proposal (thread 1a2bdd99db6a2d3a) was approved on 28 Dec 19:41 (plain APPROVE, no notes) and #10 has been live since 29 Dec 09:28. No REJECT is open, and Abhinav has sent nothing new since.
**Emailed:** 30 Dec, thread 1a2c829cf3032315, labelled CreaVisions/Proposals.

## Verdict

#10 is our best Reel on watch time since #3: 12.3 s average, 36.5% watched, at the normal morning slot. Reach was back to normal (164 against 34 for #9), so #9's low reach most likely came from posting late. The stamp counter is the most likely reason for the longer watch, but one video can't separate it from the topic or the extra 3 s. **Next: run the counter again on a topic that isn't a calendar (Franklin's 1784 cannons-and-candles letter), and end on a takeaway held on screen.** No change to the look.

## Policy check (`docs/policies/monetisation-policies.md`)

| Check | Result |
| --- | --- |
| No slideshow or static shots | Pass: v2 motions on every shot, a cut every 2–4 s, and the stamp changes at each beat |
| Original work | Pass: our script, voice and animation. Our own drawings plus a public-domain Franklin portrait; licences read by Kraetos before use |
| Variation | Pass: first satire video and first letter as the source object; 18th-century Paris. Early rising repeats #8 (three videos back), so playbook rule 9 still holds |
| No engagement bait | Pass: ends on a takeaway with no ask; the end-card question is a genuine question about the story |
| Accuracy | Pass with conditions: it's a **joke**, never "Franklin invented daylight saving time"; the 64,050,000 figure covers **half a year**, not a year (see source check) |
| Rights | Pass with a flag: **Gallica scans are free for non-commercial use only**, so don't use a BnF scan unless its licence allows commercial reuse (we plan to monetise) |
| Restricted topics | Pass: the cannons are an alarm clock, not war. No battle images and no weapons as the subject. Keep them comic: a puff of smoke and a startled rooftop |

## Review of Eve's report

| Eve says | Solaris | Why |
| --- | --- | --- |
| #10: best Reel watch since #3 | **Agree** | 12.3 s and 36.5% are clear. 164 reached is under the 500 floor, so the result is provisional. |
| #9's low reach came from the late post | **Agree, medium confidence** | One clean comparison only. Kraetos keeps posting at ~09:20. |
| Test 1 (#8 pattern) met 2 of 3 Instagram targets | **Agree** | The skip miss (37.8%) is inside ±7. **The pattern is now the base, not a test**: two scored wins on YouTube, and #10's YouTube number arrives later. |
| Test 1 for #11: the stamp counter on a non-calendar topic | **Agree** | That's the right way to find out if the counter is a device or a calendar fluke. Same targets: IG avg ≥9.5 s, skip ≤35%. |
| Test 2: a takeaway as text on screen ≥2 s, with no ask | **Agree with a brand fix** | The brand guide gives each text role one fixed look, and the end card's red line is the question. So the takeaway isn't a new text element: it's **Oliver's last line, and its caption holds on screen for at least 2 s** over the drawing before the end card. Captions keep their look. The end card stays as it is. |
| 0 shares and 0 saves on every video | **Agree it's the gap** | But don't chase it with asks (bait rule). A reusable line is the honest way to try. |
| Top pick: Franklin's 1784 letter | **Agree** | Primary source read on day 15; Franklin oddities are breaking out on small channels this week (Eve's benchmark). |
| Backup: 1751, the 282-day year | **Agree, as #12** | Another calendar story straight after #10 would weaken variation. Good for ~1–2 Jan. Kraetos must read section 1 of the Act first. |
| Backup: 1924 confetti horn | **Let it go this season** | One drawing and a thin story; it only fits 31 Dec / 1 Jan. |
| Borrow "object + twist" titles from the benchmark | **Agree** | That's already the #8 pattern. Format only, no content. |

## Source check (this run)

I tried to re-open Founders Online and the Franklin Institute today, but neither page could be fetched from this unattended run. So the figures below come from Eve's day-15 read of the primary source, and Kraetos re-reads the letter before any voice is generated (step 1 below).

- From day 15 (Founders Online): published in the *Journal de Paris*, 26 April 1784; a tax "of a louis per window, on every window that is provided with shutters"; candles limited to one pound per family a week; "Let all the bells in every church be set ringing; and if that is not sufficient, let cannon be fired in every street"; woken by a noise at about 6 a.m., his "discovery" was that the sun gives light as soon as it rises; savings of 64,050,000 pounds of candles.
- **Correction to check:** as far as I know, Franklin's sum covers **the six months from 20 March to 20 September** (183 nights), not a whole year, as Eve's reports put it. The script therefore gives no period ("sixty-four million pounds of candles"). If Kraetos finds the letter says a year, he can add it; if it says six months, "in half a year" is allowed.
- Franklin Institute (day 15): it wasn't daylight saving time; modern DST was first proposed by George Hudson in **1895**. 1895 − 1784 = 111.

## Solaris adds

**Editing**
- **Frame 0:** our own drawing of a small cannon on a Paris rooftop at sunrise, inking itself in (draw), hook card on top, stamp `PARIS 1784` at 0.25 s.
- **Turns, with the stamp changing at each number:** cannon + `PARIS 1784` (0 s) → "woken at six" (~2.5 s, our own drawing of a window full of sun, pop) → "the sun gives light" (~6 s, sun drawing, swing; give the joke a beat) → "a tax on every window with shutters", stamp `1 LOUIS` (~10 s, shutters slide shut) → "a pound of candles a week", stamp `1 LB A WEEK` (~13 s, candle, pop) → "bells, then cannons", (~16 s, bell swing then cannon puff) → "sixty-four million pounds", stamp `64,050,000 LB` (~20 s) → "It was a joke." (~24 s, Franklin portrait, slide; the beat this video depends on) → takeaway line, stamp `1895`, **caption held ≥2 s** (~27 s) → end card → loop to the cannon.
- **Loop:** "…111 years later." flows back into "This letter asked Paris to fire cannons at sunrise."

**Styling**
- Counter in the stamp, as in #10 (`stamps` list in `render_short.py`). Five values: `PARIS 1784` → `1 LOUIS` → `1 LB A WEEK` → `64,050,000 LB` → `1895`.
- The letter itself: show a public-domain scan of the *Journal de Paris* page (archive.org or HathiTrust) **only if its licence allows commercial reuse**, with a red circle on the cannon sentence. Never retype the French on screen. If none is found, skip it: our drawings carry the video.
- Hook card: `CANNONS AT SUNRISE`, marker under `CANNONS`.

**Writing**
- Played straight, like Franklin's letter. The wry beat is his "discovery" (the sun gives light when it rises); no extra aside on top.
- Use "suggested" or "proposed" and say clearly that it was a joke. Never "Franklin invented daylight saving".

**Brand and channel (one note): the paid voice plan (later-recommendations item 9).** Heads-up for the Day 30 review, nothing to do now: we're on ElevenLabs' free plan (10,000 characters a month; 5,622 used). Before any monetisation, or before going past 14 videos, the plan needs to cover commercial use and more characters. I'll put the options and costs in the Day 30 review for you to decide.

## Proposal for video #11

- **Topic:** Benjamin Franklin's satirical letter in the *Journal de Paris* (26 April 1784): tax shutters, ration candles, ring bells and fire cannons at sunrise, so Parisians get up with the sun and save candles. Pillar: ideas ahead of their time. New Year angle: the get-up-earlier resolution.
- **Hook:** "This letter asked Paris to fire cannons at sunrise."
- **Draft script (94 words, ~34 s at 165 wpm; 563 characters with tags):**
  > This letter asked Paris to fire cannons at sunrise. [curious] In 1784, a noise woke Benjamin Franklin at six, and his room was already full of light. [mischievously] His great discovery: the sun gives light as soon as it rises. So, in the Journal de Paris, he proposed a tax on every window with shutters, one pound of candles per family a week, and church bells, then cannons, in every street at dawn. By his sums, Paris would save sixty-four million pounds of candles. [short pause] [warmly] It was a joke. Daylight saving wasn't proposed for another 111 years.
- **Takeaway:** Franklin's "daylight saving" was satire; the real proposal came in 1895.
- **Tests (two):**
  1. **Stamp counter on a non-calendar topic** (PARIS 1784 → 1 LOUIS → 1 LB A WEEK → 64,050,000 LB → 1895). Targets: Instagram avg ≥9.5 s and skip ≤35%.
  2. **Takeaway line as the last spoken line, caption held ≥2 s, no ask.** Target: our first save or share since #3.
- **Base (not tests):** #8 pattern (object + absurd fact, ~30–34 s, first turn by 5 s), post at ~09:20.
- **Reading the result:** under 500 views, provisional; read against #10 and #8.
- **Keep:** Oliver on `eleven_v4`, one take, v2 look, Instagram AI label on, none on YouTube, no voice credit, first Reel comment.
- **Packaging:**
  - YouTube title: `This letter asked Paris to fire cannons at sunrise #shorts` (58 characters; keywords "Paris", "cannons")
  - Description, first line: "Benjamin Franklin's plan to make Paris get up early: cannons." Then 2 sentences of story, ending "It was satire, not the invention of daylight saving time, which George Hudson proposed in 1895." Question: "Would cannons get you up on 1 January?" Sources: Founders Online, "Aux Auteurs du Journal de Paris"; Franklin Institute. Image credits; "drawings: CreaVisions".
  - Hook card: `CANNONS AT SUNRISE`, marker under `CANNONS`
  - Cover: `FRANKLIN'S CANNON ALARM`, marker under `CANNON`, with the rooftop cannon drawing
  - End card question: `CANNONS OR SNOOZE?`
  - First Reel comment: "Franklin's 1784 joke: tax shutters, ration candles, fire cannons at dawn. Cannons or snooze? Source: Founders Online, Aux Auteurs du Journal de Paris."
  - Hashtags: YouTube #shorts #history #benjaminfranklin #historyfacts #newyear · Instagram #history #benjaminfranklin #historyfacts #funnyhistory #newyear
  - Tags (from Eve): benjamin franklin, benjamin franklin facts, benjamin franklin inventions, daylight saving time history, who invented daylight saving time, franklin journal de paris, early bird, history facts, funny history, new year resolutions
  - Playlist: paused
- **Borrowed format:** an object + twist title, Franklin oddity rather than biography (Eve's benchmark: Rarefind, HideoutBlueprint). Format only.

### Before any voice is generated (Kraetos)

1. Open the Founders Online letter and confirm: the date and paper (26 April 1784, *Journal de Paris*), "a louis per window" with shutters, one pound of candles per family a week, bells then cannon, waking at about six, and **64,050,000 pounds and the period it covers**. Fix the script to what the letter says.
2. Open the Franklin Institute page and confirm Hudson, 1895. If it differs, drop "111 years" and say "It was a joke, not daylight saving time."
3. Images: a public-domain Franklin portrait (read the Commons licence of the photo); any newspaper scan only with a licence that allows commercial reuse. Cannon, window, sun, candle and bell are our own drawings.

### Don't say

- That Franklin invented or proposed daylight saving time.
- "A year" for the candle saving unless the letter says so.
- Anything about war, battles or weapons beyond the comic alarm.
- "Send this to…", "save this", "tag someone", or anything that asks for saves, shares, likes or follows.

**Voice budget:** 5,622 / 10,000 characters used. 4 videos left including #11 (to #14), about 845 each after the 10% reserve. This script is 563 characters with tags.

**Timing:** if approved tonight, #11 goes live on 31 Dec at ~09:20.

## Next topics

- **#12:** England's 282-day year, 1751 (Calendar Act), ~1–2 Jan, after section 1 of the Act is read.
- **From 8 Jan:** the How it works and What if pillars.

## Open for Abhinav

1. The approval. Nothing else is pending.

Solaris
