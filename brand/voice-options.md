# Voice options: a more distinctive narrator

**Asked by Abhinav, 16 Dec 2026:** the #3 voice is much better, but still seems generic. Recommend example voices that would make the channel unique, in Solaris' evening report.

**Status (Abhinav, 17 Dec 2026):** keep using Oliver on `eleven_v4`. These voices are saved as references for later; don't propose them again unless he asks.

All five are in the ElevenLabs library. Descriptions come from their listings; no agent has judged them by ear. Cost estimates for Ewan and Timothy on `eleven_v4` came to 72 characters for a 72-character line, the same rate as Oliver. The others were not estimated.

| # | Voice | Voice id | Why it could be ours | Risk | Sample |
| --- | --- | --- | --- | --- | --- |
| 1 | **Ewan**, Scottish, young, dry and deadpan | `vMIed7vJke9L7ACW0REf` | Understated sarcasm fits our dry wit; the accent is recognisable | Accent may be harder for some viewers | [listen](https://api.us.elevenlabs.io/v1/voices/vMIed7vJke9L7ACW0REf/previews/audio?payload=eyJ2b2ljZV9zb3VyY2UiOiJjdXN0b20iLCJ3b3Jrc3BhY2VfaWQiOiI1ODAxNWFjZmZiMjY0M2U3YTcwZDI5NGU4MGRiZTFhMyIsImZpbGVuYW1lIjoiOTM3ZTUwM2UtMGIwYS00ZGZkLTg4ZDYtMGQ4ZmNkMWU4MzEyLm1wMyIsInRpbWVzdGFtcCI6MTc5NzUzMDQwMDAwMDAwMH0%3D) |
| 2 | **Timothy Pemberton Smythe**, very posh British, mature | `qkG6pQFWpZTnYnoQZGFs` | Pompous voice reading absurd patents is a joke in itself | Listed as slightly sinister and measured; may drag | [listen](https://storage.googleapis.com/eleven-public-prod/database/workspace/93c4db3d74194960bf7b4e9b1c67fcce/voices/qkG6pQFWpZTnYnoQZGFs/hLbax50pIrgABs9XMKEF.mp3) |
| 3 | **Andrew**, 1950s American newsreel announcer | `p0Gik0TBCfzjohLCb7Mr` | Closest match to the vintage Archive Pop look | Not British; could feel like a gimmick over many videos | [listen](https://storage.googleapis.com/eleven-public-prod/database/workspace/960ec61cf92d49be8420b9ff2bacd6e4/voices/p0Gik0TBCfzjohLCb7Mr/6OrfUk5KLM9AwNmHCfyC.mp3) |
| 4 | **Joe**, deep, German accent, dry irony | `ETg78gm5zdJNsGAMeu97` | Suits deadpan "inventor explains" delivery | Not British; avoid any joke about the accent | [listen](https://storage.googleapis.com/eleven-public-prod/database/workspace/2b3e5521aa5f41cb9dd32a11d456d60a/voices/ETg78gm5zdJNsGAMeu97/5bF85feDgqrV96KpPoRM.mp3) |
| 5 | **Beth**, British, warm and playful | `zH7TN9vEZAsEway9xWev` | Friendly and conversational; smallest step from today | Least distinctive of the five | [listen](https://api.us.elevenlabs.io/v1/voices/zH7TN9vEZAsEway9xWev/previews/audio?payload=eyJ2b2ljZV9zb3VyY2UiOiJjdXN0b20iLCJ3b3Jrc3BhY2VfaWQiOiJmOGE5ZmZjZGE1M2I0MTZiYTk0OTg1OGM5ZGEzY2IzYiIsImZpbGVuYW1lIjoiYlVWTUdBUnlEWExvMkhPS0RtT3kubXAzIiwidGltZXN0YW1wIjoxNzk3NTMwNDAwMDAwMDAwfQ%3D%3D) |

**Recommendation:** Ewan first, Timothy as the bolder choice.

If Abhinav picks one: use it for a whole video, then keep it if he likes it. One consistent narrator is what viewers learn to recognise. Andrew and Joe would also need his OK to drop "British narrator" from `docs/playbook.md`.

Links to ElevenLabs' own site (Ewan, Beth) may expire. Get fresh ones with `creative_list_voices` (search "Ewan" or "witty").
