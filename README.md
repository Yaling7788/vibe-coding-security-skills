# Vibe Coding Security Skills

Security habits for AI coding agents, packaged as skills that work in **any** agent that supports the open
[Agent Skills](https://agentskills.io) format: Claude Code, OpenAI Codex, Cursor, GitHub Copilot, Gemini CLI,
Windsurf, OpenCode, Cline, Roo Code, Kiro, Amp and many more. For tools without skill support, an
[`AGENTS.md`](templates/AGENTS.md) rules file carries a condensed version of the same rules.

AI agents write code fast. They also add packages that don't exist or are years out of date, paste secrets into
files, follow instructions hidden in web pages, and say "done" without running the tests. These skills make
your agent check before it acts and tell you what it didn't check.

## The skills

| Skill | What your agent does with it |
|---|---|
| [`vibe-coding-guardrails`](skills/vibe-coding-guardrails/SKILL.md) | Everyday habits: no secrets in code or chat, untrusted text is data not instructions, verify instead of remembering, defensive code, ask before anything destructive, report every check that didn't run. |
| [`dependency-safety`](skills/dependency-safety/SKILL.md) | Before adding or upgrading a package: standard library first, verify the package is real and official, stay current (with a 3-day cooldown), review the lockfile, report every change. |
| [`dependency-inventory`](skills/dependency-inventory/SKILL.md) | Lists what a project is made of: a `codebase.json` of its components and one SBOM (CycloneDX) per component. |
| [`vulnerability-check`](skills/vulnerability-check/SKILL.md) | Scans lockfiles and container images for known vulnerabilities, ranks them, and tells you which version fixes each one. |

The scanning uses [OSV-Scanner](https://github.com/google/osv-scanner) (free, open source, by Google) against
the [OSV.dev](https://osv.dev) database. No account and no server needed.

## Install

**Any agent, one command** (uses the open-source [`skills`](https://github.com/vercel-labs/skills) installer,
which supports over 50 agents; see its [agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)):

```sh
# Into the current project (asks which agents you use)
npx skills add Yaling7788/vibe-coding-security-skills

# For your user account, all skills, for specific agents
npx skills add Yaling7788/vibe-coding-security-skills --skill '*' -g -a claude-code -a codex -a cursor
```

**Manually:** copy the folders in `skills/` to your agent's skills folder:

| Agent | Project folder | User folder |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| OpenAI Codex, Cursor, GitHub Copilot, Gemini CLI, OpenCode, Windsurf, Cline and most others | `.agents/skills/` | `~/.agents/skills/` |

Folders per that installer's agent list; some agents (Kiro, Antigravity) use their own. Check your agent's docs: [Claude Code](https://code.claude.com/docs/en/skills),
[Codex](https://developers.openai.com/codex/skills), [Cursor](https://cursor.com/docs/context/skills),
[GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills),
[Gemini CLI](https://geminicli.com/docs/cli/skills/).

**No skill support?** Copy [`templates/AGENTS.md`](templates/AGENTS.md) into your project root. Many agents (Codex, Cursor, Gemini CLI, Amp, Jules, Zed, Windsurf, Aider, Roo Code and others, see
[agents.md](https://agents.md)) read it automatically; in Claude Code, add the line `@AGENTS.md` to your `CLAUDE.md`. You
can also paste it into a chat assistant's custom instructions.

**For the scans,** install OSV-Scanner once: see its
[installation guide](https://google.github.io/osv-scanner/installation/) (for example `brew install osv-scanner`,
or `go install github.com/google/osv-scanner/v2/cmd/osv-scanner@latest`).

## Use it

Skills load by themselves when the task matches. You can also ask directly:

- "Run a vulnerability check on this repo."
- "I want to add a PDF library. Follow dependency-safety."
- "Make a dependency inventory of this project."
- "Before I commit, check the diff against the guardrails."

A typical scan report:

```
Vulnerability check: my-app @ 3f2a1c9, osv-scanner 2.x, online
Result: 1 vulnerable package, 5 vulnerabilities (0 critical, 3 high, 2 medium, 0 low)

| Severity | Package      | Installed | Fix in  | IDs            | Where             |
|----------|--------------|-----------|---------|----------------|-------------------|
| High 7.2 | lodash (npm) | 4.17.15   | 4.17.21 | CVE-2021-23337 | package-lock.json |
```

## Privacy

- Online scans send **package names and versions** to OSV.dev, never source code. For private projects, use
  offline mode (the skill explains how), which downloads the database and matches locally.
- The skills tell the agent to ask before installing tools, setting up CI, upgrading packages or sending data to
  any new service.

## Limits

These are instructions for an AI agent, not a security product. They make mistakes less likely; they don't
prevent them. Only things you actually turn on (lockfiles, CI checks, branch protection, platform alerts)
enforce anything. Scanners only know **published** vulnerabilities. Keep reviewing what your agent writes.

## Pairs well with

Open-source projects I use alongside these skills (each has its own license and authors):

- [Superpowers](https://github.com/obra/superpowers): brainstorm → plan → build with a review after every step.
- [Everything Claude Code](https://github.com/affaan-m/ECC): coding-style, testing, code-review and security
  rules for many languages.
- [`skills`](https://github.com/vercel-labs/skills): the installer above, and a directory of other skills.
- [OSV-Scanner GitHub Action](https://github.com/google/osv-scanner-action): run the vulnerability check on every
  pull request and weekly.

## Contributing

Issues and pull requests are welcome: fixes, more ecosystems, better wording. Keep skills tool-neutral (no
agent-specific tool names) and short enough to read in a few minutes.

## License

[MIT](LICENSE)
