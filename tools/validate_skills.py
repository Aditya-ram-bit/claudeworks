#!/usr/bin/env python3
"""Check every skill in skills/ before it is merged.

Run from the repository root:
    python tools/validate_skills.py

Checks:
  * each skills/<name>/ has a SKILL.md with YAML frontmatter
  * frontmatter has `name` and `description`
  * `name` matches the folder, is lowercase-with-hyphens and at most 64 chars
  * `description` is 20-1024 characters and has no angle brackets
  * SKILL.md body is not empty and stays under 500 lines
  * every Python file in a skill's scripts/ compiles
  * the plugin and marketplace manifests are valid JSON with the fields they need

Exits 1 if anything fails. Needs PyYAML (pip install pyyaml).
"""

from __future__ import annotations

import json
import py_compile
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_LINES = 500


def check_skill(folder: Path) -> list[str]:
    errors: list[str] = []
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        return [f"{folder.name}: missing SKILL.md"]

    text = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    if not match:
        return [f"{folder.name}: SKILL.md must start with YAML frontmatter between --- lines"]

    try:
        meta = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError as e:
        return [f"{folder.name}: frontmatter is not valid YAML ({e})"]
    body = match.group(2)

    name = meta.get("name")
    desc = meta.get("description")
    if not name:
        errors.append(f"{folder.name}: frontmatter needs `name`")
    elif name != folder.name:
        errors.append(f"{folder.name}: `name` is {name!r} but the folder is {folder.name!r}")
    elif not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"{folder.name}: `name` must be lowercase-with-hyphens, at most 64 characters")

    if not desc or not isinstance(desc, str):
        errors.append(f"{folder.name}: frontmatter needs a `description`")
    else:
        if not 20 <= len(desc) <= 1024:
            errors.append(f"{folder.name}: `description` is {len(desc)} characters; keep it between 20 and 1024")
        if "<" in desc or ">" in desc:
            errors.append(f"{folder.name}: `description` can't contain < or >")

    if not body.strip():
        errors.append(f"{folder.name}: SKILL.md has no instructions after the frontmatter")
    lines = text.count("\n") + 1
    if lines > MAX_LINES:
        errors.append(f"{folder.name}: SKILL.md is {lines} lines; move detail into references/ to stay under {MAX_LINES}")

    for script in sorted((folder / "scripts").glob("*.py")) if (folder / "scripts").is_dir() else []:
        try:
            py_compile.compile(str(script), doraise=True)
        except py_compile.PyCompileError as e:
            errors.append(f"{folder.name}: {script.name} does not compile: {e.msg}")
    return errors


def check_manifests() -> list[str]:
    errors: list[str] = []
    plugin_path = ROOT / ".claude-plugin" / "plugin.json"
    market_path = ROOT / ".claude-plugin" / "marketplace.json"
    try:
        plugin = json.loads(plugin_path.read_text(encoding="utf-8"))
        market = json.loads(market_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        return [f"manifest: {e}"]

    if not plugin.get("name"):
        errors.append("plugin.json: needs `name`")
    for field in ("name", "owner", "plugins"):
        if field not in market:
            errors.append(f"marketplace.json: needs `{field}`")
    names = [p.get("name") for p in market.get("plugins", [])]
    if plugin.get("name") not in names:
        errors.append("marketplace.json: plugin entry name must match plugin.json `name`")
    for entry in market.get("plugins", []):
        src = entry.get("source")
        if isinstance(src, str) and ".." in src:
            errors.append(f"marketplace.json: source {src!r} must not contain '..'")
    return errors


def main() -> int:
    folders = sorted(p for p in SKILLS.iterdir() if p.is_dir()) if SKILLS.is_dir() else []
    if not folders:
        print("No skills found in skills/")
        return 1

    errors: list[str] = []
    for folder in folders:
        problems = check_skill(folder)
        errors += problems
        print(f"{'FAIL' if problems else ' ok '}  {folder.name}")
    errors += check_manifests()

    if errors:
        print("\nProblems found:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"\nAll {len(folders)} skills and both manifests look good.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
