---
name: release-notes
description: Turn git history into release notes and CHANGELOG entries that users actually understand — grouped into breaking changes, features and fixes, rewritten in plain language, with upgrade steps. Use this whenever the user is tagging a release, bumping a version, asks "what changed since v1.2", wants a changelog, a GitHub release description, an app-store "What's new" text, or a summary of recent work for their team, even if they don't say "release notes".
---

# Release Notes

Commit messages are written for developers at the moment of change. Release notes are written for **users at the moment of upgrading**. They want three things: *will this break anything for me, what can I do now that I couldn't before, and what got fixed.* This skill turns the first into the second.

## Workflow

### 1. Collect the commits

Run the bundled script from inside the repository:

```bash
python scripts/collect_commits.py              # from the latest tag to HEAD
python scripts/collect_commits.py v1.2.0 v1.3.0
python scripts/collect_commits.py --json       # if you want to process it further
```

It groups Conventional Commits (`feat`, `fix`, `perf`, ...), flags breaking changes (`feat!:` or a `BREAKING CHANGE:` footer), skips merge commits and lists contributors. Commits that don't follow the convention land in **Other** — read those, because they often hide real features and fixes.

If there are no tags, ask the user which commit or date the release starts from rather than dumping the whole history.

### 2. Understand, don't just copy

For anything that is not obvious from its subject, look at the commit (`git show <hash> --stat`, or the linked PR/issue). You need to know what changed **for the user**, which a subject like `refactor: move token logic` doesn't tell you.

### 3. Decide what to leave out

Release notes are not a commit log. Usually drop: internal refactors, test changes, CI tweaks, typo fixes, dependency bumps with no visible effect, and reverted work. Keep a dependency bump if it fixes a security issue or changes the minimum supported version.

### 4. Write the notes

Use this structure (or the project's existing CHANGELOG format, if it has one — check `CHANGELOG.md` first and match it).

```markdown
## v1.4.0 — 2026-03-12

One or two sentences on the theme of this release.

### ⚠️ Breaking changes
- **What changed.** Who is affected and exactly how to upgrade (code before/after if useful).

### ✨ New
- **Feature name** — what you can do now, in user terms. (#123)

### 🛠 Improved
- Faster, clearer or easier things.

### 🐛 Fixed
- The symptom users saw, not the code that changed. (#130)

### 🙌 Thanks
@contributor1, @contributor2
```

Leave out empty sections. Emoji are optional; drop them if the project's style is plain.

### 5. Suggest the version number

If the user hasn't picked one, apply Semantic Versioning to what you found: any breaking change → major (`2.0.0`; for `0.x` projects, minor), any new feature → minor (`1.4.0`), only fixes → patch (`1.3.1`). Say why in one line.

## Rewriting guidance

| Commit | Release note |
|---|---|
| `fix(cart): handle null coupon` | Fixed checkout failing when a coupon code was removed. |
| `feat: add csv exporter to reports` | **Export reports to CSV** — download any report from the new Export button. |
| `perf: memoize search index` | Search results now appear noticeably faster on large projects. |
| `feat!: drop node 16` | **Node 18 or newer is now required.** Node 16 reached end of life; upgrade before installing this version. |

- Describe the **effect**, not the implementation.
- Start fixes with the symptom ("Fixed X when Y").
- Breaking changes always get an upgrade path. A breaking change without migration steps is how projects lose users.
- Don't invent numbers ("40% faster") unless a benchmark in the commits or PRs says so.
- Credit contributors by their handle when the platform supports it.

## Other formats

- **App store "What's new"**: 3–5 short lines, no version numbers or issue links, friendliest tone.
- **Team update / standup**: group by project area instead of by type, and mention what's next if the user tells you.
- **GitHub release**: same as the CHANGELOG entry; GitHub links `#123` and `@handle` automatically.
