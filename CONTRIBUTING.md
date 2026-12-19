# Contributing

Keep skills tool-neutral, concise, and consistent with the privacy and security policies. Use dummy examples, never real credentials, private project names or personal information. Review the full diff and commit author email before publishing. Preserve license attribution.

Run the repository checks locally before contributing:

```sh
python -m unittest discover -s tests -v
python scripts/validate_skills.py
```

For secret scanning, install a reviewed, verified release of Gitleaks separately and run from a trusted clone:

```sh
gitleaks git --redact=100 --log-opts="--all" .
gitleaks dir --redact=100 .
```

The checks validate the project's strict metadata convention and static safety guidance. They are not proof that an AI agent will follow it. Use synthetic adversarial test cases when evaluating agent behavior; never provide actual credentials, sensitive data or production access.

For security-sensitive contributions, consult [SECURITY.md](SECURITY.md) and [PRIVACY.md](PRIVACY.md). Do not disclose confidential findings through public issues, commits or review comments.
