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

    def test_offline_scan_by_default(self):
        for path in ("skills/vulnerability-check/SKILL.md", "skills/dependency-inventory/SKILL.md", "templates/AGENTS.md"):
            with self.subTest(path=path):
                self.assertIn("--offline --no-resolve", self.read(path))

    def test_offline_database_setup_is_documented(self):
        for path in ("skills/vulnerability-check/SKILL.md", "templates/AGENTS.md", "README.md"):
            with self.subTest(path=path):
                self.assertIn("--offline-vulnerabilities --download-offline-databases --no-resolve", self.read(path))

    def test_missing_database_is_not_clean(self):
        for path in ("skills/vulnerability-check/SKILL.md", "skills/dependency-inventory/SKILL.md", "templates/AGENTS.md"):
            with self.subTest(path=path):
                self.assertIn("no offline version of the OSV database is available", self.read(path))

    def test_sbom_format_is_a_real_value(self):
        # osv-scanner 2.x accepts cyclonedx-1-4 .. cyclonedx-1-7, not "cyclonedx-1".
        text = self.read("skills/dependency-inventory/SKILL.md")
        self.assertIn("--format cyclonedx-1-6", text)
        self.assertNotRegex(text, r"cyclonedx-1(?![-0-9])")

    def test_install_scripts_disabled(self):
        for path in ("skills/dependency-safety/SKILL.md", "templates/AGENTS.md"):
            with self.subTest(path=path):
                self.assertIn("npm ci --ignore-scripts --no-audit", self.read(path))

    def test_untrusted_content_and_scope(self):
        text = self.read("skills/vibe-coding-guardrails/SKILL.md")
        self.assertIn("without reproducing credentials", text)
        self.assertIn("outside the authorized workspace", text)

    def test_inventory_stays_inside_repo(self):
        text = self.read("skills/dependency-inventory/SKILL.md")
        for phrase in ("canonical path", "symlink", "outside that root"):
            self.assertIn(phrase, text)

    def test_installer_telemetry_and_pin(self):
        text = self.read("README.md")
        self.assertIn("DISABLE_TELEMETRY=1", text)
        self.assertIn("DO_NOT_TRACK=1", text)
        self.assertRegex(text, r"vibe-coding-security-skills@v\d+\.\d+\.\d+")

    def test_report_files_ignored(self):
        lines = self.read(".gitignore").splitlines()
        for pattern in (".security-reports/", ".codebase/", "osv-results.json", ".env", ".env.*"):
            self.assertIn(pattern, lines)


if __name__ == "__main__":
    unittest.main()
