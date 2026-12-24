---
name: commit-message
description: Write clear git commit messages from the actual staged diff, in Conventional Commits style (feat, fix, docs, refactor...) with a short subject and a body that explains why. Use this whenever the user asks for a commit message, says "commit this", "what should I write for this commit", wants to clean up messy commit history, or is about to run git commit — even if they only paste a diff.
---

# Commit Message

A good commit message lets someone six months from now understand **what changed and why** without opening the diff. The diff already shows *how*; the message is for the reasoning that the code can't hold.

## Workflow

1. **Look at what is actually staged.** Run `git diff --staged` (and `git status` to see untracked files). If nothing is staged, look at `git diff` and tell the user that nothing is staged yet rather than describing unstaged work as if it will be committed.
2. **Check the project's own convention.** Run `git log --oneline -15`. If the repo already uses a style (Conventional Commits, ticket prefixes like `ABC-123:`, emoji, plain sentences), follow it. Consistency inside one repo matters more than any rule here.
3. **Decide if this is one commit or several.** If the diff mixes unrelated changes (a bug fix plus a dependency bump plus a renamed file), suggest splitting it and show which files go in which commit. Small, single-purpose commits are easier to review, revert and bisect.
4. **Write the message** using the format below.
5. **Hand it over ready to use**: as a block the user can paste, or as a `git commit -m "..." -m "..."` command. Don't run the commit yourself unless the user asked you to.

## Format

```
<type>(<optional scope>): <subject>

<body: what and why, wrapped at ~72 characters>

<optional footer: BREAKING CHANGE: ..., Closes #123>
```

**Types**

| Type | Use for |
|---|---|
| `feat` | a new capability for users |
| `fix` | a bug fix |
| `docs` | documentation only |
| `style` | formatting, no behaviour change |
| `refactor` | restructuring code with no behaviour change |
| `perf` | a performance improvement |
| `test` | adding or fixing tests |
| `build` | build system, dependencies |
| `ci` | CI configuration |
| `chore` | maintenance that fits nothing else |

**Subject line**

- Imperative mood: "add", "fix", "remove" — it should complete the sentence *"If applied, this commit will …"*.
- 50 characters or fewer when possible, never more than 72. Git tools truncate long subjects.
- No trailing period. Lowercase after the colon unless the project does otherwise.
- Specific: `fix(auth): refresh token before it expires` beats `fix: bug`.

**Body** — include one when the *why* is not obvious from the subject:

- What problem existed and why this approach was chosen.
- Side effects, migration steps, or anything a reviewer should double-check.
- Skip it for trivial changes (typo fixes, version bumps).

**Footer**

- `BREAKING CHANGE: <what breaks and how to migrate>` for anything that breaks users. Also add `!` after the type: `feat!: ...`.
- Issue links: `Closes #42`, `Refs #17`.

## Examples

**Diff:** adds a null check before reading `user.profile.avatar` in `Header.tsx`.

```
fix(header): stop crash when a user has no avatar

New accounts have no profile object until they finish onboarding,
so reading profile.avatar threw and blanked the whole page. Fall
back to the initials badge instead.
```

**Diff:** renames the `--out` CLI flag to `--output` and removes the old one.

```
feat(cli)!: rename --out flag to --output

Matches the naming used by every other command.

BREAKING CHANGE: --out is no longer accepted. Replace it with
--output in scripts and CI jobs.
```

**Diff:** only bumps `eslint` from 8 to 9 in `package.json` and the lockfile.

```
build(deps): upgrade eslint to v9
```

## Things to avoid

- Messages that describe the diff line by line ("changed x to y in file z") — the diff already says that.
- "WIP", "fixes", "update", "misc" as the whole message.
- Claiming behaviour you did not see in the diff, like "adds tests" when no test file changed.
