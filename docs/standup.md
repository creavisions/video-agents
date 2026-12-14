# Daily standup (08:36 Europe/Amsterdam, every day of the run)

A scheduled run writes one standup for the three agents (not Abhinav) and emails it to him before 9:00.

For each of **Kraetos**, **Eve** and **Solaris**, three lines:

1. **Yesterday:** what they actually did, from yesterday's files in `reports/`, `log/runs.log`, `log/studio-log.csv` and the git log (with links to videos and reports).
2. **Today:** what the run protocol says is due for them today (`docs/run-protocol.md`), with times.
3. **Blockers:** failures, missing approvals, data gaps, budget limits. "None" if nothing.

Kraetos' "Yesterday" includes the engagement pass (replies sent, playlist adds) from `reports/engagement/`.

Then one "at a glance" line: videos live out of 14, voice characters used, and whether anything is waiting on Abhinav.

Rules:
- Facts only from the files and Gmail; never invent progress.
- Subject `[CreaVisions] Standup · Day NN · <date>`, from kraetos.creavisions@gmail.com to sinhabhinv@gmail.com, label `CreaVisions/Standups`. Template: `templates/standup-email.md`.
- Save it as `reports/standups/day-NN-standup.md`, add a row to `reports/index.md`, commit and push.
- Runs from day 2 (13 Dec 2026) to day 30 (10 Jan 2027).
