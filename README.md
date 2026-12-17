# video-agents · CreaVisions

A creavisions subproject: a small team of AI agents runs the **CreaVisions** short-video channel on YouTube (CreaVisions) and Instagram (@thecreavisions). Videos are educational, funny and sometimes inspiring: true stories from the archive of human ingenuity, starting with forgotten patents. Run: 14 videos over 30 days (12 Dec 2026 – 10 Jan 2027).

## Team

| Name | Role | Prompt |
| --- | --- | --- |
| **Abhinav** | Project manager (human). Approves every video by email | – |
| **Kraetos** | Producer: makes and posts the video after approval | [agents/producer.md](agents/producer.md) |
| **Eve** | Analyst: one daily research pass (stats, best practices, vidIQ benchmark), one report with recommendations | [agents/analyst.md](agents/analyst.md) |
| **Solaris** | Editor-in-chief: reviews Eve's report, adds editorial and styling advice, emails the proposal | [agents/editor-in-chief.md](agents/editor-in-chief.md) |

More in [team/team.md](team/team.md).

## Rhythm (Europe/Amsterdam)

- **Post day** (planned odd days): Kraetos checks for Abhinav's APPROVE at 09:11, 13:11 and 20:11, then produces, posts and emails the live links.
- **Report day** (the day after a post): Eve researches once at 17:13 and writes one report with stats and recommendations; Solaris reviews it at 19:07 and emails the proposal.
- **Every day, 13:11:** Kraetos replies to comments and files new videos into playlists ([docs/engagement.md](docs/engagement.md)).
- **Every morning, 08:36:** a standup email with each agent's yesterday / today / blockers ([docs/standup.md](docs/standup.md)).
- **Day 29:** Eve's 30-day stats. **Day 30:** Solaris' final review.

Every run follows [docs/run-protocol.md](docs/run-protocol.md), which decides from the files in `reports/` what is due, so a late approval shifts the plan instead of breaking it.

## Layout

```
agents/      Prompts for Kraetos, Eve and Solaris
brand/       Brand guide, fonts, channel copy, later recommendations
config/      Project settings (team, schedule, emails, voice, accounts)
docs/        Playbook (principles) and run protocol
log/         Studio Log (one row per video), runs log, video working files
reports/     Every report, plus index.md as the progress tracker
scripts/     Video pipeline: captions, build, cover
team/        Team page and avatars
templates/   Eve's report, Solaris' email, script template
```

## Build a video (Archive Pop v2)

```
# 1. word timings: ElevenLabs timestamps, or estimate them from the audio
scripts/align_captions.py narration.wav phrases.txt captions.srt phrases.json "556,248=five hundred fifty six thousand two hundred forty eight"
#    -> phrases.json (shot starts) and phrases-words.json ([word, start, end])

# 2. write log/videos/vNN/spec.json (narration, words, hook, hook_mark, stamp, end_line, shots with motion and callouts)
#    format: see the header of scripts/render_short.py
scripts/render_short.py log/videos/vNN/spec.json out.mp4

# 3. cover
scripts/make_cover.py drawing.png "A hat that says hello" "US PATENT 556,248 · 1896" cover.jpg --highlight HELLO
```

The look (animated whole drawings, white captions with the spoken word in yellow, red stamp, red marker under the hook) is defined in `brand/brand-guide.md`. `scripts/build_video.sh` is the retired v1 look, kept only for reference.

## Requirements

- ffmpeg 6+ with libx264 and libass; Python 3 with Pillow, NumPy and OpenCV (`cv2`)
- Connectors: ElevenLabs (narration), Windsor.ai for Social Media (posting and stats), Gmail (reports)
- Allowed domains: `patents.google.com`, `patentimages.storage.googleapis.com`, `elevenlabsusercontent.com`
- Push access to `creavisions/video-agents` and `creavisions/assets` (public video hosting)

Plan doc: https://claude.ai/artifact/Xsr2VDD8jjpDmUhpNA3rPb
