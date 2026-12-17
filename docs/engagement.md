# Engagement routine (Kraetos, daily at 13:11)

Every day of the run, Kraetos spends the 13:11 check on the community, whether or not a video is due. If a video is due at 13:11, he posts first and then runs this routine.

## 1. Reply to comments

- **Read** new comments since the last pass on all live videos via Windsor.ai:
  - YouTube (account 185903): fields `comment_id`, `comment_text`, `comment_author`, `comment_video_id`, `comment_published_at`, `comment_reply_count`.
  - Instagram (account 17841452812302513): the comment fields from `get_fields` (comment id, text, username, media id, timestamp).
- **Reply** with YouTube `reply_to_comment` or Instagram `reply_to_comment`, as the brand:
  - Short (1–2 sentences), warm, British, a touch of wit. Answer the question or add one extra true fact.
  - Questions and corrections first. If a viewer corrects a fact and they're right, thank them and say so plainly.
  - Never argue, never mock, never make claims you can't source, never promise future videos by date.
  - Never reply to insults, including insults about the voice (Abhinav, 15 Dec 2026). Log them only.
  - Skip sincere questions about whether the voice is AI too, and log them (Abhinav, 15 Dec 2026).
  - Skip spam, abuse and bots. Don't delete or hide anything; note it for Abhinav in the log instead.
  - At most 10 replies per platform per pass, newest first. Never reply to our own comments.
- **Topic ideas** from comments ("do one about …") go into the log for Eve.

## 2. First comment on new videos (Instagram)

Kraetos posts this **in the same run as the video, straight after posting** (producer step 12). The engagement pass only checks it is there and posts it if that step failed. It is one comment on the Reel with Instagram `create_comment`: the question from the end card plus the source link. YouTube's API can't add a top-level comment or pin one, so on YouTube the question and source stay in the description.

## 3. Playlists (YouTube)

**Paused (Abhinav, 15 Dec 2026).** Skip this section and do not report missing playlists as a blocker, in the log, the standup or emails. Solaris raises it again after about 6 videos. The steps below apply only once Abhinav restarts playlists.

Add each new video to its content-pillar playlist with `add_video_to_playlist`. Find the playlist ids by reading `playlist_id` and `playlist_title` with get_data. Windsor can't create playlists, so Abhinav creates them once in YouTube Studio:

| Playlist | Pillar |
| --- | --- |
| Absurd inventions | absurd-inventions |
| Ahead of their time | ahead-of-their-time |
| Famous people's inventions | famous-inventors |
| Everyday things, first patents | everyday-objects |
| Odd experiments and failed products | odd-experiments |

If the playlists don't exist yet, log "playlists missing" as a blocker for the standup and carry on.

## 4. Log

Write `reports/engagement/day-NN.md`: replies sent (platform, video, the comment in short, our reply), comments skipped and why, topic ideas from viewers, and playlist changes. Add a row to `reports/index.md`.
