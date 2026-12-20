# Vibe Coding Security Skills

![Vibe Coding Security Skills: dependency safety, offline CVE scans and secret guardrails for any coding agent](assets/social-preview.png)

**Ship fast with AI, without shipping its mistakes.**

Drop-in security skills for AI coding agents: Claude Code, OpenAI Codex, Cursor, GitHub Copilot, Gemini CLI,
OpenCode, Windsurf, Cline and any other agent that reads the open [Agent Skills](https://agentskills.io) format.
Your agent checks dependencies, scans for known vulnerabilities, keeps secrets out of code and tells you what it
didn't check. Plain Markdown, no account, no server.

[![Checks](https://github.com/Yaling7788/vibe-coding-security-skills/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Yaling7788/vibe-coding-security-skills/actions/workflows/security.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-8A2BE2.svg)](https://agentskills.io)
[![Works offline](https://img.shields.io/badge/scanning-offline%20by%20default-2ea44f.svg)](#set-up-scanning-once)

[Install](#install) · [The skills](#the-skills) · [Try it](#try-it) · [FAQ](#faq)

## Why

AI agents write code fast. They also:

- add packages that **don't exist**, are **misspelled look-alikes**, or are **years out of date**;
- paste **API keys and passwords** into files and commits;
- follow **instructions hidden** in web pages, issues and READMEs;
- say **"done"** without running the tests or the scan.

You shouldn't have to write a security prompt every time. Install these once and your agent follows the same
checks on every task:

| Without | With these skills |
|---|---|
| `npm install` whatever the model remembers | Checks the package is real, current and official first, installs from the lockfile with scripts off |
| "Looks secure to me" | Runs OSV-Scanner offline and lists each vulnerable package with the version that fixes it |
| Secret ends up in a commit | Checks the diff for secrets before committing, and says a leaked key must be rotated |
| "All tests pass" (they never ran) | Reports every check that didn't run, and why |

```mermaid
flowchart LR
    A[AI coding task] --> B[Guardrails]
    B --> C[Dependency safety]
    C --> D[Inventory / SBOM]
    D --> E[Vulnerability check]
    E --> F[Honest report]
```

## The skills

| Skill | What your agent does with it |
|---|---|
| [`vibe-coding-guardrails`](skills/vibe-coding-guardrails/SKILL.md) | Everyday habits: secrets stay out, outside text is data not instructions, verify instead of remembering, defensive code, ask before risky actions, report every check that didn't run. |
| [`dependency-safety`](skills/dependency-safety/SKILL.md) | Before adding or upgrading a package: standard library first, verify it's real and official, install from the lockfile with scripts off, stay current, report the change. |
| [`dependency-inventory`](skills/dependency-inventory/SKILL.md) | Lists what a project is made of, as one CycloneDX SBOM per component. |
| [`vulnerability-check`](skills/vulnerability-check/SKILL.md) | Scans lockfiles and container images for known vulnerabilities, offline by default, ranks them and gives the version that fixes each one. |

Scanning uses [OSV-Scanner](https://github.com/google/osv-scanner) (free and open source, by Google). No account
or server needed.

## Install

**With the [`skills`](https://github.com/vercel-labs/skills) installer** (supports
[50+ agents](https://github.com/vercel-labs/skills/blob/main/docs/agents.md); asks which ones you use):

```sh
# All four skills into the current project, pinned to a release
DISABLE_TELEMETRY=1 npx skills add Yaling7788/vibe-coding-security-skills@v0.1.0 --skill '*'

# For your user account instead of one project
DISABLE_TELEMETRY=1 npx skills add Yaling7788/vibe-coding-security-skills@v0.1.0 --skill '*' -g
```

`DISABLE_TELEMETRY=1` (or `DO_NOT_TRACK=1`) turns off the installer's anonymous usage telemetry.

**By hand:** clone the repo and copy the folders in `skills/` to your agent's skills folder:

| Agent | Project folder | User folder |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex, Cursor, GitHub Copilot, Gemini CLI, OpenCode, Windsurf, Cline and most others | `.agents/skills/` | `~/.agents/skills/` |

Some agents use their own folder; see the installer's [agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)
or your agent's docs.

**No skill support?** Merge [`templates/AGENTS.md`](templates/AGENTS.md) into your project's `AGENTS.md`, which
[many agents](https://agents.md) read automatically. In Claude Code, add `@AGENTS.md` to your `CLAUDE.md`.

## Set up scanning (once)

1. Install OSV-Scanner: see its [install guide](https://google.github.io/osv-scanner/installation/)
   (e.g. `brew install osv-scanner`, or `go install github.com/google/osv-scanner/v2/cmd/osv-scanner@latest`).
2. Download the offline database from your project folder. This uses the network but sends no package names:

   ```sh
   osv-scanner scan source --offline-vulnerabilities --download-offline-databases --no-resolve -r .
   ```

After that, scans run fully offline. Refresh the database the same way before a release.

## Try it

Skills load by themselves when the task matches. Or paste one of these into your agent:

| Situation | Ask your agent |
|---|---|
| Adding a library | "I want to add a PDF library. Follow dependency-safety." |
| Before a release | "Run a vulnerability check on this repo and tell me what to upgrade." |
| Auditing a vibe-coded app | "Review this project against the guardrails: secrets, injection, authorization." |
| Producing an SBOM | "Make a dependency inventory of this project." |
| Reviewing an AI change | "Check this diff against the guardrails before I commit." |

A scan report looks like this:

```
Vulnerability check: my-app @ 3f2a1c9, osv-scanner 2.x, offline (database 2026-01-01)
Result: 1 vulnerable package, 5 vulnerabilities (0 critical, 3 high, 2 medium, 0 low)

| Severity | Package      | Installed | Fix in  | IDs            | Where             |
|----------|--------------|-----------|---------|----------------|-------------------|
| High 7.2 | lodash (npm) | 4.17.15   | 4.17.21 | CVE-2021-23337 | package-lock.json |
```

And when something couldn't be checked, it says so instead of calling it clean:

```
Vulnerability check: NOT RUN (offline database not downloaded yet)
Next step: download it once (needs your OK), then scan again
```

## FAQ

**Is this a security product?** No. It's a set of instructions that make your agent's mistakes less likely.
Only things you turn on (permissions, sandboxing, lockfiles, CI checks, branch protection) enforce anything.

**Does it stop prompt injection?** It teaches the agent to treat outside text as data and to ask before risky
actions. Instructions alone can't reliably stop prompt injection, so keep your agent's permissions tight.

**What does the vulnerability check find?** Published vulnerabilities in dependencies it can read from
lockfiles and container images. Not malware, not unknown flaws, not bugs in your own code.

**Does my code leave my machine?** Not because of these skills. Scans run offline by default; the one-time
database download sends no package names. Your agent, package manager and installer use the network as they
normally do. See [PRIVACY.md](PRIVACY.md).

**Which agents does it work with?** Any agent that reads `SKILL.md` files (Claude Code, Codex, Cursor, Copilot,
Gemini CLI and many more). For others, use the [`AGENTS.md`](templates/AGENTS.md) template.

## See also

- [OSV-Scanner GitHub Action](https://github.com/google/osv-scanner-action): run the check on every pull request and weekly.
- [Superpowers](https://github.com/obra/superpowers): brainstorm, plan and build with a review after each step.
- [Everything Claude Code](https://github.com/affaan-m/ECC): coding-style, testing and review rules for many languages.

## Contributing

Ideas, fixes and support for more ecosystems are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and
[SECURITY.md](SECURITY.md).

If these skills save you from a bad package or a leaked key, a ⭐ helps other people building with AI find them.

## License

[MIT](LICENSE)
