#!/usr/bin/env python3
"""Create an Atelier Motion Studio project scaffold without overwriting files.

Usage:
    python3 scripts/new_project.py "My Product Film"
    python3 scripts/new_project.py "Bike Scroll Site" --parent ./projects
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "atelier-project"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="Human-readable project name")
    parser.add_argument("--parent", type=Path, default=Path.cwd(),
                        help="Parent directory for the new project")
    args = parser.parse_args()

    root = args.parent.expanduser().resolve() / slugify(args.name)
    if root.exists():
        print(f"Refusing to overwrite existing path: {root}")
        return 2

    directories = (
        "brief", "assets/originals", "assets/working",
        "production", "output", "qa",
    )
    for directory in directories:
        (root / directory).mkdir(parents=True, exist_ok=True)

    repo_root = Path(__file__).resolve().parent.parent
    brief_template = repo_root / "templates" / "creative-brief.md"
    state_template = repo_root / "templates" / "PROJECT_STATE.md"

    if brief_template.is_file():
        brief_text = brief_template.read_text(encoding="utf-8")
    else:
        brief_text = "# Creative Brief\n\n- Project: " + args.name + "\n"

    if state_template.is_file():
        state_text = state_template.read_text(encoding="utf-8")
    else:
        state_text = "# Project State\n\n## Exact next action\n- Define the brief.\n"

    (root / "brief" / "creative-brief.md").write_text(
        brief_text.replace("## Project identity", "## Project identity\n- Working title: " + args.name, 1),
        encoding="utf-8",
    )
    (root / "PROJECT_STATE.md").write_text(state_text, encoding="utf-8")
    starter_files = {
        "production/storyboard.md": "# Storyboard\n\n| Scene | Purpose | Visual | Notes |\n|---|---|---|---|\n",
        "production/shot-list.md": "# Shot List\n\n| # | Time | Purpose | Framing | Camera | Action | Light | Transition | Sound |\n|---|---|---|---|---|---|---|---|---|\n",
        "production/edit-notes.md": "# Edit Notes\n\n- Structure:\n- Pacing:\n- Typography:\n- Sound:\n- Export:\n",
        "qa/quality-report.md": "# Quality Report\n\n- Status: UNVERIFIED\n- Checks performed: none\n- Known issues: not yet assessed\n",
    }
    for relative, content in starter_files.items():
        (root / relative).write_text(content, encoding="utf-8")

    print(f"Created project scaffold: {root}")
    print("Original asset folder is empty; copy source media there without modifying it.")
    print("No renders or QA checks have been performed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
