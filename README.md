# video-agents

A creavisions subproject: three AI agents that run a faceless short-video channel, posting 14 videos (one every other day) to YouTube Shorts and Instagram Reels over a 30-day experiment, learning from feedback and from daily human approval.

**Niche (v1):** Forgotten Patents — one real, strange invention per day, told in 35–50 seconds around its original patent drawing.

## How it works

| Agent | Job | Prompt |
| --- | --- | --- |
| Producer | Picks the patent, writes the script, builds the video, posts it | [agents/producer.md](agents/producer.md) |
| Analyst | Pulls stats, reads comments, writes the learning plan | [agents/analyst.md](agents/analyst.md) |
| Editor-in-chief | Challenges the plan, emails the 19:00 report, turns your reply into the final instruction | [agents/editor-in-chief.md](agents/editor-in-chief.md) |

Two-day cycle (Europe/Amsterdam), repeated 14 times:

- **Video day** (1, 3 … 27): final instruction 08:45 → Producer 09:00 → post 16:00
- **Report day** (2, 4 … 28): Analyst 18:00 → report email 19:00 → your APPROVE / REJECT reply by 08:30 next morning
- **Day 30**: review

Narration runs on the ElevenLabs free plan (10,000 characters a month), so scripts are capped at 100 words and every description credits ElevenLabs. Upgrade before monetizing.

All agents follow the ten principles in [docs/playbook.md](docs/playbook.md).

## Layout

```
agents/      Agent system prompts
config/      Project settings (emails, times, platforms)
docs/        Playbook and principles
log/         Studio Log: one row per video, plus approved instructions
scripts/     Video build pipeline (ffmpeg)
templates/   Report email and script templates
```

## Requirements

- ffmpeg 6+ with libx264, libass
- ElevenLabs (narration), Windsor.ai for Social Media (posting + stats), Gmail (reports)
- Network access to `patents.google.com` and `patentimages.storage.googleapis.com`

Live plan doc: https://claude.ai/artifact/Xsr2VDD8jjpDmUhpNA3rPb

## Build a video (example: the pilot)

```
scripts/align_captions.py narration.wav phrases.txt captions.srt phrases.json "556,248=five hundred fifty six thousand two hundred forty eight"
scripts/build_video.sh -n narration.wav -s captions.srt -p "US Patent 556,248 · 1896" -d "5.30,2.64,..." -o out.mp4 shot1.png shot2.png ...
```

`phrases.txt` holds one line per shot; the shot durations come from the phrase starts in `phrases.json`.
Allowed domains also needed: `elevenlabsusercontent.com` (to download narration).
