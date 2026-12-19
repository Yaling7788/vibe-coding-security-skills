# Vibe Coding Security Skills

Practical security habits for AI coding agents, packaged in the open [Agent Skills](https://agentskills.io) format. Intended for agents that support this format, including Claude Code, OpenAI Codex, Cursor, GitHub Copilot and Gemini CLI. For tools without skill support, merge the [AGENTS.md template](templates/AGENTS.md) into existing project instructions.

These skills help agents verify dependencies, handle untrusted content, protect sensitive information and report which checks actually ran. They are **instructions, not enforced security controls**. Your agent, sandbox, project policy, CI and security tooling determine actual behavior.

## The skills

| Skill | Purpose |
|---|---|
| [vibe-coding-guardrails](skills/vibe-coding-guardrails/SKILL.md) | Everyday coding safety, secrets and privacy, prompt injection awareness, authorization, destructive-action approval and honest verification. |
| [dependency-safety](skills/dependency-safety/SKILL.md) | Review package identity, versions, provenance, lockfiles, installation scripts, registries and supply-chain risks before changing dependencies. |
| [dependency-inventory](skills/dependency-inventory/SKILL.md) | Produce a sanitized codebase manifest and local CycloneDX SBOMs of detected dependencies; report coverage and exclusions. |
| [vulnerability-check](skills/vulnerability-check/SKILL.md) | Review known vulnerabilities using OSV-Scanner V2, rank findings, recommend verified fixes and report partial or failed checks. |

## Install

**Recommended: review and install manually.**

1. Download or clone this repository from GitHub. Select a reviewed immutable commit SHA or verified signed release; do not blindly install from a moving branch. Read the skill files before enabling them in your agent.
2. Copy the desired directories from `skills/` into the agent's **project-scoped** skills directory. Prefer project scope over global installation to minimize unintended execution.
3. Follow the agent's official instructions for supported locations, file format and permissions. Do not overwrite existing security instructions.

| Agent | Documentation |
|---|---|
| Claude Code | [Agent Skills](https://code.claude.com/docs/en/skills) |
| OpenAI Codex | [Agent Skills](https://developers.openai.com/codex/skills) |
| Cursor | [Skills](https://cursor.com/docs/context/skills) |
| GitHub Copilot | [Agent Skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Gemini CLI | [Agent Skills](https://geminicli.com/docs/cli/skills/) |

**Optional third-party installer:** [skills](https://github.com/vercel-labs/skills) supports multiple agents. It is maintained separately, executes code and can send usage telemetry/security-audit requests. Review its source, release and [privacy options](https://github.com/vercel-labs/skills/blob/main/docs/troubleshooting.md) first. Pin an approved installer version and a reviewed repository commit; do not run an unpinned `npx` command. Example (POSIX shell, substitute both placeholders before running):

```sh
DISABLE_TELEMETRY=1 npx --ignore-scripts "skills@REVIEWED_INSTALLER_VERSION" add "Yaling7788/vibe-coding-security-skills@REVIEWED_COMMIT_SHA"
```

Confirm flags with the approved installer version, and do not grant extra permissions or make private project information available to it. Disabling installer telemetry does not make the package manager, agent or network offline. Manual installation avoids the installer entirely.

**No skill support?** Review and merge [templates/AGENTS.md](templates/AGENTS.md) into your project's existing agent rules. Do not overwrite them or install globally without approval.

### Scanner prerequisite

The scan and inventory skills use [OSV-Scanner V2](https://github.com/google/osv-scanner). It is separate from this repository. Follow the [official installation guide](https://google.github.io/osv-scanner/installation/), choose a supported reviewed release, verify its integrity using published checksums/signatures where available and confirm the version and flags locally. Do not download and execute unpinned tools automatically. Missing or incompatible tooling means the relevant checks are not run.

For private or unknown-classification projects, prepare an approved local advisory database before using the fully offline scan mode described in [vulnerability-check](skills/vulnerability-check/SKILL.md).

## Use it

Agents may load relevant skills automatically if supported and configured. You can also ask directly:

- "Run a vulnerability check on this repo, offline."
- "I want to add a PDF library. Follow dependency-safety."
- "Make a dependency inventory of this project; don't upload it."
- "Before I commit, check the diff against the guardrails."

Example report (illustrative, not actual scan results):

```text
Vulnerability check: example-app @ <commit>, OSV-Scanner <verified V2 version>
Mode: offline; database date: <date>
Coverage: 2 supported lockfiles; 1 unsupported artifact (partial)
Findings: <count and severity>; reachability: unknown
Checks: scanner completed with partial coverage; secret scan not run
```

## Privacy

The skill package itself contains no executable skill scripts, credentials, telemetry client or external service. The agent and optional third-party tools may have their own data access and network behavior; see [PRIVACY.md](PRIVACY.md).

- Local-only scanning is the default. Online vulnerability matching, package resolution and audits can disclose package metadata or other project information; obtain explicit approval for the destination and data scope.
- Keep raw scan reports, SBOMs, logs and secret findings private, git-ignored, and redacted before sharing.
- Never assume an AI agent's host or account is offline merely because a scanner is offline.

## Security and limitations

These instructions are not a sandbox, antivirus, DLP product, or guarantee that agents will obey them. They cannot reliably prevent prompt injection, malicious packages, secret leaks or all vulnerabilities without independent enforcement. Known-vulnerability scanners cannot detect all malware or unpublished vulnerabilities. Validate the supported release and test the controls in your own environment.

For security issues, see [SECURITY.md](SECURITY.md). Do not put live credentials, private repository content or sensitive data in public issues.

## Pairs well with

Other open-source projects (each has its own license, maintainers and risk profile; review and pin before adopting):

- [Superpowers](https://github.com/obra/superpowers) for development workflow.
- [Everything Claude Code](https://github.com/affaan-m/ECC) for coding and review practices.
- [skills](https://github.com/vercel-labs/skills) for optional installation.
- [OSV-Scanner GitHub Action](https://github.com/google/osv-scanner-action) for approved CI scanning.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for validation and safe contributions, and [CHANGELOG.md](CHANGELOG.md) for changes. Support for particular agent versions and environments should be tested rather than assumed.

## License

[MIT](LICENSE)
