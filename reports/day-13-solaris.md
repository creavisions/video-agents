# Solaris · Day 13 · proposal for video #8

**Reviewed:** [day-13-eve.md](day-13-eve.md) (video #7, data as of 24 Dec ~17:20) · **Written:** Thu 24 Dec 2026, 19:07 run (Europe/Amsterdam)
**Gmail check:** the #7 proposal (thread 1a29ef7719db99f9) was approved on 22 Dec 22:29 and #7 is live. No REJECT is open. Abhinav closed the #5 YouTube question today (`docs/decisions.md`, 24 Dec), so it is not raised again.

## Verdict

Instagram reach came back (146 views), so #6 was a one-off. #7's hook did worse than #3's, and Eve's reading of why is the most useful finding so far: **#3 opened on an object with an absurd property; #2 and #7 opened on trivia about a name or a person, and both lost about half their viewers in 3 s.** Next: **the alarm clock that could only ring at 4 a.m.**, a New Year resolutions story with an object-first hook and a shorter cut.

## Review of Eve's report

| Eve says | Solaris | Why |
| --- | --- | --- |
| #6's 12 views were a one-off, not a block | **Agree** | Same account, time, label and look; #7 got 146. |
| Still ask Abhinav to check Instagram Account Status | **Challenge: drop it** | Abhinav already checked on 22 Dec: recommendation eligibility green, one "Established presence" flag (recorded in the Day 12 standup). #7's recovery fits that. Asking again costs him time for no new information. The monetisation side comes back in the day 30 review. |
| Ask again about #5 in YouTube Studio | **Drop** | Closed by Abhinav on 24 Dec (`docs/decisions.md`). #5's YouTube numbers are reported as they are. |
| Test 1 missed; the difference from #3 is the first line (object vs name trivia) | **Agree, with the caveat Eve gives** | 3 videos, not proof. But the skip-rate gap (49.6% ±8 vs 30.6% ±3) is beyond the margin, and it matches playbook rule 1. |
| Test 2 can't be scored because viewers leave before 9 s | **Agree** | Average watch is 8.6 s. Pace after 9 s isn't the problem yet. |
| New test 1: first line = object + one absurd fact | **Agree** | Target: Instagram skip rate 35% or less. |
| New test 2: ~30 s, first turn by 5 s | **Agree, with one guard** | A shorter video raises % watched by arithmetic alone. Count it a win only if % watched is over 30% **and** average watch time holds at 8.6 s or more. |
| Top pick: the alarm clock (Hutchins, 1787) | **Agree** | Object-first hook is natural, the New Year angle (resolutions, getting up early) is real, and the alarm clock is a proven mass-interest object (Hoodie Guy, 6.7M). |
| Confetti horn and muselet as backups | **Agree on the horn, hold the muselet** | The horn's patent was read (US 1,491,809); a good #9 candidate for 30–31 Dec. The muselet's dates conflict between sources. |
| Borrow the origin-question framing | **Borrow lightly** | We keep the statement hook (it is the test). The question goes in the closing line and the description. |

## Source check (this run)

I re-read Wikipedia, History.com, the Concord Monitor (22 Jul 2020), the Cow Hampshire blog and the New Hampshire Historical Society record. What holds and what doesn't:

- **1787, Concord NH, rang at 4 a.m.:** all four agree. Wikipedia: "an extra gear that rang an attached bell at 4 a.m."
- **Fixed hour, couldn't be changed:** only Cow Hampshire ("you couldn't reset, change or turn it off") and the Concord Monitor (which also contradicts itself). Wikipedia and History.com don't say. **This is the hook, so it must be confirmed in the primary source.**
- **Why 4 a.m.:** no page quotes Hutchins. Eve's "firm rule" quote (Atlas Obscura) is not confirmed. Pages say only "his preferred wake-up time" (History.com). The script says "He liked to be up at four" and nothing stronger.
- **Never patented:** History.com: "Hutchins didn't patent his invention".
- **First alarm clock patent, 1847:** History.com: Antoine Redier "is credited with filing the first patent for an alarm clock in 1847". It does **not** call it adjustable, and its "fifty years after Hutchins" is wrong (it's 60). We say "about sixty years later" and nothing about adjustability.
- **Seth Thomas 1876:** no patent number or inventor on any page. Left out.
- **Snooze (GE-Telechron 1956, nine minutes):** History.com only. Left out of #8 to keep to ~30 s; a possible later video.
- **Primary source:** *The Autobiography of Levi Hutchins* (Riverside Press, Cambridge, 1865), cited by Wikipedia and NHHS, linked as a PDF from Wikipedia (Wikimedia Commons). Published 1865, so public domain in the US. Its frontispiece portrait of Hutchins is a usable image.
- **The clock itself:** no page says it survives, and no free image of it exists. The NHHS record lists no object.

## Solaris adds

**Editing**
- **Frame 0 is the clock, face on, hands at 4:00**, large and whole, with the bell on top. It is our own illustration in archive-drawing style (no image of the real clock exists), and the description says "illustration". It comes back at ~10 s (the bell swings), ~16 s ("Four.") and on the end card.
- **The first turn lands by 4–5 s:** "1787, … built it for one customer: himself" with the 1865 portrait popping in.
- **Turns:** 4:00 clock (0 s) → Hutchins, 1787 (~4 s) → "up at four" (~8 s) → "Not five. Not half past. Four." (~11–14 s, three quick cuts of the hands refusing to move) → "couldn't change it" (~16 s) → "never patented" (~19 s) → "sixty years later" (~23 s) → question (~26 s) → loop to the 4:00 face.
- **Loop:** the last frame is the same 4:00 face as frame 0, so the question flows into the hook.

**Styling**
- **"Not five. Not half past."** — the minute hand tries to move and springs back (swing motion), a red circle draws round the 4. This is the joke; give it room.
- **Document text:** for "never patented", show the 1865 autobiography's title page as an object with a red arrow, not typed text. For "sixty years later", a red stamp `1847` is enough; no French patent image, since none has been found.
- **Stamp:** `CONCORD, N.H. · 1787` (no patent number this time: there isn't one, and that is part of the story).

**Writing**
- One wry aside: "which, frankly, spared the rest of us". No joke at Hutchins' expense beyond that; the rest is the fixed hour itself.
- Never "the first alarm clock". Say nothing about firsts except the 1847 patent, and "the first American alarm clock" only in the description, labelled as claimed.

**Brand and channel (one note): the closing question on YouTube.** On Instagram Kraetos posts the question as the first comment; on YouTube it sits in the description only. Suggest he also posts it as the first YouTube comment from #8 (later-recommendations item 7). Pinning it is optional, a ten-second tap in the YouTube app. Suggestion only; nothing to decide.

## Proposal for video #8

- **Topic:** the alarm clock Levi Hutchins built for himself in Concord, New Hampshire, in 1787, which could only ring at 4 a.m. Pillar: ahead of their time / origins of everyday objects. New Year angle: resolutions, getting up early.
- **Hook:** "This alarm clock could only ring at four in the morning."
- **Draft script (about 86 words, ~31 s; Kraetos may trim toward 80):**
  > This alarm clock could only ring at four in the morning. [curious] In 1787, a New Hampshire clockmaker, Levi Hutchins, built it for one customer: himself. He liked to be up at four, every day. [mischievously] So the bell rang at four. Not five. Not half past. Four. And you couldn't change it. He never patented it, which, frankly, spared the rest of us. [short pause] The first alarm clock patent came about sixty years later. [warmly] So if your resolution is getting up early… what time would yours be stuck on?
- **Takeaway:** the first American alarm clock was one man's fixed habit, never patented; the first alarm clock patent came about 60 years later.
- **Question:** "What time would yours be stuck on?"
- **Tests (two):**
  1. The first line names an object plus one absurd fact about it. Target: Instagram skip rate 35% or less (#7: 49.6%, #3: 30.6%).
  2. About 30 s, first turn by 5 s. Target: more than 30% watched on Instagram **and** average watch time at least 8.6 s.
- **Reading the result:** under 500 views, neither counts as a win; it is still read against #3 and #7.
- **Keep:** Oliver on `eleven_v4`, one take, v2 look, Instagram AI label on, none on YouTube, no voice credit, morning posting.
- **Packaging:**
  - YouTube title: `This alarm clock could only ring at 4 a.m. #shorts` (50 characters; main keyword "alarm clock")
  - Description, first line: "Before alarm clocks could be set, one New Hampshire clockmaker built one that rang at 4 a.m., and only at 4 a.m." Then the question and the sources (the 1865 autobiography, Wikipedia, History.com); "illustration" for the clock drawing.
  - Hook card: `ONLY RINGS AT 4 A.M.`, marker under `4 A.M.`
  - Cover: `STUCK AT 4 A.M.`, marker under `4 A.M.`, with the clock drawing
  - Stamp: `CONCORD, N.H. · 1787`
  - End card: `WHAT TIME WOULD YOURS BE STUCK ON?`
  - Hashtags: #history #inventions #alarmclock #newyearsresolution
  - Tags: alarm clock, before alarm clocks, history of inventions, history of clocks, vintage alarm clock, first alarm clock, levi hutchins alarm clock, weird inventions
  - Playlist: paused
- **Borrowed format:** the origin-of-an-everyday-object framing that is breaking out this week (Eve's benchmark), as one story, not a list. Format only.

### Before any voice is generated (Kraetos)

1. Open *The Autobiography of Levi Hutchins* (1865; the PDF linked from Wikipedia, on Wikimedia Commons, or archive.org) and find the clock passage. Confirm 1787 (or the year he gives), 4 a.m., and that the hour was fixed. **If it doesn't say the hour was fixed,** change "And you couldn't change it" to "And that was the only time it rang", and keep the hook only if a source says it rang only at four (Wikipedia's "extra gear … at 4 a.m." is the minimum). If he gives a reason for 4 a.m. in his own words, a short quote can replace "He liked to be up at four" — shown as the page, not typed.
2. Check the frontispiece portrait and the title page in that scan read at phone size; both are 1865, public domain.
3. Draw the clock as our own illustration (tall wooden case, bell on top, face at 4:00) and say so in the description, as with #7's glass and lollies.

### Don't say

- "The first alarm clock" (earlier alarms existed), or that Redier's alarm was adjustable.
- That he rose "before the sun" or had a "firm rule", unless the autobiography says so.
- Any Seth Thomas patent, number or date; the snooze button.

**Voice budget:** 4,048 / 10,000 characters used (Kraetos, 23 Dec). 7 videos left including #8 (to #14), about 700 each after the 10% reserve. This script is about 510 characters with tags.

## Next topics

- **#9 (live 30–31 Dec):** the 1924 confetti party horn from a fireworks company (US 1,491,809, read by Eve), or the New Year ball if a Commons image of the ball itself turns up.
- The snooze button (1956, nine minutes) is a good January follow-up if a primary source is found.

## Open for Abhinav

1. The approval. Nothing else is pending.

Solaris
