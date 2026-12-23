#!/usr/bin/env python3
"""Static structural audit for the two independently packaged Atelier Skills."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = [
    "SKILL.md", "README.md", "LICENSE", "CHANGELOG.md",
    "references/decision-and-delivery-framework.md", "references/free-toolchain.md",
    "references/quality-lab.md", "references/shared-production.md",
    "references/advanced-craft-standards.md", "references/claude-free-workflow.md",
    "references/test-suite.md", "software-engineering/references/test-suite.md","software-engineering/references/claude-free-workflow.md",
    "templates/PROJECT_STATE.md", "templates/RESUME_CHECKPOINT.md",
    "templates/creative-brief.md", "templates/claude-project-instructions.md",
    "scripts/new_project.py", "scripts/project_audit.py", "scripts/package_skills.py",
    "scripts/skill_audit.py", "tests/test_scaffolding.py",
]

def main() -> int:
    errors = []
    for relative in REQUIRED:
        if not (ROOT / relative).is_file():
            errors.append(f"missing required file: {relative}")

    skill_path = ROOT / "SKILL.md"
    skill = skill_path.read_text(encoding="utf-8") if skill_path.exists() else ""
    for phrase in ("QUICK", "STANDARD", "DEEP", "RESUME_CHECKPOINT.md",
                   "SCROLL_WEB vs software", "Português e English"):
        if phrase.casefold() not in skill.casefold():
            errors.append(f"creative core missing: {phrase}")
    if "SOFTWARE_PRODUCT" in skill:
        errors.append("creative Skill must not activate SOFTWARE_PRODUCT")

    for modality in ("product-film", "scroll-web", "video-edit",
                     "motion-graphics", "sound", "graphic-assets"):
        for relative in (f"references/playbooks/{modality}.md",
                         f"references/qa/{modality}.md"):
            if not (ROOT / relative).is_file():
                errors.append(f"missing modality file: {relative}")

    software_files = (
        "software-engineering/SKILL.md",
        "software-engineering/references/test-suite.md",
        "software-engineering/references/claude-free-workflow.md",
        "software-engineering/references/software-engineering-playbook.md",
        "software-engineering/references/software-quality.md",
        "software-engineering/references/decision-and-delivery-framework.md",
        "software-engineering/templates/PROJECT_STATE.md",
        "software-engineering/templates/RESUME_CHECKPOINT.md",
    )
    for relative in software_files:
        if not (ROOT / relative).is_file():
            errors.append(f"missing independent software Skill file: {relative}")

    for suite, expected in (
        (ROOT / "references/test-suite.md", 24),
        (ROOT / "software-engineering/references/test-suite.md", 4),
    ):
        if suite.is_file():
            numbers = [int(n) for n in re.findall(
                r"(?m)^## Test (\d+) —", suite.read_text(encoding="utf-8")
            )]
            if numbers != list(range(1, expected + 1)):
                errors.append(
                    f"scenario numbering/count invalid in {suite.relative_to(ROOT)}: {numbers}"
                )

    for checkpoint in (ROOT / "templates/RESUME_CHECKPOINT.md", ROOT / "software-engineering/templates/RESUME_CHECKPOINT.md"):
        if checkpoint.is_file() and len(checkpoint.read_text(encoding="utf-8").splitlines()) > 15:
            errors.append(f"resume checkpoint exceeds 15 lines: {checkpoint.relative_to(ROOT)}")

    for markdown in ROOT.rglob("*.md"):
        if ".git" in markdown.parts:
            continue
        data = markdown.read_text(encoding="utf-8")
        targets = re.findall(
            r"(?<![\w/])((?:references|templates|scripts|tests)/[A-Za-z0-9_./-]+\.(?:md|py))",
            data,
        )
        for target in targets:
            if not (ROOT / target).is_file() and not (markdown.parent / target).is_file():
                errors.append(f"broken path in {markdown.relative_to(ROOT)}: {target}")

    if errors:
        print("SKILL AUDIT: FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print("SKILL AUDIT: PASS — modular creative Skill + independent software Skill")
    print("Static checks only; does not prove model activation, runtime behavior or deliverable quality.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
