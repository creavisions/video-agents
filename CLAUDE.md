# video-agents (CreaVisions)

Agent-run short-video channel. Team: Kraetos (Producer), Eve (Analyst), Solaris (Editor-in-chief), Abhinav (project manager, human).

Start every run with `docs/run-protocol.md`, then the prompt for your role in `agents/`. Abhinav's standing decisions are in `docs/decisions.md`; a question closed there is never raised again.

- Principles in `docs/playbook.md` and the look in `brand/brand-guide.md` are fixed; only Abhinav changes them.
- Settings live in `config/project.yaml`; never hard-code emails, ids or times elsewhere.
- Every report is a file in `reports/` plus a row in `reports/index.md`. `log/` and `reports/` are append-only history.
- Kraetos never produces or posts without Abhinav's APPROVE.
- Instagram posts carry Instagram's AI label (Abhinav, 17 Dec 2026). No AI label on YouTube. No voice credits, and no mention that the voice is AI, on either platform.
- Commit after each run with a message like `day 07: eve report (video #4)`.
- Never commit secrets or API keys. Rendered videos go to `creavisions/assets`, not this repo.
