#!/usr/bin/env python3
"""Collect commits between two git refs and group them for release notes.

Usage (run inside a git repository):
    python collect_commits.py                  # last tag .. HEAD
    python collect_commits.py v1.2.0 v1.3.0    # between two refs
    python collect_commits.py --json           # machine-readable output

Groups Conventional Commit types (feat, fix, perf, ...) and flags breaking
changes ("!" after the type, or "BREAKING CHANGE:" in the body). Commits that
don't follow the convention land in "Other". Merge commits are skipped.
No dependencies beyond git.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys

GROUPS = [
    ("breaking", "Breaking changes"),
    ("feat", "Features"),
    ("fix", "Bug fixes"),
    ("perf", "Performance"),
    ("refactor", "Refactoring"),
    ("docs", "Documentation"),
    ("test", "Tests"),
    ("build", "Build and dependencies"),
    ("ci", "CI"),
    ("style", "Style"),
    ("chore", "Chores"),
    ("other", "Other"),
]
KNOWN = {key for key, _ in GROUPS} - {"breaking", "other"}
HEADER = re.compile(r"^(?P<type>[a-zA-Z]+)(?:\((?P<scope>[^)]*)\))?(?P<bang>!)?:\s*(?P<subject>.+)$")
SEP_COMMIT = "\x1e"
SEP_FIELD = "\x1f"


def git(*args: str) -> str:
    out = subprocess.run(["git", *args], capture_output=True, text=True)
    if out.returncode != 0:
        raise RuntimeError(out.stderr.strip() or f"git {' '.join(args)} failed")
    return out.stdout


def last_tag() -> str | None:
    try:
        return git("describe", "--tags", "--abbrev=0").strip() or None
    except RuntimeError:
        return None


def collect(from_ref: str | None, to_ref: str) -> list[dict]:
    rng = f"{from_ref}..{to_ref}" if from_ref else to_ref
    fmt = SEP_FIELD.join(["%H", "%h", "%an", "%s", "%b"]) + SEP_COMMIT
    raw = git("log", "--no-merges", f"--format={fmt}", rng)
    commits = []
    for chunk in raw.split(SEP_COMMIT):
        chunk = chunk.strip("\n")
        if not chunk:
            continue
        full, short, author, subject, body = (chunk.split(SEP_FIELD) + [""] * 5)[:5]
        m = HEADER.match(subject)
        ctype = m.group("type").lower() if m else "other"
        if ctype not in KNOWN:
            ctype = "other"
        breaking = bool(m and m.group("bang")) or "BREAKING CHANGE:" in body or "BREAKING-CHANGE:" in body
        refs = sorted(set(re.findall(r"#(\d+)", subject + " " + body)), key=int)
        commits.append({
            "hash": short,
            "full_hash": full,
            "author": author,
            "type": ctype,
            "scope": (m.group("scope") if m else None) or None,
            "subject": m.group("subject") if m else subject,
            "breaking": breaking,
            "issues": refs,
            "body": body.strip(),
        })
    return commits


def to_markdown(commits: list[dict], title: str) -> str:
    lines = [f"# {title}", ""]
    for key, label in GROUPS:
        if key == "breaking":
            items = [c for c in commits if c["breaking"]]
        else:
            items = [c for c in commits if c["type"] == key and not c["breaking"]]
        if not items:
            continue
        lines += [f"## {label}", ""]
        for c in items:
            scope = f"**{c['scope']}:** " if c["scope"] else ""
            extra = [n for n in c["issues"] if f"#{n}" not in c["subject"]]
            issues = " " + " ".join(f"#{n}" for n in extra) if extra else ""
            lines.append(f"- {scope}{c['subject']} ({c['hash']}){issues}")
        lines.append("")
    authors = sorted({c["author"] for c in commits})
    lines += [f"_{len(commits)} commits by {len(authors)} contributor(s): {', '.join(authors)}_", ""]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Group git commits for release notes")
    p.add_argument("from_ref", nargs="?", help="start ref (default: latest tag)")
    p.add_argument("to_ref", nargs="?", default="HEAD", help="end ref (default: HEAD)")
    p.add_argument("--json", action="store_true", help="print JSON")
    args = p.parse_args(argv)

    try:
        git("rev-parse", "--is-inside-work-tree")
        start = args.from_ref or last_tag()
        commits = collect(start, args.to_ref)
    except RuntimeError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps({"from": start, "to": args.to_ref, "commits": commits}, indent=2))
    else:
        title = f"Changes {start}..{args.to_ref}" if start else f"Changes up to {args.to_ref}"
        print(to_markdown(commits, title))
    return 0


if __name__ == "__main__":
    sys.exit(main())
