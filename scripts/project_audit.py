#!/usr/bin/env python3
"""Static structural audit for an Atelier Motion Studio project.

Checks structure and required planning fields only. It does not assess creative
quality, render correctness, runtime behavior, accessibility, or licensing.
"""
from __future__ import annotations

import argparse
from pathlib import Path

MODALITY_FILES = {
    "PRODUCT_FILM": ("production/storyboard.md", "production/shot-list.md"),
    "SCROLL_WEB": ("production/story-map.md", "production/technical-plan.md"),
    "VIDEO_EDIT": ("production/beat-map.md", "production/edit-notes.md"),
    "MOTION_GRAPHICS": ("production/motion-spec.md", "production/style-frame.md"),
    "SOUND": ("production/track-map.md", "production/mix-notes.md"),
    "GRAPHIC_ASSET": ("production/asset-register.md", "production/style-spec.md"),
    "HYBRID": ("production/deliverable-map.md",),
}
COMMON_DIRS = ("brief", "assets/originals", "assets/working", "production", "output", "qa")
COMMON_FILES = ("PROJECT_STATE.md", "brief/creative-brief.md", "qa/quality-report.md")

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", nargs="?", type=Path, default=Path.cwd())
    root = parser.parse_args().project.expanduser().resolve()
    if not root.is_dir():
        print(f"PROJECT AUDIT: INVALID — folder not found: {root}")
        return 2

    state_path = root / "PROJECT_STATE.md"
    problems: list[str] = []
    for item in COMMON_DIRS:
        if not (root / item).is_dir():
            problems.append(f"missing directory: {item}")
    for item in COMMON_FILES:
        path = root / item
        if not path.is_file() or path.stat().st_size == 0:
            problems.append(f"missing/empty file: {item}")

    if state_path.is_file():
        state = state_path.read_text(encoding="utf-8")
        modality = None
        for line in state.splitlines():
            if line.startswith("- Primary modality:"):
                modality = line.split(":", 1)[1].strip().upper()
                break
        if modality not in MODALITY_FILES:
            problems.append("PROJECT_STATE.md must declare a supported Primary modality")
        else:
            for item in MODALITY_FILES[modality]:
                path = root / item
                if not path.is_file() or path.stat().st_size == 0:
                    problems.append(f"missing/empty modality file for {modality}: {item}")
        if "## Acceptance criteria and traceability" not in state:
            problems.append("PROJECT_STATE.md missing acceptance/traceability section")
        if "| ID | Requirement | Priority | Observable pass condition | Evidence method | Status |" not in state:
            problems.append("PROJECT_STATE.md missing required acceptance table schema")
        acceptance_lines = state.split("## Acceptance criteria and traceability", 1)[-1].split("## ", 1)[0].splitlines()
        populated_criteria = [
            line for line in acceptance_lines
            if line.startswith("| A") and line.count("|") >= 7
            and len(line.strip("|").split("|")) >= 4\n            and line.strip("|").split("|")[1].strip()\n            and line.strip("|").split("|")[3].strip()
        ]
        if not populated_criteria:
            problems.append("PROJECT_STATE.md has no populated acceptance criterion row")
        if "## Delivery manifest" not in state:
            problems.append("PROJECT_STATE.md missing delivery manifest section")

    if problems:
        print("PROJECT AUDIT: INCOMPLETE")
        for problem in problems:
            print(f"- {problem}")
        return 1
    print("PROJECT AUDIT: STRUCTURE OK")
    print("Static structure/schema checks only; no creative, runtime, export, accessibility, or rights validation.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
