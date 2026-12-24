---
name: readme-writer
description: Write or rewrite a project README from what the code actually does — install steps that work, a real usage example, and an honest feature list. Use this whenever the user asks for a README, says their README is empty, outdated or "bad", wants to make a repo look professional before sharing it, or asks how to document a project for GitHub, even if they never say the word README.
---

# README Writer

A README is the first thing a visitor reads, and most visitors decide in about ten seconds whether to keep reading. Its job is to answer four questions fast: **what is this, why would I want it, how do I start, and where do I go next.** Everything in this skill serves those four questions.

## Workflow

### 1. Read the project before writing a word

Never write a README from the project name alone. Invented install commands and imaginary features are worse than no README, because people try them and lose trust when they fail.

Look at, in this order:

1. The existing README, if any — keep anything accurate and specific.
2. Package manifests: `package.json`, `pyproject.toml`, `requirements.txt`, `Cargo.toml`, `go.mod`, `pom.xml`, `Gemfile`, `composer.json`. They give the name, scripts, dependencies and runtime version.
3. Entry points: `main.*`, `index.*`, `app.*`, `src/`, `bin/`, `cmd/`.
4. Config and run files: `Dockerfile`, `docker-compose.yml`, `Makefile`, `.env.example`, CI workflows. CI files show the exact commands the project really runs.
5. Tests and examples folders — the best source for a usage snippet that actually works.
6. `LICENSE`.

Write down for yourself: language and version, how to install, how to run, how to test, required environment variables, and the two or three things the project does best.

### 2. Ask only what the code cannot tell you

If something essential is unknowable from the files (the live demo URL, who the project is for, a screenshot), ask one short question or leave a clearly marked placeholder like `<!-- TODO: add screenshot -->`. Do not invent it.

### 3. Write it using the structure below

Adapt the sections to the project — a tiny script does not need a Roadmap — but keep this order, because it matches the order visitors' questions come in.

```markdown
# Project Name

One sentence: what it is and who it is for.

[optional: badges — only ones that are true, e.g. license, CI status]

[optional: screenshot or GIF — UI projects should almost always have one]

## Why

2–4 sentences on the problem it solves. Concrete beats clever.

## Features

- 3–6 bullets, each a capability the code really has.

## Quick start

Exact copy-pasteable commands, from clone to first result.

## Usage

The most common real use, with a code block and its expected output.

## Configuration

Table of environment variables or options (name, default, what it does). Skip if none.

## Development

How to run tests, lint and build locally.

## Contributing

One or two lines, or a link to CONTRIBUTING.md.

## License

Name the license and link the file.
```

### 4. Check it like a newcomer

Before handing it over, re-read the Quick start as someone who has never seen the repo:

- Could they run every command in order on a fresh machine? Are prerequisites (Node 20, Python 3.11, a database) stated before the first command that needs them?
- Does every file, script and flag you mention exist in the repo?
- Is there any sentence that is marketing rather than information? Cut it.

## Style rules and why they matter

- **Lead with the one-liner.** If someone reads only the first line they should know what the project is.
- **Commands in code blocks, one per line**, with the shell prompt left out so they copy cleanly.
- **Show output** next to the usage example. Seeing the result is what convinces people it works.
- **Short paragraphs, plain words.** Many readers are skimming in a second language.
- **No fake badges, stats or testimonials.** A "downloads: 10k" badge on a new repo is easy to check and costs credibility.
- **Relative links** for files in the repo (`[CONTRIBUTING](CONTRIBUTING.md)`) so they work on forks too.

## Example

**Input:** a Flask app with `app.py`, `requirements.txt`, a `templates/` folder, and `.env.example` listing `DATABASE_URL` and `SECRET_KEY`.

**Output (excerpt):**

````markdown
# Shelfie

A small web app for tracking the books your reading group has finished, with ratings and notes.

## Quick start

```bash
git clone https://github.com/you/shelfie.git
cd shelfie
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then set DATABASE_URL and SECRET_KEY
flask --app app run
```

Open http://127.0.0.1:5000.

## Configuration

| Variable | Required | What it does |
|---|---|---|
| `DATABASE_URL` | yes | Postgres or SQLite URL, e.g. `sqlite:///shelfie.db` |
| `SECRET_KEY` | yes | Signs session cookies; use a long random string |
````
