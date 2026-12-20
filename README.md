# Vibe Coding Security Skills

![Vibe Coding Security Skills: dependency safety, offline CVE scans and secret guardrails for any coding agent](assets/social-preview.png)

**Ship fast with AI, without shipping its mistakes.**

Drop-in security skills for AI coding agents: Claude Code, OpenAI Codex, Cursor, GitHub Copilot, Gemini CLI,
OpenCode, Windsurf, Cline and any other agent that reads the open [Agent Skills](https://agentskills.io) format.
Give vibe coding agents repeatable security controls: dependency safety, offline CVE scanning, SBOMs,
secret hygiene and prompt injection guardrails. Plain Markdown, no account or server required by the skills.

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

You shouldn't have to write a security prompt every time. Install once to give compatible agents a repeatable security checklist. When loaded, these skills guide the following checks:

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

**Recommended for maximum control:** review the source and copy the four `skills/` folders from a verified
commit (see manual installation below). No npm installer is required.

Replace `REVIEWED_SOURCE_COMMIT` with the full SHA of the source commit you have reviewed.

**Quick install with the [`skills`](https://github.com/vercel-labs/skills) installer** (supports
[50+ agents](https://github.com/vercel-labs/skills/blob/main/docs/agents.md); asks which ones you use):

```sh
# All four skills into the current project, pinned installer and reviewed source commit
DISABLE_TELEMETRY=1 npm_config_ignore_scripts=true npm_config_audit=false npx skills@1.11.0 add Yaling7788/vibe-coding-security-skills@REVIEWED_SOURCE_COMMIT --skill '*'

# For your user account instead of one project
DISABLE_TELEMETRY=1 npm_config_ignore_scripts=true npm_config_audit=false npx skills@1.11.0 add Yaling7788/vibe-coding-security-skills@REVIEWED_SOURCE_COMMIT --skill '*' -g
```

Requires Node.js 22.20 or later. `DISABLE_TELEMETRY=1` (or `DO_NOT_TRACK=1`) opts out of the installer's
telemetry and security-audit requests, not ordinary npm/GitHub traffic. The environment flags disable
npm install scripts and automatic auditing; no pin proves a package is safe or locks its entire dependency
tree. Use a clean environment without production credentials, review installer dependencies, and prefer
project-scoped installation over global installation. The banner illustrates the installer; use the pinned commands above.

**By hand:** clone the repo, verify and check out the full source commit shown above, inspect the folders in `skills/`, then copy them to your agent's skills folder:

| Agent | Project folder | User folder |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex and agents supporting the shared skills directory | `.agents/skills/` | `~/.agents/skills/` |

Some agents use their own folder; see the installer's [agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)
or your agent's docs.

**No skill support?** Merge [`templates/AGENTS.md`](templates/AGENTS.md) into your project's `AGENTS.md`, which
[many agents](https://agents.md) read automatically. In Claude Code, add `@AGENTS.md` to your `CLAUDE.md`.

## Set up scanning (once)

1. Install OSV-Scanner: see its [install guide](https://google.github.io/osv-scanner/installation/)
   (the examples and CI target v2.7.1; get the official versioned release and verify its published checksum).
   Check `osv-scanner --version` and the CLI help. Newer versions may differ; verify before use.
2. With approval, download public ecosystem databases from the project folder, restricting network access
   to the official OSV database endpoint or approved mirror. If that cannot be enforced, download archives
   separately using the [offline guide](https://google.github.io/osv-scanner/usage/offline-mode/).

   ```sh
   osv-scanner scan source --offline --download-offline-databases --no-resolve -r .
   ```

After that, run scans with `--offline --no-resolve`, ideally in a network-denied sandbox. Refresh the database with approval before a release.

## Try it

Compatible agents can load skills when a task matches; activation depends on the agent and settings. You can also explicitly ask:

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

**Does my code leave my machine?** Strict offline OSV scans do not query external vulnerability services;
database setup requires approved network access. Your AI provider, package manager and installer may
receive project information; the skills cannot enforce their privacy policies. See [PRIVACY.md](PRIVACY.md).

**Which agents does it work with?** Any agent that reads `SKILL.md` files (Claude Code, Codex, Cursor, Copilot,
Gemini CLI and many more). For others, use the [`AGENTS.md`](templates/AGENTS.md) template.

## How this fits your security stack

| Tool or control | Role |
|---|---|
| Vibe Coding Security Skills | Shift-left security guidance for AI coding agents before dependency changes, code reviews and releases |
| OSV-Scanner / Dependabot / Snyk | Detect known software supply chain vulnerabilities; findings still need review |
| Secret scanning, sandboxing, CI and branch protection | Enforce security controls independently of agent behavior |

Use the skills alongside, not instead of, automated security scanning and access controls.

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
