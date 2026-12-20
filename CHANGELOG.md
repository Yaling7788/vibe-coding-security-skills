# Changelog

## 0.1.1 (unreleased)

- Strict offline database setup; explicit network and approval boundaries.
- Pinned installer and reviewed source commit; manual installation recommended.
- Safer Python wheel installation, private registry mapping and validated scan/SBOM output paths.
- Explicit SBOM coverage and version validation; security instructions distinguished from enforcement.
- Expanded regression tests and network-denied OSV-Scanner CI smoke testing with synthetic data.

## 0.1.0

First release.

- Four skills: `vibe-coding-guardrails`, `dependency-safety`, `dependency-inventory`, `vulnerability-check`.
- Offline vulnerability scanning by default, with the one-time database download step.
- `AGENTS.md` template for agents without skill support.
- Repository checks: skill format validation, tests, and a Gitleaks secret scan of the full history.
