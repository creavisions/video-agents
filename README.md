# video-agents

A creavisions subproject: three AI agents that run a faceless short-video channel, posting one video a day to YouTube Shorts and Instagram Reels for a 30-day experiment, learning from feedback and from daily human approval.

**Niche (v1):** Forgotten Patents — one real, strange invention per day, told in 35–50 seconds around its original patent drawing.

## How it works

| Agent | Job | Prompt |
| --- | --- | --- |
| Producer | Picks the patent, writes the script, builds the video, posts it | [agents/producer.md](agents/producer.md) |
| Analyst | Pulls stats, reads comments, writes the learning plan | [agents/analyst.md](agents/analyst.md) |
| Editor-in-chief | Challenges the plan, emails the 19:00 report, turns your reply into the final instruction | [agents/editor-in-chief.md](agents/editor-in-chief.md) |

Daily loop (Europe/Amsterdam): Producer 09:00 → post 16:00 → Analyst 18:00 → report email 19:00 → your APPROVE / REJECT reply by 08:30 → final instruction 08:45 → next video.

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
