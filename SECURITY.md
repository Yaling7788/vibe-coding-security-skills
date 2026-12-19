# Security policy

## Scope

Report vulnerabilities in these skills, the installation guidance, repository validation tooling, or unsafe instructions that could cause data exposure or unapproved execution. These skills are advisory and depend on the host agent's permissions and compliance; they are not a security product or certification.

## Reporting

Use this repository's **Security → Report a vulnerability** option when private vulnerability reporting is enabled. If it is unavailable, open a public issue asking the maintainers to provide a private reporting channel, with no vulnerability details or sensitive information.

Provide the affected commit or release, skill/file, impact and a minimal synthetic reproduction. Do not include real access tokens, personal information, proprietary source, internal hostnames, private dependency inventories, or any raw sensitive scan output. Do not test against systems you do not own or have authorization to test.

Maintainers should acknowledge, investigate and coordinate disclosure as resources permit. Avoid publishing exploitable details until a fix or coordinated disclosure is appropriate. No bug bounty or response-time guarantee is implied.

## Supported versions

Security fixes are intended for the current maintained default branch. Verify the latest release notes and review immutable revisions before installing. No long-term support commitment is implied.

## Release checks

Before publication, review all reachable Git history and metadata for sensitive information, validate each skill, run tests and dedicated secret scanning, and confirm repository security settings (secret scanning, push protection, private vulnerability reporting and branch protections where available). Signing and publishing releases require maintainer action.
