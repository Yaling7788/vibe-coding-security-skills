# Vibe Coding Security Skills

**Ship fast. Build with security in mind.**

Open-source **AI coding security guardrails** for vibe coding, AI-generated code and agentic software development. Give Claude Code, OpenAI Codex, Cursor, GitHub Copilot, Gemini CLI and other Agent Skills-compatible assistants a repeatable approach to dependency security, vulnerability scanning, prompt injection awareness, secret protection and secure coding.

[![Release validation](https://github.com/Yaling7788/vibe-coding-security-skills/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Yaling7788/vibe-coding-security-skills/actions/workflows/security.yml) · [MIT License](LICENSE) · [Agent Skills](https://agentskills.io) · [Privacy](PRIVACY.md)

[Quick start](#quick-start) · [Four skills](#four-security-skills) · [Use cases](#real-world-use-cases) · [FAQ](#frequently-asked-questions)

## Why vibe coding needs security guardrails

AI coding agents can build an application in minutes. They can also introduce unnecessary libraries, outdated dependencies, vulnerable transitive packages, leaked secrets and insecure access controls just as quickly.

Most developers do not want to stop and write a security prompt every time an agent makes a change. This toolkit gives AI coding assistants structured, reusable guidance for the decisions that matter:

- **Before coding:** validate assumptions, scope permissions and protect sensitive data.
- **Before adding a dependency:** verify its identity, provenance, version, license and risk.
- **Before releasing:** discover software components, check known CVEs and report gaps honestly.
- **Before sending data or executing risky commands:** get explicit approval.

No account, server or paid subscription is required by the skills themselves. They are readable Markdown, not a new agent framework or runtime.

> **Security as a development habit, not an afterthought.** The skills guide agent behavior; enforce critical controls with permissions, sandboxing, CI and independent security tools.

## Quick start

### 1. Install the skills in your project

Start with the [security-reviewed skill revision](https://github.com/Yaling7788/vibe-coding-security-skills/tree/4ce9856bf60e952930687d57f204aed41c8eb601/skills). Review the four skill files, then copy the desired skill folders into your project's supported skills directory. Review later revisions and pin an immutable commit or verified signed release before updating.

| Coding assistant | Project-scoped installation |
|---|---|
| Claude Code | Copy folders to `.claude/skills/` ([docs](https://code.claude.com/docs/en/skills)) |
| OpenAI Codex | Copy folders to `.agents/skills/` ([docs](https://developers.openai.com/codex/skills)) |
| Cursor | Follow its [skills documentation](https://cursor.com/docs/context/skills) |
| GitHub Copilot | Follow its [agent skills documentation](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Gemini CLI | Follow its [skills documentation](https://geminicli.com/docs/cli/skills/) |
| Other AI coding tools | Use the [AGENTS.md template](templates/AGENTS.md) where supported |

Each skill directory contains its own `SKILL.md`. Preserve existing project policies; prefer installing only the skills you need, at project scope, rather than globally. Verify the skill is loaded by the installed agent version.

### 2. Give your agent a task

Prompt your coding assistant:

```text
Before making changes, follow vibe-coding-guardrails and dependency-safety.
Verify any new dependencies, protect secrets, and report which security
checks were run, which failed, and which were not run.
```

That's it for guidance. For dependency inventories and CVE scanning, [set up OSV-Scanner V2](#vulnerability-scanning-setup) separately. You can adopt the two guardrail skills without installing a scanner.

### Optional: install via the third-party skills CLI

The [skills installer](https://github.com/vercel-labs/skills) supports multiple agents. Review and pin its version, verify the selected skill commit, and inspect its [telemetry and privacy options](https://github.com/vercel-labs/skills/blob/main/docs/troubleshooting.md). Manual installation avoids executing this installer.

```sh
# Substitute a reviewed installer version and immutable repository commit.
DISABLE_TELEMETRY=1 npx --ignore-scripts "skills@REVIEWED_INSTALLER_VERSION" add "Yaling7788/vibe-coding-security-skills@REVIEWED_COMMIT_SHA"
```

Confirm flags against the approved installer release. Do not grant unnecessary permissions or allow private project data to reach the installer. Telemetry opt-out does not make the package manager, agent, or network offline.

**No native skills support?** Review and merge [templates/AGENTS.md](templates/AGENTS.md) into your existing project rules—do not overwrite them.

## Four security skills

| Skill | Security capability | When to use it |
|---|---|---|
| [vibe-coding-guardrails](skills/vibe-coding-guardrails/SKILL.md) | Secure coding, prompt injection awareness, secret and privacy guidance, authorization, approval boundaries and verification | Every coding task and pre-release review |
| [dependency-safety](skills/dependency-safety/SKILL.md) | Software supply chain security: package identity, versions, provenance, integrity, lifecycle scripts, dependency confusion and license review | Before adding, upgrading or removing dependencies |
| [dependency-inventory](skills/dependency-inventory/SKILL.md) | Software Bill of Materials (SBOM), CycloneDX and inventory of detected software dependencies | After dependency changes or before a release |
| [vulnerability-check](skills/vulnerability-check/SKILL.md) | Open-source dependency vulnerability scanning (known CVEs), severity, fix guidance and coverage reporting with OSV-Scanner V2 | Before deployment and after dependency updates |

```mermaid
flowchart TD
    A[AI coding task] --> B[Security guardrails]
    B --> C[Verify dependency changes]
    C --> D[Inventory detected components / SBOM]
    D --> E[Scan known vulnerabilities]
    E --> F[Report findings, coverage and approvals]
```

Use the skills together, or adopt them independently. They are workflow guidance, not an automatic or mandatory pipeline.

## Real-world use cases

| Scenario | Ask your AI coding agent |
|---|---|
| Adding a library | Review this dependency for typosquatting, known vulnerabilities, provenance, licenses and installation scripts before adding it. |
| Auditing a vibe-coded app | Review the code against the security guardrails; prioritize secrets, injection, authorization and unsafe external calls. |
| Checking CVEs | Scan the repository's supported lockfiles for known vulnerabilities offline. Report affected versions, verified fixes, coverage and exclusions. |
| Producing an SBOM | Create a local CycloneDX dependency inventory. Keep the output private and report any unsupported components. |
| Reviewing an AI-generated change | Review the diff for insecure code, dependency drift, secrets and skipped tests. Do not modify or deploy without approval. |
| Protecting confidential projects | Keep network-enabled scans and package audit requests disabled unless the destination and data scope are approved. |

### Example: what a responsible agent report looks like

Illustrative output, not an actual scan or agent benchmark:

```text
Task: Add a PDF library
Decision: Pending approval — verify dependency identity and risk first
Dependency changes: none yet
Secret handling: no real credentials in examples or reports
Vulnerability scan: NOT RUN — approved offline database unavailable
Next step: prepare the offline database, review license and lockfile
```

The skills encourage agents to distinguish **pass**, **findings**, **partial**, **failed** and **not run** rather than calling incomplete checks clean.

## Why this toolkit?

- **Agent-neutral:** open [Agent Skills](https://agentskills.io) format instead of a proprietary agent framework.
- **Lightweight:** four readable, inspectable skills; no executable skill scripts, runtime service or telemetry client in the skill package.
- **Privacy-first:** fully offline vulnerability scanning by default when properly configured; no automatic online fallback.
- **Supply-chain-aware:** review direct and transitive dependency changes, immutable versions, install scripts and trusted sources.
- **Independent verification:** integrates with OSV-Scanner for published vulnerabilities and reports scope and gaps.
- **Open source:** MIT-licensed, reviewable, adaptable and community-driven.

## Vulnerability scanning setup

The vulnerability and inventory skills use [OSV-Scanner V2](https://github.com/google/osv-scanner), which is an independent tool. Follow the [official installation guide](https://google.github.io/osv-scanner/installation/), choose a supported reviewed release and verify published checksums/signatures where available. Confirm the actual scanner version and supported flags.

Prepare a local advisory database using approved network access before scanning. With a compatible scanner and a pre-populated database, an example local scan is:

```sh
osv-scanner scan source --offline --no-resolve -r .
```

Review scope, paths and scanner exclusions first. Prefer an egress-denied sandbox for private projects. Do not automatically download tools or databases during the offline scan. See [vulnerability-check](skills/vulnerability-check/SKILL.md) for full requirements, exit codes, limitations, database freshness and approval handling.

## Frequently asked questions

### How do I secure code generated by AI or vibe coding tools?

Use `vibe-coding-guardrails` as a reusable security review guide and `dependency-safety` before changing libraries. Combine these instructions with access controls, secrets management, isolated execution, tests, code review, static application security testing (SAST), software composition analysis (SCA) and CI appropriate to your project.

### How do I scan vibe-coded applications for vulnerabilities and CVEs?

Use `vulnerability-check` with a verified OSV-Scanner V2 release and supported dependency artifacts. It can identify published dependency vulnerability records; it cannot detect every application flaw, malicious package or undisclosed vulnerability. Use separate secret scanning, static analysis and other application security controls as appropriate.

### Can I generate an SBOM for an AI-generated application?

Yes: `dependency-inventory` guides supported local inventory generation using CycloneDX, with explicit coverage, sanitized metadata and private output. The result is limited to what the scanner can detect.

### Does this provide enforced AI agent security controls or prevent prompt injection?

No. These skills are advisory security instructions. They help agents recognize untrusted instructions, request approval for risky actions, and handle sensitive data with care. Actual enforcement requires the agent's sandbox, scoped file and network permissions, policy gates and independent security controls. Prompt injection cannot be reliably eliminated with instructions alone.

### Does it work with Claude Code, Codex, Cursor, Copilot or Gemini CLI?

The skills use the common Agent Skills format and are intended for compatible versions of these tools. Use the installation documentation above and validate compatibility in your own environment. Automatic loading and agent compliance are not guaranteed. Tools without skill support may use the AGENTS.md template.

## Privacy and security

The skills themselves include no telemetry client or executable skill scripts. Hosted agents, GitHub, package managers, the optional installer and scanner tooling have their own privacy and network behavior. Offline scanning does not make an AI agent or package manager offline.

- Online scanning, package resolution and audits can disclose dependency metadata; require explicit approval for the data and destination.
- Keep raw scan reports, SBOMs, logs and secret findings private, git-ignored and redacted before sharing.
- Do not assume a scanner result proves absence of risk. Validate coverage, database freshness and agent behavior.

Read the full [privacy policy](PRIVACY.md) and [security policy](SECURITY.md). Please do not disclose live credentials, personal data or private project details in public issues. Repository CI checks metadata, static policy tests and secret patterns; it does not certify end-to-end agent behavior.

## Works alongside other developer tools

These independently maintained projects may complement the skills. Review, approve and pin versions before adopting them:

- [Superpowers](https://github.com/obra/superpowers) — development workflows.
- [Everything Claude Code](https://github.com/affaan-m/ECC) — coding and review practices.
- [skills](https://github.com/vercel-labs/skills) — optional skill installation.
- [OSV-Scanner GitHub Action](https://github.com/google/osv-scanner-action) — approved CI dependency scanning.

## Contributing

Share suggestions for AI coding security workflows, safe synthetic test cases and additional agent compatibility checks. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md) before contributing.

**If these skills help you ship AI-generated code more responsibly, give the repository a star ⭐ and share it with developers building with AI.** Stars help other developers discover the project.

## License

[MIT](LICENSE)
