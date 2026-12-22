#!/usr/bin/env python3
"""Check the expected Atelier Motion Studio project structure.

Usage:
    python3 scripts/project_audit.py
    python3 scripts/project_audit.py ./projects/my-project

This checks file/folder presence only. It does not assess creative quality,
render correctness, browser behavior, accessibility, or licensing.
"""
from __future__ import annotations

import argparse
from pathlib import Path

REQUIRED_DIRS = (
    "brief", "assets/originals", "assets/working",
    "production", "output", "qa",
)
REQUIRED_FILES = (
    "PROJECT_STATE.md",
    "brief/creative-brief.md",
    "production/storyboard.md",
    "production/shot-list.md",
    "production/edit-notes.md",
    "qa/quality-report.md",
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", nargs="?", type=Path, default=Path.cwd())
    root = parser.parse_args().project.expanduser().resolve()

    if not root.is_dir():
        print(f"PROJECT STRUCTURE: INVALID — folder not found: {root}")
        return 2

    missing = []
    for item in REQUIRED_DIRS:
        if not (root / item).is_dir():
            missing.append(f"directory: {item}")
    for item in REQUIRED_FILES:
        path = root / item
        if not path.is_file():
            missing.append(f"file: {item}")
        elif path.stat().st_size == 0:
            missing.append(f"empty file: {item}")

    if missing:
        print("PROJECT STRUCTURE: INCOMPLETE")
        for item in missing:
            print(f"- Missing or invalid {item}")
        return 1

    print("PROJECT STRUCTURE: OK")
    print("Note: this checks structure only, not creative or technical quality.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
