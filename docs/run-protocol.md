# Run protocol (every scheduled run follows this)

## 1. Set up

1. Attach and clone the repos: `creavisions/video-agents` (push) and `creavisions/assets` (push), shallow clones into `/home/claude/`.
2. Read, in order: `README.md`, `CLAUDE.md`, `docs/playbook.md`, `brand/brand-guide.md`, `config/project.yaml`, `team/team.md`, `docs/decisions.md` (Abhinav's standing decisions: closed questions are never raised again), `docs/policies/monetisation-policies.md` (platform rules and the per-video checklist), then your own prompt in `agents/`.
3. Read `reports/index.md` (progress table) and the newest files in `reports/` and `log/`.

## 2. Work out the day

- Day 1 = 2026-12-12 (Europe/Amsterdam). Day N = (today − 2026-12-11) in days.
- The run covers days 1–30 (to 2027-01-10). After day 30, do nothing except reply "Run finished" in the log, and stop.
- **Planned** rhythm: odd days are post days, even days are report days. **Actual** rhythm follows state (below), so a late approval shifts things instead of breaking them.

## 3. State machine (decide from files, never from memory)

The unit of work is a video `#k` (pilot = #1).

| State of video #k | Who acts | Output |
| --- | --- | --- |
| Posted on an earlier day, no Eve report for it | Eve (17:13, one research pass) | `reports/day-NN-eve.md` |
| Has final Eve report, no Solaris proposal for #k+1 | Solaris | `reports/day-NN-solaris.md` + email |
| Proposal for #k+1 sent, Abhinav replied REJECT, no revision yet | Solaris | `reports/day-NN-solaris-rev.md` + email |
| Proposal for #k+1 approved, #k+1 not produced | Kraetos | video #k+1, posts, `reports/day-NN-kraetos.md` |

Rules:
- At most **one video posted per calendar day**, and at most **14 videos** in the whole run.
- Kraetos never posts without an APPROVE reply from sinhabhinv@gmail.com in the thread of the latest proposal.
- If nothing is due for your role, append one line to `log/runs.log` ("day NN 17:13 Eve: nothing due") and stop.
- Day 29: Eve writes the 30-day stats report `reports/day-29-eve-final.md`. Day 30: Solaris emails the final review (`reports/day-30-review.md`). No production after day 28.

## 4. Finish

- Update `reports/index.md` (one row per report, newest first).
- Commit with a message like `day 07: eve report (video #4)` and push.
- Emails go from kraetos.creavisions@gmail.com to sinhabhinv@gmail.com, signed with your own name.
- Instagram posts carry Instagram's AI label; YouTube posts don't. Never add voice credits or mention that the voice is AI. Never post or email anything the state machine does not call for.
