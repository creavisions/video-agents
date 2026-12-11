# video-agents (creavisions)

Agent-run daily short-video channel. Read `README.md`, then the agent prompt for your role in `agents/`.

- Principles in `docs/playbook.md` are fixed; only the owner changes them.
- Settings live in `config/project.yaml`; never hard-code emails or times elsewhere.
- `log/` is the shared memory between runs: append, never rewrite history.
- Commit after each run with a message like `day 07: producer posted US 556,248`.
- Never commit secrets, API keys or rendered video files (see `.gitignore`).
