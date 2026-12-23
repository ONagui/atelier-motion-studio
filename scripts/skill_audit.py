#!/usr/bin/env python3
"""Static structural audit for the Atelier Motion Studio repository.

Run from any directory:
    python3 scripts/skill_audit.py

This does not test Claude activation, runtime behavior, creative quality,
external services, or the semantic correctness of every instruction.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "SKILL.md"
REQUIRED_FILES = (
    "README.md",
    "LICENSE",
    "CHANGELOG.md",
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
    "tests/test_scaffolding.py",
    ".github/workflows/ci.yml",
)
CANONICAL_STATUSES = ("APPROVED", "APPROVED WITH RESERVATIONS", "REJECTED", "UNVERIFIED")
CANONICAL_EVIDENCE = ("NOT RUN", "STATIC CHECK", "VISUAL/AUDIO REVIEW", "RUNTIME TEST", "EXPORT VERIFIED", "USER ACCEPTED")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
INLINE_PATH_RE = re.compile(r"(?<![\w/])((?:references|templates|scripts|tests)/[A-Za-z0-9_.-]+\.(?:md|py)|\.github/workflows/[A-Za-z0-9_.-]+\.yml)")

def main() -> int:
    problems: list[str] = []
    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            problems.append(f"required file missing: {relative}")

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
                problems.append("name missing or not lowercase kebab-case")
            elif len(name.group(1)) > 64:
                problems.append("name exceeds 64 characters")
            if not description or not description.group(1).strip():
                problems.append("description missing or empty")
            elif len(description.group(1).strip()) > 1024:
                problems.append("description exceeds 1024 characters")

    # Validate repository-relative paths mentioned in Markdown.
    for file_path in ROOT.rglob("*.md"):
        if ".git" in file_path.parts:
            continue
        text = file_path.read_text(encoding="utf-8")
        for target in INLINE_PATH_RE.findall(text):
            if not (ROOT / target).is_file():
                problems.append(f"broken internal path in {file_path.relative_to(ROOT)}: {target}")
        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            local = (file_path.parent / target.split("#", 1)[0]).resolve()
            if not local.exists():
                problems.append(f"broken Markdown link in {file_path.relative_to(ROOT)}: {target}")

    framework = ROOT / "references/decision-and-delivery-framework.md"
    if framework.is_file():
        authority = framework.read_text(encoding="utf-8")
        for token in CANONICAL_STATUSES + CANONICAL_EVIDENCE:
            if token not in authority:
                problems.append(f"canonical status/evidence missing from framework: {token}")

    playbooks = ROOT / "references/production-playbooks.md"
    if playbooks.is_file():
        playbook_text = playbooks.read_text(encoding="utf-8")
        required_playbooks = (
            "Cinematic product commercial",
            "Scroll-driven website",
            "Short-form video edit",
            "Motion graphics and kinetic typography",
            "Sound design and audio finishing",
            "Graphic and brand assets",
        )
        for heading in required_playbooks:
            if heading not in playbook_text:
                problems.append(f"missing modality playbook: {heading}")

    quality = ROOT / "references/quality-lab.md"
    if quality.is_file() and "does not restate those definitions" not in quality.read_text(encoding="utf-8"):
        problems.append("Quality Lab must defer canonical status definitions to the decision framework")

    # Semantic anchors: verify required decision definitions, not token presence alone.
    activation = ("Modality activation and boundaries", "Use when…", "Do not use when…",
                  "PRODUCT_FILM", "SCROLL_WEB", "VIDEO_EDIT", "MOTION_GRAPHICS",
                  "SOUND", "GRAPHIC_ASSET", "HYBRID")
    for phrase in activation:
        if phrase not in content:
            problems.append(f"SKILL.md missing activation boundary: {phrase}")

    description_match = re.search(r"(?m)^description:\s*(.+)$", content.split("---", 2)[1] if content.startswith("---\n") else "")
    if description_match:
        description = description_match.group(1).lower()
        for phrase in ("activate for substantial", "do not activate for", "smallest applicable modality"):
            if phrase not in description:
                problems.append(f"frontmatter description missing activation rule: {phrase}")

    toolchain = ROOT / "references/free-toolchain.md"
    if toolchain.is_file():
        tool_text = toolchain.read_text(encoding="utf-8")
        for heading in (
            "OS-aware installation and version control",
            "Editing-project setup: Kdenlive and Shotcut",
            "Codec/container decision table",
            "Color management and HDR safeguards",
            "Accessibility acceptance beyond contrast",
            "Example performance budget for a modest mobile target",
        ):
            if heading not in tool_text:
                problems.append(f"free-toolchain missing technical guidance: {heading}")

    if playbooks.is_file():
        for example in (
            "Worked examples — scroll-web and hybrid",
            "Example 1 — Scroll-led product microsite",
            "Example 2 — Product launch site plus separate film",
            "Modality-specific technical depth and worked examples",
            "Example — product film",
            "Example — standalone motion graphic",
            "Example — sound design",
            "Example — graphic asset pack",
        ):
            if example not in playbook_text:
                problems.append(f"missing worked example or technical section: {example}")
        for technical_anchor in (
            "Blender composites",
            "matched perceived level",
            "printer/vendor-specified CMYK profile",
        ):
            if technical_anchor not in playbook_text:
                problems.append(f"production playbooks missing modality depth: {technical_anchor}")

    suite = ROOT / "references/test-suite.md"
    if suite.is_file():
        suite_text = suite.read_text(encoding="utf-8")
        for number in range(1, 19):
            if f"## Test {number} —" not in suite_text:
                problems.append(f"test suite missing scenario {number}")
        last_test = suite_text.rfind("## Test 18 —")
        scoring = suite_text.rfind("## Scoring")
        if scoring < last_test or not re.search(r"maximum\s+36\s+points", suite_text, re.IGNORECASE):
            problems.append("test suite scoring must follow all 18 scenarios and use a 36-point maximum")

    project_instructions = ROOT / "templates/claude-project-instructions.md"
    if project_instructions.is_file():
        project_text = project_instructions.read_text(encoding="utf-8")
        for phrase in ("repository references are the specification", "Do not load every reference", "HYBRID requires independently necessary deliverables"):
            if phrase not in project_text:
                problems.append(f"Project Instructions missing context/authority rule: {phrase}")

    if framework.is_file():
        required_definitions = (
            "APPROVED — every critical acceptance criterion was checked on the actual artifact and passed.",
            "APPROVED WITH RESERVATIONS — all critical criteria passed; only disclosed non-critical limitations remain.",
            "REJECTED — at least one critical criterion failed.",
            "UNVERIFIED — evidence is insufficient, a critical check was not run, or the artifact could not be inspected.",
            "Any failed critical criterion → REJECTED.",
            "No failed critical criterion, but any critical criterion lacks evidence → UNVERIFIED.",
        )
        for definition in required_definitions:
            if definition not in authority:
                problems.append(f"decision framework semantic definition missing/changed: {definition}")

    if "NOT RUN, CHECKED, or PASSED" in content:
        problems.append("SKILL.md contains obsolete evidence labels")

    if problems:
        print("SKILL AUDIT: FAILED")
        for problem in problems:
            print(f"- {problem}")
        return 1
    print("SKILL AUDIT: STRUCTURE AND REFERENCE CHECKS PASSED")
    print("Static checks only; this does not validate Claude activation, runtime behavior, or creative quality.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
