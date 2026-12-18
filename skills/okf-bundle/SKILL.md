---
name: okf-bundle
description: Use when making a folder of markdown an OKF (Open Knowledge Format) bundle, checking whether a folder conforms to OKF, adding, renaming or indexing a document in one, or when an index.md carries okf_version.
---

# OKF bundle

[OKF v0.2](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md) makes a folder of markdown readable without guessing: each document says what it is in front matter, and each folder can list its documents. Any folder tree of markdown can be a bundle, including a subfolder of a repository. The rules below are the spec. A project may add stricter rules (for example `docs-levels`); those win inside that project.

## Rules

| Item | Rule |
| --- | --- |
| Concept document | Every `.md` except `index.md` and `log.md`. Front matter with a non-empty `type` is required. Always also write `title` and a one-sentence `description`. Other keys are allowed: keep unknown keys when you edit. |
| `type` | Short and descriptive, reused across the bundle: `Reference`, `Guide`, `Standard`, `Decision`, `Glossary`. There is no fixed list. |
| Reserved names | `index.md` and `log.md` are never concept documents. A concept file with one of those names (`log.md` holding logging conventions) is renamed, for example to `logging.md`, and links to it are updated. |
| `index.md` | Optional in any folder. No front matter, except the bundle root's, which holds only `okf_version: "0.2"`. Body: headed sections of `* [Title](relative-path) - description` lines, the description copied from the document's front matter. Link a subfolder as `name/`. |
| `log.md` | Optional. Headings are dates `## YYYY-MM-DD`, newest first. |
| Concept ID | The path without `.md`. Renaming a file changes its ID: update every link to it. |

**Conformance** is only this: every concept document has front matter with a non-empty `type`, and `index.md` and `log.md` follow their format. Missing `title` or `description`, unknown types, extra keys, broken links and missing `index.md` files are not violations. Report them as recommendations.

## Making a folder a bundle

1. **Draw the boundary.** List every `.md`. Leave out a file that something else owns or rewrites: generated files, vendored or installed content, agent instruction files (`AGENTS.md`, `CLAUDE.md`), and pages a site generator reads. Move it out of the bundle if you may; otherwise leave it as it is and pass it to the checker with `--exclude`. Never add front matter to a generated file: the next run removes it. Do not list left-out files in an index.
2. **Rename** concept documents that use a reserved name, and update links.
3. **Add front matter** to each concept document: `type`, `title`, `description`. Keep existing keys.
4. **Write the indexes.** A root `index.md` with `okf_version: "0.2"`, and an `index.md` in each folder that holds documents. Remove front matter from any other `index.md`.
5. **Run the checker** from this skill's folder: `python3 scripts/check_okf.py <bundle-root> [--exclude <glob> ...] [--keys type,title,description]`. Fix every error and read every warning.
6. **Report** what is in the bundle, what you left out and why, and the checker's last line.

## Checking a bundle

Run the checker, with `--keys` and `--exclude` if the project sets them. Then read the files: the script checks structure, not whether a `type` or `description` is right. Report spec violations apart from recommendations and project rules, and name the rule behind each finding. Change nothing unless asked.

## Not a bundle

A folder with no `okf_version` in a root `index.md` and no project rule that adopts OKF is not a bundle. Adding a file there needs no front matter and no `index.md`; follow the folder's existing files.
