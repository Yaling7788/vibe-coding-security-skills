---
name: dependency-inventory
description: "Use when asked to describe, register, refresh or export what a software project is made of (its components and every third-party dependency), to produce an SBOM, or after dependency changes when the project has a codebase.json. Produces a codebase.json manifest plus one CycloneDX SBOM per component with OSV-Scanner; no custom code."
---

# Dependency inventory

You can't secure what you can't list. This skill describes one software project in a simple, tool-neutral
way: what it is, which **components** it has (api, web, worker, cli …) and which detected **dependencies** each one pulls
in. The SBOMs are standard CycloneDX, which most inventory and SBOM tools import;
`codebase.json` is this kit's own small manifest that ties them together.

Vocabulary: **codebase** → **components** → **dependencies**.

This skill is instructions only. The dependency lists come from
[OSV-Scanner](https://github.com/google/osv-scanner), Google's open-source scanner. Do not write a generator
script or add a package for this. Changes to the dependencies themselves follow the `dependency-safety` skill.

## 0. Prerequisite

Check that `osv-scanner --version` works. If it is missing, tell the user and point to the
[official install instructions](https://google.github.io/osv-scanner/installation/). Installing it is the
user's decision (it is a new tool), so ask first.

## 1. The manifest: `codebase.json` (committed, at the repository root)

Written once with the user, then kept current when components change.

```json
{
  "schema": "codebase/v1",
  "name": "example-app",
  "title": "Example App",
  "description": "One sentence: what this software does.",
  "components": [
    { "name": "api", "path": "api", "kind": "service", "images": ["example-app-api"] },
    { "name": "web", "path": "web", "kind": "web" },
    { "name": "cli", "path": ".",   "kind": "tool" }
  ]
}
```

| Field | Rule |
|---|---|
| `schema` | Exactly `codebase/v1`. |
| `name` | Lowercase slug `[a-z0-9-]`, stable forever; importing tools key on it. |
| `title`, `description` | Plain text, one line each. |
| `components[].name` | Slug, unique within the codebase. |
| `components[].path` | Relative to the repository root, no absolute paths, traversal or symlink escapes. `.` means the root. |
| `components[].kind` | One of `service`, `web`, `agent`, `tool`, `library`, `mobile`, `other`. |
| `components[].images` | Optional. Container image names (no registry host, no tag) that run this component, so a tool can link code to where it runs. |

Never put in it: private hostnames, IP addresses, credentials, customer names, local disk paths, tenant names or confidential architecture. Confirm the sanitized manifest can be committed; otherwise keep it local and git-ignored.

## 2. Export (generated, never committed)

Output goes to `.codebase/export/` at the repository root. Ensure the output and temporary files are git-ignored and not already tracked: an SBOM reveals exact versions, internal names, and sometimes local paths. Keep exports private, restrict permissions, and never upload without destination and data-scope approval.

Before scanning or writing:
- Resolve the authorized repository root and each candidate directory to its canonical path. Reject absolute paths, traversal, symlink escapes (including intermediate directories), unexpected file types and paths outside that root. Do not traverse symlinks; use explicit reviewed lockfiles if safe traversal cannot be established.
- Validate component names as unique lowercase slugs; never interpolate untrusted names/paths in a shell command. Pass them as literal arguments. Reject a symlinked output directory or output file, and ensure all output paths resolve beneath the verified export directory. Use exclusive creation or an atomic rename of a private temporary file; do not overwrite user data. Do not scan untrusted configurations with privileged credentials.
- Inspect scanner config/ignore rules, since `--all-packages` does not override ignored packages. Note exclusions, unsupported artifacts, unresolved dependencies and database date. An SBOM is not evidence of complete coverage.

For each component, from the repository root:

```sh
osv-scanner scan source --offline --no-resolve --all-packages \
  --format cyclonedx-1 \
  --output-file .codebase/export/COMPONENT.cdx.json \
  -r COMPONENT_PATH
```

- Requires OSV-Scanner V2. Verify the exact version and flags locally; `cyclonedx-1` selects the supported latest 1.x schema. Record the actual specVersion and validate the generated document. Do not claim support for tools or versions you have not verified.
- `--offline --no-resolve` uses the pre-populated local database and disables network features. Prefer an egress-denied sandbox. Refresh the database separately with approved network access via the official offline database process (see vulnerability-check). Never switch to online mode without explicit approval.
- Exit 0 or 1 is a completed scan only if all expected supported artifacts were processed and output is valid. Exit 127 is failure; 128 means no packages found. Check errors, skips and coverage. Use statuses `ok`, `partial`, `failed`, `not_run` with a reason; unsupported/missing lockfiles never mean empty. Never treat old files as current results.
- An explicit reviewed `--lockfile` can be used if recursive discovery missed a supported file; verify it remains inside the authorized root.

Then write `.codebase/export/codebase.json`: a copy of the manifest plus an `export` block and, per component,
its result:

```json
{
  "schema": "codebase/v1",
  "name": "example-app",
  "export": {
    "generated_at": "2026-01-01T00:00:00Z",
    "commit": "<git rev-parse HEAD>",
    "dirty": false,
    "tool": "osv-scanner <version>"
  },
  "components": [
    { "name": "api", "path": "api", "kind": "service", "images": ["example-app-api"],
      "sbom": "api.cdx.json", "status": "ok", "dependencies": 39 },
    { "name": "mobile", "path": "android", "kind": "mobile",
      "status": "not_run", "reason": "no Gradle lockfile" }
  ]
}
```

`dependencies` is the number of `components` entries in that SBOM. Check each count is plausible: a Go or Node
component with 0 dependencies is almost always a failed scan, not a clean one.

## 3. When to refresh

- After any dependency change.
- Before a release or deploy.
- When the user asks ("refresh the inventory").

## 4. Rules for tools that import an export

1. Accept only `schema: codebase/v1`; reject unknown major versions.
2. Key the codebase on `name` and each component on `name`. A new export **replaces** that component's previous
   dependency list; it is a snapshot, not an append.
3. Treat `partial`, `failed`, `not_run` or missing/unknown status as incomplete, never as zero dependencies or clean. Preserve prior results only as explicitly stale snapshots.
4. Read SBOMs as data only with bounded size and schema validation. Never execute, fetch or follow anything from them; reject traversal, symlinks, non-regular files and paths that resolve outside the export folder.
5. Link components to running containers by `images`, by exact image name only.
6. Show `export.commit`, `export.dirty` and `export.generated_at`, so stale exports are visible.

This inventory lists detected dependencies; it does not guarantee a complete dependency graph. Version 1 of this format
maps codebase → component → dependency only.

## 5. Report

```
Codebase: <name> @ <short commit>[ dirty]
Components: <ok>/<total> exported; not run: <name (reason)>, …
Dependencies: <component>: <n>, …
Output: .codebase/export/ (not committed)
```
