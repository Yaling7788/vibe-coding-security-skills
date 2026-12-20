# Contributing

Fixes, more ecosystems and clearer wording are welcome.

- Keep skills tool-neutral: no agent-specific tool names. Any agent that reads `SKILL.md` files should work.
- Keep each skill short enough to read in a few minutes, and its `description` under about 250 characters.
- Check every command and flag against the tool's current `--help` or docs. Say which version you checked.
- Use made-up examples only: no real credentials, project names or personal data.
- Before opening a pull request, check your commit author email is one you're happy to make public.

Run the checks:

```sh
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```

The GitHub check also runs [Gitleaks](https://github.com/gitleaks/gitleaks) over the full history to catch
leaked secrets.
