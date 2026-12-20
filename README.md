# Vibe Coding Security Skills

Security habits for AI coding agents, packaged as skills that work in any agent that reads the open
[Agent Skills](https://agentskills.io) format: Claude Code, OpenAI Codex, Cursor, GitHub Copilot, Gemini CLI,
OpenCode, Windsurf, Cline and more. For agents without skill support, an [`AGENTS.md`](templates/AGENTS.md)
template carries a short version of the same rules.

AI agents write code fast. They also add packages that don't exist or are years out of date, paste secrets into
files, follow instructions hidden in web pages, and say "done" without running the tests. These skills make your
agent check before it acts, and tell you what it didn't check.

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

## Use it

Skills load when the task matches. You can also ask directly:

- "Run a vulnerability check on this repo."
- "I want to add a PDF library. Follow dependency-safety."
- "Make a dependency inventory of this project."
- "Before I commit, check the diff against the guardrails."

```
Vulnerability check: my-app @ 3f2a1c9, osv-scanner 2.x, offline (database 2026-01-01)
Result: 1 vulnerable package, 5 vulnerabilities (0 critical, 3 high, 2 medium, 0 low)

| Severity | Package      | Installed | Fix in  | IDs            | Where             |
|----------|--------------|-----------|---------|----------------|-------------------|
| High 7.2 | lodash (npm) | 4.17.15   | 4.17.21 | CVE-2021-23337 | package-lock.json |
```

## Limits

- These are instructions for an AI agent, not a security product. They make mistakes less likely; only things
  you turn on (lockfiles, CI checks, branch protection) enforce anything.
- Scanners only know **published** vulnerabilities, and only in dependencies they can read from lockfiles.
- Offline mode covers the scanner. Your agent, package manager and installer still use the network as they
  normally do. See [PRIVACY.md](PRIVACY.md).

## See also

- [OSV-Scanner GitHub Action](https://github.com/google/osv-scanner-action): run the check on pull requests and weekly.
- [Superpowers](https://github.com/obra/superpowers): brainstorm, plan and build with a review after each step.

## Contributing and license

Issues and pull requests are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).
[MIT](LICENSE).
