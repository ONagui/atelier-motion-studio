#!/usr/bin/env python3
"""Basic structural audit for an Atelier Motion Studio project.

Run from the project root:
    python3 scripts/project_audit.py

This checks expected folders and continuity files only. It does not validate
creative quality, render correctness, browser behavior, or licensing.
"""
from pathlib import Path

ROOT = Path.cwd()
REQUIRED_DIRS = (
    "brief",
    "assets/originals",
    "assets/working",
    "production",
    "output",
    "qa",
)
REQUIRED_FILES = (
    "PROJECT_STATE.md",
    "brief/creative-brief.md",
)


def main() -> int:
    missing = []
    for item in REQUIRED_DIRS:
        if not (ROOT / item).is_dir():
            missing.append(f"directory: {item}")
    for item in REQUIRED_FILES:
        if not (ROOT / item).is_file():
            missing.append(f"file: {item}")

    if missing:
        print("PROJECT STRUCTURE: INCOMPLETE")
        for item in missing:
            print(f"- Missing {item}")
        return 1

    print("PROJECT STRUCTURE: OK")
    print("Note: this checks structure only, not creative or technical quality.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
