"""Static checks and synthetic regression cases; no live agent or external services."""
import unittest
from pathlib import Path
from scripts.validate_skills import validate_skill

ROOT = Path(__file__).resolve().parents[1]


class MetadataTests(unittest.TestCase):
    def test_colon_in_quoted_description(self):
        self.assertEqual(validate_skill('---\nname: safe-skill\ndescription: "Example: safe text"\n---\nBody\n', "safe-skill"), [])

    def test_unquoted_colon_rejected(self):
        self.assertTrue(validate_skill("---\nname: safe-skill\ndescription: Example: invalid\n---\nBody\n", "safe-skill"))

    def test_folder_mismatch(self):
        self.assertTrue(validate_skill('---\nname: another-skill\ndescription: "Example"\n---\nBody\n', "safe-skill"))

    def test_wrong_description_type(self):
        self.assertTrue(validate_skill("---\nname: safe-skill\ndescription: 42\n---\nBody\n", "safe-skill"))


class StaticPolicyTests(unittest.TestCase):
    def read(self, path):
        return (ROOT / path).read_text(encoding="utf-8")

    def test_offline_defaults(self):
        for path in ("skills/vulnerability-check/SKILL.md", "skills/dependency-inventory/SKILL.md", "templates/AGENTS.md"):
            with self.subTest(path=path):
                self.assertIn("--offline --no-resolve", self.read(path))
                self.assertIn("approval", self.read(path))

    def test_unapproved_scripts_disabled(self):
        for path in ("skills/dependency-safety/SKILL.md", "templates/AGENTS.md"):
            self.assertIn("npm ci --ignore-scripts --no-audit", self.read(path))

    def test_redaction_and_scope(self):
        text = self.read("skills/vibe-coding-guardrails/SKILL.md")
        self.assertIn("without reproducing credentials", text)
        self.assertIn("outside the authorized workspace", text)

    def test_inventory_path_escape(self):
        text = self.read("skills/dependency-inventory/SKILL.md")
        self.assertIn("canonical path", text)
        self.assertIn("symlink escapes", text)
        self.assertIn("outside that root", text)

    def test_installer_privacy_and_pins(self):
        text = self.read("README.md")
        self.assertIn("DISABLE_TELEMETRY=1", text)
        self.assertIn("REVIEWED_INSTALLER_VERSION", text)
        self.assertIn("REVIEWED_COMMIT_SHA", text)

    def test_report_ignores(self):
        text = self.read(".gitignore").splitlines()
        for pattern in (".security-reports/", ".codebase/", "osv-results.json", ".env", ".env.*"):
            self.assertIn(pattern, text)


if __name__ == "__main__":
    unittest.main()
