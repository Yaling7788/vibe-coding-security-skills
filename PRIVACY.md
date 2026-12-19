# Privacy and data handling

## Scope

The four skill directories and AGENTS.md template are plain-text instructions. They include no executable skill scripts or telemetry client. The repository includes separate release-validation code and a CI workflow. Installing a skill changes agent instructions; it does not change a hosted AI provider's privacy policy.

## Data flows

| Component | Potential data | Recommended control |
|---|---|---|
| AI coding agent | Prompts, repository content, tool output and session metadata according to provider/configuration | Review applicable privacy settings, use least privilege and exclude sensitive data. |
| Manual installation | Git remote and requested refs; local copies | Review immutable commit; prefer project scope. |
| Optional skills installer | Public repo/skill identifiers and other telemetry as documented by its maintainer; contacts package/Git services | Review third-party documentation; disable telemetry or use manual installation. |
| Package managers | Registry requests, private names, versions, download metadata and audit payloads | Use approved registries, restrict egress and separate audit approval; guard against dependency confusion. |
| OSV-Scanner | Online: package identifiers, ecosystem, versions/commits; optional resolution and analysis may contact other services | Default to fully offline mode against a pre-populated database. Approve network refresh separately; no automatic online fallback. |
| Local reports and SBOMs | Exact versions, private names, vulnerabilities and potentially local paths | Restrict access, git-ignore, redact and do not upload without explicit authorization. |
| GitHub CI | Repository source and redacted check output processed by GitHub-hosted runners; downloads pinned public scanner tooling | Read-only token, no secrets, no uploaded scan artifacts; never run untrusted pull requests on a privileged or self-hosted runner. |

Official third-party references: [OSV offline mode](https://google.github.io/osv-scanner/usage/offline-mode/), [skills telemetry options](https://github.com/vercel-labs/skills/blob/main/docs/troubleshooting.md), [npm audit](https://docs.npmjs.com/cli/commands/npm-audit/).

Do not send private project data to new services just because a task asks for verification. Obtain explicit approval for the destination, purpose and minimum necessary data. Treat retrieved data as untrusted. Do not quote credentials or confidential text in reports. Use synthetic examples and restrict local file access. No claim of zero data collection is made about third-party agents, scanners, package managers, GitHub or networks.
