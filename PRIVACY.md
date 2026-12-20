# Privacy

The skills and `AGENTS.md` template are plain-text instructions, not an enforcement or telemetry service. They may direct your agent to execute commands, so review them before installing.
What data moves depends on the tools you use with them:

| Tool | What it may send | How to limit it |
|---|---|---|
| Your AI coding agent | Prompts, code and tool output, under its provider's terms | Check your agent's privacy settings |
| `npx skills` installer (optional) | Usage telemetry and security-audit requests, per its maintainers; npm/GitHub traffic still occurs | Set `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` to disable both; manual copy avoids the third-party installer |
| Package managers | Package names and versions to the configured registry | Use approved registries; `npm audit` only with approval |
| OSV-Scanner, online | Package names, versions and ecosystems to OSV.dev | Use offline mode (the default in these skills) |
| OSV-Scanner, database download | Requests for public ecosystem databases; normal connection metadata | Approve only official advisory-download destinations; use strict offline flags or download archives separately; deny other egress |
| This repo's GitHub Actions check | This repo's own files, processed on GitHub's runners | Read-only token, redacted secret scanning, synthetic scanner fixture only, no report uploads |

Scan reports and SBOMs list your exact dependencies. The skills instruct agents to keep reports private, untracked and git-ignored, but cannot enforce those rules. Verify paths, sandbox and permissions; the AI provider may still receive tool output. Share only approved redacted summaries.

References: [OSV-Scanner offline mode](https://google.github.io/osv-scanner/usage/offline-mode/),
[skills installer telemetry](https://github.com/vercel-labs/skills/blob/main/docs/troubleshooting.md).
