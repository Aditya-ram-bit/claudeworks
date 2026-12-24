---
name: pr-description
description: Write a pull request title and description from the branch's real changes — summary, why, what changed, how to test, screenshots and risks — so reviewers can review quickly. Use this whenever the user is opening a PR or merge request, asks "write my PR description", "summarize my changes for review", wants a better PR body, or is about to run gh pr create, even if they just say "make the PR".
---

# PR Description

Reviewers are busy. A good PR description lets them understand the change in one minute and know exactly where to look closely. A vague one ("fixed stuff") makes them reverse-engineer your intent from the diff, which is slow and is how bugs slip through.

## Workflow

1. **Find the base branch.** Usually `main` or `master`; check `git remote show origin` or ask if unsure.
2. **Collect the changes**:
   - `git log --oneline <base>..HEAD` — the commits on this branch.
   - `git diff --stat <base>...HEAD` — which files changed and how much.
   - `git diff <base>...HEAD` — the actual changes (read the important files in full when the diff is large).
3. **Look for a template.** If the repo has `.github/pull_request_template.md` (or `PULL_REQUEST_TEMPLATE/`), fill that in instead of using the structure below — the team chose it for a reason.
4. **Look for linked context**: issue numbers in branch names or commits (`fix/123-login`), TODOs the branch resolves.
5. **Write the title and body** (formats below).
6. **Flag what you could not verify.** If you could not run the tests or see the UI, say so in "How to test" instead of claiming it was tested.

## Title

- Under ~70 characters, imperative, specific: `Add CSV export to the reports page`.
- Follow the repo's convention if PR titles use Conventional Commits (`feat(reports): add CSV export`) or ticket prefixes.

## Body

```markdown
## Summary

One or two sentences: what this PR does and the problem it solves.

Closes #123  <!-- if there is an issue -->

## Changes

- Grouped by area, one bullet per meaningful change.
- Mention new files, removed code, new dependencies and migrations.

## How to test

1. Step-by-step instructions a reviewer can follow.
2. Include commands, test accounts or sample data needed.
3. State the expected result for each step.

## Screenshots

<!-- Before / after for any UI change. Delete this section if there is no UI. -->

## Risks and notes

- What could break, anything deployed separately, feature flags, follow-ups left for later.
- Places where you want the reviewer's eyes most.
```

Drop sections that would be empty instead of writing "N/A" everywhere.

## Writing guidance

- **Explain the why, not just the what.** "Switch from polling to webhooks" says what; "because polling hit the API rate limit at ~200 users" is what makes a reviewer agree.
- **Point to the tricky part.** "The interesting change is in `sync/merge.ts`; the rest is renames." This saves reviewers the most time.
- **Size honesty.** If the PR is large (roughly 400+ changed lines across unrelated areas), suggest how it could be split. Big PRs get skimmed instead of reviewed.
- **Don't oversell.** No "massive improvement" or "fully tested" unless the evidence is in the diff.

## Example

**Branch:** 3 commits that add a dark-mode toggle, store the choice in `localStorage`, and update 12 CSS files to use variables.

```markdown
Add dark mode toggle to settings

## Summary

Adds a light/dark theme switch in Settings → Appearance. The choice is saved per browser and applied before first paint, so there's no flash of the wrong theme.

Closes #58

## Changes

- New `ThemeToggle` component and `useTheme` hook
- Theme stored in `localStorage` under `theme`; defaults to the OS setting
- Replaced hard-coded colours in 12 stylesheets with CSS variables (`--bg`, `--text`, `--accent`)
- Inline script in `index.html` sets the theme class before the app loads

## How to test

1. `npm run dev` and open Settings → Appearance.
2. Toggle to Dark — every page should switch with no white flashes.
3. Reload — dark mode should persist.
4. Clear site data with your OS set to dark — the app should start dark.

## Risks and notes

- Colour changes touch many files; the visual diff matters more than the code diff. Please check the charts page — chart colours still come from the old palette (follow-up: #61).
```
