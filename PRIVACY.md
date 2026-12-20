# Privacy

The skills and the `AGENTS.md` template are plain text. They contain no code that runs and collect nothing.
What data moves depends on the tools you use with them:

| Tool | What it may send | How to limit it |
|---|---|---|
| Your AI coding agent | Prompts, code and tool output, under its provider's terms | Check your agent's privacy settings |
| `npx skills` installer (optional) | Anonymous usage telemetry, per its maintainers | Set `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1`, or install by copying the folders |
| Package managers | Package names and versions to the configured registry | Use approved registries; `npm audit` only with approval |
| OSV-Scanner, online | Package names, versions and ecosystems to OSV.dev | Use offline mode (the default in these skills) |
| OSV-Scanner, database download | Which ecosystems you use (no package names) | Run it only when you approve it |
| This repo's GitHub Actions check | This repo's own files, processed on GitHub's runners | Read-only token, no secrets, no uploads |

Scan reports and SBOMs list your exact dependencies. The skills keep them git-ignored and never upload them.

References: [OSV-Scanner offline mode](https://google.github.io/osv-scanner/usage/offline-mode/),
[skills installer telemetry](https://github.com/vercel-labs/skills/blob/main/docs/troubleshooting.md).
