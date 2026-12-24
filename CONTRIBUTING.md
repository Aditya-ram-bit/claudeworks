# Contributing to claudeworks

Thanks for helping. This project is a collection of skills that help with everyday work, and it gets better with every person who adds a skill they wish existed or fixes one that gave them a bad result.

## Ways to help

- **Report a bad result.** If a skill gave you a wrong or unhelpful answer, [open a skill problem](https://github.com/Aditya-ram-bit/claudeworks/issues/new?template=skill-bug.yml) with what you asked and what you got. These reports are the most useful way to improve the existing skills.
- **Suggest a skill.** [Open a skill request](https://github.com/Aditya-ram-bit/claudeworks/issues/new?template=skill-request.yml) describing the job.
- **Improve a skill.** Sharper instructions, better examples, a missing edge case.
- **Add a new skill.** See below.

## What makes a good skill here

A skill belongs in this repo if it:

1. **Does one job that many people repeat** — something you'd otherwise explain to Claude from scratch every time.
2. **Adds real know-how.** The skill should hold the checklist, format and common mistakes an expert would know, not just "write a good X".
3. **Works without setup.** No API keys, accounts or paid services. Scripts use only the Python standard library unless there's a strong reason.
4. **Is honest.** It tells Claude to work from the user's actual material and never to invent facts, numbers or results.

## Adding a skill

1. Fork the repo and create a branch: `git checkout -b skill/<name>`.
2. Create `skills/<name>/SKILL.md`. The name is lowercase with hyphens and matches the folder.
3. Start the file with frontmatter:

   ```markdown
   ---
   name: your-skill-name
   description: What it does, then when to use it. Name the phrases and situations that should trigger it, including ones where the user doesn't say the skill's name.
   ---
   ```

   The description is how Claude decides whether to load the skill, so it matters more than any other line. Be specific about triggers; vague descriptions mean the skill never gets used.

4. Write the instructions. Patterns that work well in this repo:
   - **Open with why** the job matters, in two or three sentences, so Claude understands the goal and not just the rules.
   - **A numbered workflow** for the steps that have an order.
   - **An output template** in a code block.
   - **One real example** of input and output.
   - **Reasons, not shouting.** Explain why a rule exists instead of writing MUST in capitals; Claude follows reasons better and handles edge cases more sensibly.
   - Keep `SKILL.md` under 500 lines. Put long reference material in `references/` and say in `SKILL.md` when to read it.

5. If the skill needs deterministic work (calculations, parsing, file handling), put a script in `scripts/`, document how to call it in `SKILL.md`, and add tests to `tests/`.
6. Add the skill to the table in `README.md`, the list in `.claude-plugin/marketplace.json`, the dropdown in `.github/ISSUE_TEMPLATE/skill-bug.yml` and the skills list in `docs/index.html`.

## Testing

Run these from the repository root before opening a pull request:

```bash
pip install pyyaml
python tools/validate_skills.py
python -m unittest discover -s tests -v
```

Then try the skill for real. With Claude Code you can load the repo as a plugin straight from your clone:

```bash
claude --plugin-dir .
```

Ask for the task the way a real user would — casually, without naming the skill — and check that the skill is picked up and the result follows it. Mention in your pull request which prompts you tried.

## Pull requests

- One skill or one fix per pull request.
- Describe what changed, why, and the prompts you tested with.
- CI runs the validator and tests on every pull request; please make sure it's green.

## Code of conduct

Be kind and constructive. Critique the work, not the person. Maintainers may remove comments or contributions that are hostile or off-topic.
