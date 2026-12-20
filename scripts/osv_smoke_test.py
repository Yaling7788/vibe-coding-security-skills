"""Run the pinned scanner against synthetic data with Docker networking disabled.
No project data, host credentials or actual package installation is used.
Run explicitly on a trusted CI runner with Docker; not shipped as a skill.
"""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import zipfile

IMAGE = "ghcr.io/google/osv-scanner:v2.7.1@sha256:a70ffffc2bfd33482953e5d6b64c6fcdb30239717a07b0f0d3ab2859ce3e4cde"
PACKAGE = "example-skill-fixture"
ADVISORY = "TEST-2026-001"


def main():
    # Only the image pull needs network. All subsequent containers use
    # --pull=never and --network=none; mounts contain generated fixtures only.
    subprocess.run(["docker", "pull", IMAGE], check=True, timeout=300)
    with tempfile.TemporaryDirectory(prefix="osv-fixture-") as temp:
        root = Path(temp)
        project, cache, output = (root / n for n in ("project", "cache", "output"))
        for folder in (project, cache, output):
            folder.mkdir()
        lockfile = {
            "name": "synthetic-project", "version": "1.0.0", "lockfileVersion": 3,
            "requires": True,
            "packages": {
                "": {"name": "synthetic-project", "version": "1.0.0", "dependencies": {PACKAGE: "1.0.0"}},
                f"node_modules/{PACKAGE}": {"version": "1.0.0"},
            },
        }
        (project / "package-lock.json").write_text(json.dumps(lockfile), encoding="utf-8")
        db = cache / "osv-scalibr" / "npm" / "all.zip"
        db.parent.mkdir(parents=True)
        advisory = {
            "schema_version": "1.6.0", "id": ADVISORY,
            "modified": "2026-01-01T00:00:00Z",
            "summary": "Synthetic CI fixture, not a real advisory",
            "affected": [{
                "package": {"ecosystem": "npm", "name": PACKAGE, "purl": f"pkg:npm/{PACKAGE}"},
                "ranges": [{"type": "SEMVER", "events": [{"introduced": "0"}, {"fixed": "2.0.0"}]}],
                "versions": ["1.0.0"],
            }],
        }
        with zipfile.ZipFile(db, "w") as archive:
            archive.writestr(f"{ADVISORY}.json", json.dumps(advisory))

        command = [
            "docker", "run", "--rm", "--pull=never", "--network=none",
            "--read-only", "--cap-drop=ALL", "--security-opt=no-new-privileges",
            "--user", f"{os.getuid()}:{os.getgid()}", "--tmpfs", "/tmp:rw,nosuid,nodev,noexec",
            "--env", "HOME=/tmp", "--env", "OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY=/cache",
            "--mount", f"type=bind,source={project},target=/fixture-project,readonly",
            "--mount", f"type=bind,source={cache},target=/cache,readonly",
            "--mount", f"type=bind,source={output},target=/output",
            IMAGE,
        ]

        def scan(*args):
            result = subprocess.run(command + list(args), capture_output=True, text=True, timeout=120)
            print(result.stdout, result.stderr)
            return result

        version = scan("--version")
        assert version.returncode == 0 and "2.7.1" in (version.stdout + version.stderr), "Unexpected scanner version"

        # Run the exact documented CLI flags against an invented package/advisory.
        args = ["scan", "source", "--offline", "--no-resolve", "-r", "/fixture-project"]
        result = scan(*args, "--format", "json", "--output-file", "/output/results.json")
        assert result.returncode == 1, f"Expected a synthetic finding, got {result.returncode}"
        report = json.loads((output / "results.json").read_text(encoding="utf-8"))
        assert ADVISORY in json.dumps(report), "Synthetic advisory was not detected"

        result = scan(*args, "--all-packages", "--format", "cyclonedx-1-6",
                      "--output-file", "/output/fixture.cdx.json")
        assert result.returncode == 1, f"Expected SBOM with a synthetic finding, got {result.returncode}"
        bom = json.loads((output / "fixture.cdx.json").read_text(encoding="utf-8"))
        assert bom["bomFormat"] == "CycloneDX" and bom["specVersion"] == "1.6"
        assert any(c.get("name") == PACKAGE and c.get("version") == "1.0.0"
                   for c in bom["components"]), "Expected fixture dependency in SBOM"
        # Confirm missing DB is visible, rather than silently declaring a clean scan.
        db.unlink()
        missing = scan(*args)
        # Terminal output can embed ANSI colors and wrap diagnostic text.
        diagnostic = re.sub(r"\x1b\[[0-?]*[ -/]*[@-~]", "", missing.stdout + " " + missing.stderr)
        diagnostic = " ".join(diagnostic.casefold().split())
        assert ("no offline version of the osv database is available" in diagnostic
                or ("could not load db" in diagnostic and "unable to fetch osv database" in diagnostic)), (
            f"Expected missing-database diagnostic, exit {missing.returncode}"
        )
    print("Network-denied scanner smoke test passed.")


if __name__ == "__main__":
    main()
