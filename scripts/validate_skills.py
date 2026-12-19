"""Validate this repository's deliberately narrow, dependency-free skill metadata convention.

The upstream format is YAML; this repository uses name plus a JSON-quoted
description (a YAML-compatible subset) so validation needs no YAML dependency.
This does not execute skill instructions or test any downstream agent.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "dependency-inventory",
    "dependency-safety",
    "vibe-coding-guardrails",
    "vulnerability-check",
}


def validate_skill(text, folder):
    errors = []
    parts = text.split("---\n", 2)
    if len(parts) != 3 or parts[0] or not parts[2].strip():
        return ["missing frontmatter or body"]
    # Strict local convention: exactly two fields, one per line.
    fields = parts[1].splitlines()
    if len(fields) != 2 or not fields[0].startswith("name: ") or not fields[1].startswith("description: "):
        return ["expected name and quoted description"]
    name = fields[0][len("name: "):]
    if name != folder or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append("invalid or mismatched skill name")
    try:
        desc = json.loads(fields[1][len("description: "):])
        if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024:
            errors.append("invalid description length or type")
    except json.JSONDecodeError:
        errors.append("description must be a JSON-quoted YAML-compatible string")
    if len(parts[2].splitlines()) > 500:
        errors.append("body exceeds the project's 500-line limit")
    return errors


def main():
    base = ROOT / "skills"
    actual = {p.name for p in base.iterdir()}
    if actual != EXPECTED:
        print("Unexpected or missing skills", file=sys.stderr)
        return 1
    failed = False
    for name in sorted(EXPECTED):
        folder = base / name
        path = folder / "SKILL.md"
        if folder.is_symlink() or path.is_symlink() or not path.is_file() or {p.name for p in folder.iterdir()} != {"SKILL.md"}:
            print(f"{name}: unexpected resources or invalid skill path", file=sys.stderr)
            failed = True
            continue
        errors = validate_skill(path.read_text(encoding="utf-8"), name)
        if errors:
            # Print error category, not potentially sensitive metadata.
            print(f"{name}: {', '.join(errors)}", file=sys.stderr)
            failed = True
        else:
            print(f"{name}: PASS")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
