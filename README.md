# claudeworks

Practical, open-source skills that make Claude better at everyday work: writing READMEs, commit messages and pull requests, reviewing UI, filing bugs, writing release notes, revising for exams and turning meetings into action items.

[![Validate skills](https://github.com/Aditya-ram-bit/claudeworks/actions/workflows/validate.yml/badge.svg)](https://github.com/Aditya-ram-bit/claudeworks/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

## Why

Claude can already do all of these jobs. What it doesn't know is *your* standard for doing them well: that a bug report is useless if nobody can reproduce it, that a README's install steps must actually run, that light-grey text fails contrast checks. A [skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) is a folder of instructions (and sometimes scripts) that Claude loads only when a task needs it. Each skill here packs one job's checklist, output format and common mistakes, so you get the careful version of the result without writing a long prompt every time.

## The skills

| Skill | Use it when you want to… | Extras |
|---|---|---|
| [`readme-writer`](skills/readme-writer/SKILL.md) | write or fix a README from what the code really does | |
| [`commit-message`](skills/commit-message/SKILL.md) | get a clear Conventional Commit message from your staged diff | |
| [`pr-description`](skills/pr-description/SKILL.md) | write a pull request that reviewers can review in a minute | |
| [`ui-review`](skills/ui-review/SKILL.md) | get prioritised design feedback on a screen, mockup or front-end code | WCAG contrast checker script |
| [`bug-report`](skills/bug-report/SKILL.md) | turn messy notes, logs or complaints into a reproducible issue | |
| [`release-notes`](skills/release-notes/SKILL.md) | turn git history into a changelog people can read | commit-grouping script |
| [`study-sheet`](skills/study-sheet/SKILL.md) | turn lecture notes into a revision sheet, practice questions and flashcards | |
| [`meeting-actions`](skills/meeting-actions/SKILL.md) | get decisions, owners and due dates out of notes or a transcript | |

You don't need to call a skill by name. Ask normally ("write a commit message for this", "review my landing page") and Claude picks the right one.

## Install

### Claude Code: all skills as a plugin

In Claude Code, run:

```text
/plugin install claudeworks --marketplace Aditya-ram-bit/claudeworks
```

On older versions of Claude Code, add the marketplace first, then install:

```text
/plugin marketplace add Aditya-ram-bit/claudeworks
/plugin install claudeworks@claudeworks
```

Skills from the plugin are namespaced, so you can also call one directly, for example `/claudeworks:ui-review`.

### Claude Code: one skill only

Copy the skill's folder into your personal skills folder (or into `.claude/skills/` inside a project to share it with your team):

```bash
git clone https://github.com/Aditya-ram-bit/claudeworks.git
mkdir -p ~/.claude/skills
cp -r claudeworks/skills/commit-message ~/.claude/skills/
```

### Claude apps (claude.ai, desktop, mobile)

Download a skill's zip from the [latest release](https://github.com/Aditya-ram-bit/claudeworks/releases/latest), or build them yourself with `python tools/package_skills.py` (they land in `dist/`), then upload the zip where you add skills in Claude. Custom skills need code execution to be turned on; [Anthropic's guide](https://support.claude.com/en/articles/12512180) shows where both settings are for your plan.

## Examples

```text
> write a commit message for what I've staged

fix(header): stop crash when a user has no avatar

New accounts have no profile object until they finish onboarding,
so reading profile.avatar threw and blanked the whole page. Fall
back to the initials badge instead.
```

```text
> review this login screen [screenshot]

## Must fix
1. Login button contrast — white on #60a5fa is 2.54:1, below the 4.5:1
   AA minimum. Use #2563eb (5.17:1).
...
```

The bundled scripts also work on their own:

```bash
python skills/ui-review/scripts/contrast.py "#94a3b8" "#ffffff" --suggest
python skills/release-notes/scripts/collect_commits.py v1.0.0 HEAD
```

## Repository layout

```text
.claude-plugin/
  marketplace.json     # lets Claude Code install this repo as a plugin marketplace
  plugin.json          # plugin name, version and metadata
skills/
  <skill-name>/
    SKILL.md           # instructions Claude reads when the skill is used
    scripts/           # optional helper scripts
tools/
  validate_skills.py   # checks every skill (also runs in CI)
  package_skills.py    # builds one zip per skill
tests/                 # tests for the bundled scripts
docs/index.html        # project website (GitHub Pages)
```

## Contributing

New skills, fixes and ideas are very welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) for how a good skill is written and how to test it, or [open a skill request](https://github.com/Aditya-ram-bit/claudeworks/issues/new?template=skill-request.yml) if you have an idea but not the time to build it.

## License

[MIT](LICENSE)
