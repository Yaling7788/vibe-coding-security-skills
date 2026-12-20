---
name: dependency-inventory
description: "Use to list what a project is made of: its components and detected third-party dependencies, as CycloneDX SBOMs. Also use to refresh the list after dependency changes. Uses OSV-Scanner offline; no custom code."
---

# Dependency inventory

You can't secure what you can't list. This skill produces one **SBOM** (software bill of materials, in the
standard CycloneDX format) per component of a project: an api, a web front end, a worker, a CLI. Most SBOM and
inventory tools import CycloneDX.

The lists come from [OSV-Scanner](https://github.com/google/osv-scanner). Don't write a generator script or add
a package for this. Changes to the dependencies themselves follow the `dependency-safety` skill.

## 1. Before you start

- Run `osv-scanner --version` (examples target v2.7.1; verify version and flags). If it's missing, link the
  [install guide](https://google.github.io/osv-scanner/installation/) and ask before installing.
- The export runs offline. If the offline database isn't there yet, get it first: see "Get the offline
  database" in the `vulnerability-check` skill (it needs network, so ask).
- Decide the components with the user: a name (lowercase, letters, digits and dashes) and a folder for each.
  Most single-app repos have one component, `.`.
- Add `.codebase/` to `.gitignore` with approval. An SBOM shows exact versions and internal package names:
  keep it private. Verify every output parent and target is inside the authorized repo, not a symlink,
  untracked and git-ignored (including the summary). Do not overwrite existing output without approval.
  Create missing directories with private permissions only after checking their parents. Stop or use an
  approved private temporary directory if containment cannot be verified.

## 2. Export

For each component, from the repository root, after checking the input and output paths as described above.
Set `component` to the approved name and `component_dir` to its verified canonical path; the example
uses quoted variables, not shell redirection placeholders. Deny network access during scanning.

```sh
osv-scanner scan source --offline --no-resolve --all-packages \
  --format cyclonedx-1-6 \
  --output-file ".codebase/export/${component}.cdx.json" \
  -r "$component_dir"
```

- Exit code **0 or 1** permits validation of the export (1 may mean vulnerable packages); **127** is an error,
  **128** means no packages were found. Other unexpected codes are failures. Verify output is new, valid
  JSON, with the expected CycloneDX format/version and a components array. Check actual detected package
  coverage against lockfiles; if skipped, unsupported or ignored packages exist, report **partial**.
- Check the output for `no offline version of the OSV database is available`: that export **failed**, even if
  a file was written.
- A component with no lockfile or unexpectedly zero dependencies is **not run** or **failed**, never "empty".
  Use `cyclonedx-1-6` with v2.7.1. Newer versions can change supported output formats; consult the
  [output docs](https://google.github.io/osv-scanner/output/) and validate the actual schema before use.
  Do not silently substitute a format if an importer requires an exact version.
- Paths: resolve each component folder to its canonical path and stay inside the repository. Skip symlink
  escapes and anything outside that root. Pass names and paths as plain arguments, never pasted into a shell
  string.
- `--all-packages` still respects the project's OSV-Scanner ignore rules. Say if any apply.

## 3. Optional: a summary file

If the user wants one file that ties the SBOMs together (for example for an inventory tool), write
`.codebase/export/codebase.json`. This is this kit's own simple format, not a standard. Use only relative paths, confirm the importer accepts this schema, and preserve the existing manifest rather than silently migrating it:

```json
{
  "schema": "codebase/v1",
  "name": "example-app",
  "export": { "generated_at": "2026-01-01T00:00:00Z", "commit": "<git rev-parse HEAD>", "dirty": false,
              "tool": "osv-scanner <version>" },
  "components": [
    { "name": "api", "path": "api", "sbom": "api.cdx.json", "status": "ok", "dependencies": 39 },
    { "name": "mobile", "path": "android", "status": "not_run", "reason": "no Gradle lockfile" }
  ]
}
```

`status` is `ok`, `partial`, `failed` or `not_run`, with a `reason` when not `ok`. `dependencies` is the number
of `components` entries in that SBOM.

## 4. When to refresh

After any dependency change, before a release, or when the user asks.

## 5. Report

```
Inventory: <project> @ <short commit>[ dirty], osv-scanner <version>, database <date>
Components: <ok>/<total> exported; not run or failed: <name (reason)>, … | none
Dependencies: <component>: <n>, …
Output: .codebase/export/ (git-ignored)
```

An SBOM lists the dependencies the scanner detected. It doesn't prove the list is complete. Keep raw artifacts private; redact package names, versions and paths in shared summaries unless the user approves disclosure.
