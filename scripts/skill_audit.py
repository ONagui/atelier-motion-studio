#!/usr/bin/env python3
"""Static structural audit for the Atelier Motion Studio Skill repository.

Usage from repository root:
    python3 scripts/skill_audit.py

This checks repository structure and basic frontmatter only. It does not test
Claude activation, plan availability, runtime behavior, creative quality,
code execution, or external tool behavior.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "SKILL.md"

REQUIRED_FILES = (
    "references/decision-and-delivery-framework.md",
    "references/free-toolchain.md",
    "references/quality-lab.md",
    "references/production-playbooks.md",
    "references/advanced-craft-standards.md",
    "references/test-suite.md",
    "references/claude-free-workflow.md",
    "templates/creative-brief.md",
    "templates/PROJECT_STATE.md",
    "templates/claude-project-instructions.md",
    "scripts/new_project.py",
    "scripts/project_audit.py",
    "scripts/skill_audit.py",
)


def main() -> int:
    problems: list[str] = []
    if not SKILL.is_file():
        print("SKILL AUDIT: FAILED — SKILL.md not found")
        return 1

    content = SKILL.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        problems.append("SKILL.md must start with YAML frontmatter")
    else:
        parts = content.split("---", 2)
        if len(parts) < 3:
            problems.append("YAML frontmatter closing delimiter is missing")
        else:
            frontmatter = parts[1]
            name = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", frontmatter)
            description = re.search(r"(?m)^description:\s*(.+)$", frontmatter)
            if not name:
                problems.append("name is missing or not lowercase kebab-case")
            elif len(name.group(1)) > 64:
                problems.append("name exceeds 64 characters")
            if not description or not description.group(1).strip():
                problems.append("description is missing or empty")
            elif len(description.group(1).strip()) > 1024:
                problems.append("description exceeds 1024 characters")

    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            problems.append(f"required supporting file missing: {relative}")

    if problems:
        print("SKILL AUDIT: INCOMPLETE")
        for problem in problems:
            print(f"- {problem}")
        return 1

    print("SKILL AUDIT: STRUCTURE OK")
    print("Static checks only; Claude activation and runtime behavior remain untested.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
