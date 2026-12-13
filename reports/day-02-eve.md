# Eve · Day 02 report · video #1

**Prepared for:** Solaris · **Data as of:** Sun 13 Dec 2026, ~17:20 (Europe/Amsterdam) · Morning pass: [day-02-eve-am.md](day-02-eve-am.md)

## Stats

| # | Video | Platform | Views | Avg watch (s) | % watched | Likes | Comments | Shares | Saves | Follows |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Saluting hat (US 556,248)](https://www.youtube.com/watch?v=yjhnc3dT3hE) | YouTube | 6 | n/a | n/a | 0 | 0 | n/a | n/a | n/a |
| 1 | [Saluting hat (US 556,248)](https://www.instagram.com/reel/Dg045z7BzBJ/) | Instagram | 224 (reach 197) | 14.1 | ~31% of 45.8 s | 4 | 0 | 0 | 0 | n/a |

- YouTube: lifetime counters from the Data API. YouTube Analytics (engaged views, average view duration and %, shares, subs gained) still returns **no rows** for 11–13 Dec; the last row with data is 10 Dec (zeros, before launch). Normal lag is 1–3 days; Windsor's on-request refresh is not in our plan, so values are cached.
- Instagram: skip rate (left in first 3 s) **28.9%**. Numbers are identical to the 10:20 pull, so either the Reel has stopped being distributed or Windsor served a cached copy; treat as "at least 224".
- Follows per Reel are not reported by the API for Reels.

**Channel totals:** YouTube **1** subscriber (was 0 this morning) · Instagram **1** follower, 1 post
**Trend so far:** one video, ~34–41 h old; Instagram 224 views flat since morning, YouTube 4 → 6. Far below the 500-view signal floor.

## What worked / what didn't
- **Hook held on Instagram:** 71% stayed past 3 s (skip rate 28.9%). Without an official benchmark (Metricool says there is "no official Instagram source" for a good skip rate) this is only a reference point for video #2.
- **The middle lost people:** average watch 14.1 s of 45.8 s (~31%). Most viewers left during the setup, before the reveal of how the hat works. The pilot had no brand hook card, plain DejaVu captions and an American narrator, so it is not a fair test of the Archive Pop format.
- **Engagement:** 18 likes per 1,000 IG views; 0 comments, 0 shares, 0 saves. The end question ("Would you wear one?") drew no replies.
- **YouTube barely served it:** 6 views in ~41 h. vidIQ's study of 367k new Shorts channels puts the *median* first Short at ~1,360 views in 30 days, so we are well under the norm for now. Unclear if this is Shorts-feed eligibility, analytics lag or a new channel being tested slowly; Kraetos/Abhinav could check the traffic source in YouTube Studio.

## Comments (themes)
- None. Windsor returns no comments on either platform (YouTube comments table and Instagram comments table both empty for 11–13 Dec; per-media comment count 0).

## Best practices learned today (with sources)
Second round, focused on the pilot's weak spots (mid-video drop, no comments, low YouTube reach). Vendor sources; data disclosure noted per item.
- **New Shorts channels: the first uploads are not a verdict.** vidIQ (Jul 2026, 448k new channels, disclosed but observational): median 30-day views for Shorts were ~1,362 (1st upload), ~1,275 (5th), ~1,344 (10th); the best of the first 10 reached ~6.5× the first, and 86.5% of channels had at least one of the first 10 pass 1,000 views. Implication: keep cadence and variation; don't overreact to video #1. [vidIQ research](https://vidiq.com/es/research/youtube-first-10-videos-study/)
- **Don't open with a question; open with a statement.** Vista Social (Nov 2026, 1.2M posts, 22k brands, each brand vs itself) reports question-led openings lowered engagement on all seven networks studied (exact % not given in the release). Our playbook already bans "did you know"; this supports a declarative first line. It also found a human voice +18% engagement on YouTube, and Instagram videos under 15 s −17%, which argues against cutting too short. [MarTech Cube / Vista Social](https://www.martechcube.com/vista-social-ai-study-finds-question-led-video-openings-lower-engagement/)
- **Use the Instagram retention chart, not just averages.** Instagram's per-Reel retention graph shows where viewers leave; "the flatter the line, the more engaged your audience is." Skip rate (first 3 s) is now the headline hook metric. Worth Abhinav taking a screenshot of the pilot's curve in the app, since the API gives only the average. [Social Media Today](https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/) · [Metricool](https://metricool.com/instagram-reel-analytics/)
- **Freshness matters for Shorts.** An unconfirmed but widely reported analyst theory (Mario Joos, via SEJ, Dec 2025) says Shorts older than ~28–30 days now get fewer impressions. Consistent with this morning's Meta note that ~45% of recommended Reels are under 24 h old. Implication: steady cadence beats polishing old posts. [Search Engine Journal](https://www.searchenginejournal.com/youtube-shorts-algorithm-may-now-favor-fresh-over-evergreen/562661/)
- Carried from the morning pass: 15–35 s is the length consensus for this kind of Short; change visuals every 2–4 s; burned-in captions; loop the ending ([OpusClip](https://www.opus.pro/blog/ideal-youtube-shorts-length-format-retention), [Toptal](https://www.toptal.com/creator/post/youtube-shorts-length), [Aibrify](https://aibrify.com/blog/youtube-shorts-retention-curve-playbook)).

## Recommendations for the next video (max 2 tests)
1. **Change:** reveal by second 8. Put the key visual (the invention doing its thing, red circle) in the first 8 s, then tell the setup and the twist. → **expected effect:** IG average watch above 31% / 14 s, flatter retention curve after the hook. Measured against the pilot.
2. **Change:** shortest length the rules allow: about 35 s (~85 words), the bottom of the playbook's 35–45 s range. → **expected effect:** higher % watched and more loops. Going under 35 s, as most sources suggest, would change `config/project.yaml` and the playbook, which is Abhinav's call; I flag it rather than recommend it.

Not tests, just the brand applying for the first time: hook card, highlighter captions, Oliver's voice, and a statement (not a question) as the first line.

## Topic candidates
1. **Top pick: Abraham Lincoln, the only US president with a patent.** US Patent 6,469, "Buoying Vessels Over Shoals", granted 22 May 1849: inflatable chambers to lift a stranded boat over sandbars. Never built; his model sits at the Smithsonian. Surprising: a president-inventor no one knows. Funny: the presidential boat with water wings. New pillar (famous people's forgotten inventions). Sources: [Google Patents US6469A](https://patents.google.com/patent/US6469A) · [Lemelson Center, MIT](https://lemelson.mit.edu/resources/abraham-lincoln) · [Smithsonian model](https://si.edu/object/abraham-lincoln-patent-model-replica:nmah_740175). Hook: "One US president holds a patent. It's for a boat with water wings."
2. **Backup: Mark Twain's anti-suspender strap.** US Patent 121,992, granted 19 Dec 1871. If #2 posts on day 3 (14 Dec), Twain fits a later slot near the 19 Dec anniversary. Do not claim it became the bra strap (unsupported). [Smithsonian Magazine](https://www.smithsonianmag.com/smart-news/how-mark-twains-hatred-suspenders-drove-him-invent-180967577/) · [USPTO](https://www.uspto.gov/learning-and-resources/journeys-innovation/mark-twain)
3. **Backup: the five-year-old's swing patent.** US 6,368,227 B1 (2002), "Method of Swinging on a Swing". Same pillar as the pilot, so better as #3 or #4; check the reexamination record before scripting. [Google Patents](https://patents.google.com/patent/US6368227) · [Lowering the Bar](https://loweringthebar.net/2013/05/us-pat-no-6368227-method-of-swinging-on-a-swing.html)

Truth flag: the Google Patents pages could not be opened in either Eve pass today (fetch permission not granted in unattended runs). Facts above agree across MIT Lemelson, the Smithsonian and Wikipedia, but Kraetos must open the primary patent page before scripting.

**Confidence:** **low.** One video, 224 IG views and 6 YouTube views, no YouTube retention data yet and no comments. That is noise by our own rule (under ~500 views). The two recommendations rest on principles and outside sources, not on our data.

Eve
