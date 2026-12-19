---
name: dependency-inventory
description: Use when asked to describe, register, refresh or export what a software project is made of (its components and every third-party dependency), to produce an SBOM, or after dependency changes when the project has a codebase.json. Produces a codebase.json manifest plus one CycloneDX SBOM per component with OSV-Scanner; no custom code.
---

# Dependency inventory

You can't secure what you can't list. This skill describes one software project in a simple, tool-neutral
way: what it is, which **components** it has (api, web, worker, cli …) and which **dependencies** each one pulls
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
| `components[].path` | Relative to the repository root, no `..`. `.` means the root. |
| `components[].kind` | One of `service`, `web`, `agent`, `tool`, `library`, `mobile`, `other`. |
| `components[].images` | Optional. Container image names (no registry host, no tag) that run this component, so a tool can link code to where it runs. |

Never put in it: hostnames, IP addresses, credentials, customer names or local disk paths.

## 2. Export (generated, never committed)

Output goes to `.codebase/export/` at the repository root. Add `/.codebase/` to `.gitignore` first: an SBOM
reveals exact versions and is private by default.

For each component, from the repository root:

```sh
osv-scanner scan source --offline --all-packages \
  --format cyclonedx-1-6 \
  --output-file .codebase/export/<component>.cdx.json \
  -r <component path>
```

- `--offline` keeps package names on this machine (it turns off all network features; `vulnerability-check` uses
  the narrower `--offline-vulnerabilities`, which only matches vulnerabilities locally). It needs the local vulnerability database: download it
  once with `--download-offline-databases` (the user decides where it is cached, via
  `OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY`). Never switch to online mode without the user's approval.
- Exit code 0 or 1 is success (1 means vulnerabilities were found). Any other code means the component was
  **not run**; record why. If no lockfile was found, retry once with an explicit `--lockfile <file>`.
- Ecosystems without a lockfile (for example Gradle without dependency locking) are **not run**, not empty.

Then write `.codebase/export/codebase.json`: a copy of the manifest plus an `export` block and, per component,
its result:

```json
{
  "schema": "codebase/v1",
  "name": "example-app",
  "export": {
    "generated_at": "2026-12-12T17:00:00Z",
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
3. Treat `status: not_run` as **unknown**, never as zero dependencies or clean.
4. Read SBOMs as data only. Never execute, fetch or follow anything from them; ignore paths that leave the
   export folder.
5. Link components to running containers by `images`, by exact image name only.
6. Show `export.commit`, `export.dirty` and `export.generated_at`, so stale exports are visible.

OSV-Scanner's CycloneDX output lists dependencies but not which one pulls in which. Version 1 of this format
maps codebase → component → dependency only.

## 5. Report

```
Codebase: <name> @ <short commit>[ dirty]
Components: <ok>/<total> exported; not run: <name (reason)>, …
Dependencies: <component>: <n>, …
Output: .codebase/export/ (not committed)
```
