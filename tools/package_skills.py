#!/usr/bin/env python3
"""Zip each skill into dist/<name>.zip for uploading to Claude apps.

Run from the repository root:
    python tools/package_skills.py            # every skill
    python tools/package_skills.py ui-review  # just one

Each zip holds one folder named after the skill, with SKILL.md and any
scripts/ or references/ inside it. Test folders and caches are left out.
"""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"
SKIP = {"__pycache__", ".DS_Store", "evals"}


def package(folder: Path) -> Path:
    DIST.mkdir(exist_ok=True)
    out = DIST / f"{folder.name}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for path in sorted(folder.rglob("*")):
            if path.is_file() and not SKIP.intersection(path.relative_to(folder).parts):
                z.write(path, Path(folder.name) / path.relative_to(folder))
    return out


def main(names: list[str]) -> int:
    folders = [SKILLS / n for n in names] if names else sorted(p for p in SKILLS.iterdir() if p.is_dir())
    for folder in folders:
        if not (folder / "SKILL.md").is_file():
            print(f"skipping {folder.name}: no SKILL.md", file=sys.stderr)
            continue
        print(f"built {package(folder).relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
