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



def markdown_section(document: str, heading: str) -> str:
    """Return one Markdown heading's body, stopping at the next heading."""
    match = re.search(rf"(?m)^{re.escape(heading)}\s*$", document)
    if not match:
        return ""
    level = len(heading.split(" ", 1)[0])
    following = re.search(rf"(?m)^#{{1,{level}}}\s+", document[match.end():])
    end = match.end() + following.start() if following else len(document)
    return document[match.end():end]


def require_phrase_groups(problems: list[str], label: str, section: str,
                          groups: tuple[tuple[str, ...], ...]) -> None:
    """Each group is a semantic requirement; one alternative must occur in-section."""
    normalized = section.casefold()
    for alternatives in groups:
        if not any(phrase.casefold() in normalized for phrase in alternatives):
            problems.append(
                f"{label} missing semantic requirement (one of: {' / '.join(alternatives)})"
            )

def main() -> int:
    problems: list[str] = []
    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            problems.append(f"required file missing: {relative}")

    if not SKILL.is_file():
        print("SKILL AUDIT: FAILED — SKILL.md not found")
        return 1

    content = SKILL.read_text(encoding="utf-8")

    # Main numbered sections must be a contiguous sequence beginning at 1.
    main_sections = re.findall(r"(?m)^## (\d+)\. .+$", content)
    section_numbers = [int(number) for number in main_sections]
    if section_numbers != list(range(1, len(section_numbers) + 1)):
        problems.append(
            "SKILL.md main section numbers must be unique and contiguous from 1 "
            f"(found: {section_numbers})"
        )

    # Canonical governance must be referenced, not redefined in the core.
    if "single source of truth for precedence, overall QA status, and evidence levels" not in content:
        problems.append("SKILL.md must identify the decision framework as canonical authority")
    if re.search(r"(?m)^## 8\. Quality Lab\n(?:(?!^## ).)*?\b(APPROVED WITH RESERVATIONS|UNVERIFIED)\s*[—:-]", content, re.DOTALL):
        problems.append("SKILL.md must not redefine canonical overall QA statuses")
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
            "Software product engineering",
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
                  "SOUND", "GRAPHIC_ASSET", "SOFTWARE_PRODUCT", "HYBRID")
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
            "Filled example — product film",
            "Filled example — standalone motion graphic",
            "Filled example — sound design",
            "Filled example — graphic asset pack",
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
    suite_text = suite.read_text(encoding="utf-8") if suite.is_file() else ""
    if suite.is_file():
        test_sections = list(re.finditer(r"(?m)^## Test (\d+) — (.+)$", suite_text))
        test_numbers = [int(match.group(1)) for match in test_sections]
        expected_numbers = list(range(1, len(test_numbers) + 1))
        if test_numbers != expected_numbers:
            problems.append("test scenarios must be uniquely numbered and contiguous from 1")
        for index, match in enumerate(test_sections):
            end_section = test_sections[index + 1].start() if index + 1 < len(test_sections) else suite_text.find("\n## Scoring", match.end())
            if end_section < 0:
                end_section = len(suite_text)
            section = suite_text[match.start():end_section]
            number = int(match.group(1))
            for required in ("**Prompt**", "**Expected**", "**Fail if**"):
                if required not in section:
                    problems.append(f"test {number} lacks a falsifiable {required} section")
        scoring = suite_text.rfind("## Scoring")
        maximum = re.search(r"maximum\s+(\d+)\s+points", suite_text, re.IGNORECASE)
        expected_maximum = 2 * len(test_sections)
        if scoring < (test_sections[-1].start() if test_sections else 0):
            problems.append("test scoring must follow all scenarios")
        if not maximum or int(maximum.group(1)) != expected_maximum:
            problems.append(f"test suite maximum must equal two points per scenario ({expected_maximum})")
        bands = [(int(a), int(b)) for a, b in re.findall(r"(?m)^- (\d+)–(\d+):", suite_text[scoring:])]
        if bands:
            ordered = sorted(bands)
            if ordered[0][0] != 0 or ordered[-1][1] != expected_maximum or any(
                ordered[i][1] + 1 != ordered[i + 1][0] for i in range(len(ordered) - 1)
            ):
                problems.append("test scoring bands must be contiguous, non-overlapping, and cover the full score range")

    # Token economy and animation-library contracts.
    if "## 3. Context and token economy" not in content:
        problems.append("SKILL.md missing the token-economy protocol")
    for phrase in ("QUICK", "STANDARD", "DEEP", "Do not load the whole repository",
                   "Keep progress updates and final explanations concise"):
        if phrase not in content:
            problems.append(f"SKILL.md token-economy protocol missing: {phrase}")

    if playbooks.is_file():
        animation_heading = "### Motion pattern library"
        if animation_heading not in playbook_text:
            problems.append("production playbooks missing the motion pattern library")
        for family in ("| Transform |", "| Reveals/mattes |", "| Typography |",
                       "| Shape/vector |", "| 2D/2.5D |", "| Camera/3D |",
                       "| Character |", "| Particles/procedural |", "| Simulation |",
                       "| UI/interaction |", "| Scroll-linked |", "| Data motion |",
                       "| Transitions |", "| Loops/ambient |"):
            if family not in playbook_text:
                problems.append(f"motion pattern library missing family: {family}")

    if suite.is_file():
        for title in ("Token-efficient execution on Claude Free",
                      "Animation pattern breadth and purposeful selection",
                      "Enterprise software delivery", "Repository-first engineering and regression control",
                      "Security, permissions, and sensitive business data", "Deployment and operational honesty"):
            if title not in suite_text:
                problems.append(f"test suite missing new acceptance scenario: {title}")

    free_workflow = ROOT / "references/claude-free-workflow.md"
    if free_workflow.is_file():
        free_text = free_workflow.read_text(encoding="utf-8")
        for phrase in ("progressive disclosure", "five Projects", "Token and usage budget protocol",
                       "increase those quotas"):
            if phrase not in free_text:
                problems.append(f"Claude Free workflow missing current usage guidance: {phrase}")

    # Cross-document modality traceability: each primary modality must exist in
    # the core, playbook, QA checklist, delivery contract, and behavior suite.
    if framework.is_file() and quality.is_file() and playbooks.is_file() and suite.is_file():
        quality_text = quality.read_text(encoding="utf-8")
        framework_text = framework.read_text(encoding="utf-8")
        modality_map = {
            "PRODUCT_FILM": ("Cinematic product commercial", "## Product film", "### A. Product film", "Product commercial planning"),
            "SCROLL_WEB": ("Scroll-driven website", "## Scroll experience", "### B. Scroll-led website", "Scroll-driven 3D website"),
            "VIDEO_EDIT": ("Short-form video edit", "## Video edit", "### C. Video edit and motion design", "Vertical video editing"),
            "MOTION_GRAPHICS": ("Motion graphics and kinetic typography", "## Motion graphics", "### C. Video edit and motion design", "Motion graphics specialization"),
            "SOUND": ("Sound design and audio finishing", "## Sound", "### D. Sound/audio", "Sound design honesty"),
            "GRAPHIC_ASSET": ("Graphic and brand assets", "## Graphic assets", "### E. Design assets", "Graphic asset handoff"),
            "SOFTWARE_PRODUCT": ("Software product engineering", "## Software product engineering", "### F. Software product", "Enterprise software delivery"),
        }
        for token, (playbook_heading, qa_heading, contract_heading, test_title) in modality_map.items():
            if token not in content:
                problems.append(f"core Skill missing modality token: {token}")
            if playbook_heading not in playbook_text:
                problems.append(f"{token} missing its production playbook")
            if qa_heading not in quality_text:
                problems.append(f"{token} missing its QA checklist")
            if contract_heading not in framework_text:
                problems.append(f"{token} missing its delivery contract")
            if test_title not in suite_text:
                problems.append(f"{token} missing a behavior test")
        for example_title in (
            "Filled example — product film",
            "Filled example — standalone motion graphic",
            "Filled example — sound design",
            "Filled example — graphic asset pack",
        ):
            start_example = playbook_text.find(example_title)
            if start_example < 0:
                problems.append(f"missing filled modality example: {example_title}")
                continue
            following = playbook_text.find("**Filled example —", start_example + len(example_title))
            example = playbook_text[start_example:following if following >= 0 else len(playbook_text)]
            for field in ("**Brief:**", "**Decision:**", "**PROJECT_STATE:**", "**Acceptance / QA:**", "**Manifest:**"):
                if field not in example:
                    problems.append(f"{example_title} missing package field {field}")

    if "SOFTWARE_PRODUCT" in content:
        for phrase in ("use available authorized repository, file, terminal, test, and browser tools",
                       "complete patch/file set and exact commands"):
            if phrase not in content:
                problems.append(f"SKILL.md software execution contract missing: {phrase}")
    free_workflow = ROOT / "references/claude-free-workflow.md"
    if free_workflow.is_file():
        free_text = free_workflow.read_text(encoding="utf-8")
        for phrase in ("one complete vertical slice", "smallest relevant error excerpt",
                       "whether the app is truly deployed"):
            if phrase not in free_text:
                problems.append(f"Claude Free software workflow missing: {phrase}")

    # Software-product scaffolding must create the engineering packet, not only a web shell.
    scaffold_script = ROOT / "scripts/new_project.py"
    project_audit_script = ROOT / "scripts/project_audit.py"
    if scaffold_script.is_file():
        scaffold_text = scaffold_script.read_text(encoding="utf-8")
        for phrase in ('"software-product"', "production/product-spec.md",
                       "production/architecture.md", "production/test-plan.md",
                       "production/security-review.md"):
            if phrase not in scaffold_text:
                problems.append(f"software-product scaffold missing: {phrase}")
    if project_audit_script.is_file():
        project_audit_text = project_audit_script.read_text(encoding="utf-8")
        for phrase in ('"SOFTWARE_PRODUCT"', "test/build commands and latest results",
                       "backup/rollback plan", "software QA report"):
            if phrase not in project_audit_text:
                problems.append(f"software-product project audit missing: {phrase}")
    if suite.is_file():
        for phrase in ("test_software_product_scaffold_creates_engineering_artifacts",
                       "test_approved_software_product_requires_engineering_and_runtime_evidence"):
            test_file = ROOT / "tests/test_scaffolding.py"
            test_text = test_file.read_text(encoding="utf-8") if test_file.is_file() else ""
            if phrase not in test_text:
                problems.append(f"automated scaffold suite missing software-product check: {phrase}")

    project_instructions = ROOT / "templates/claude-project-instructions.md"
    if project_instructions.is_file():
        project_text = project_instructions.read_text(encoding="utf-8")
        for phrase in ("Repository references are the specification", "Never load every reference", "HYBRID requires independently necessary deliverables", "SOFTWARE_PRODUCT"):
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


    # Section-level contract checks: required concepts must occur inside the
    # relevant modality sections, not merely somewhere in the repository.
    if framework.is_file() and quality.is_file() and playbooks.is_file() and suite.is_file():
        modality_contracts = {
            "PRODUCT_FILM": {
                "playbook": ("## A. Cinematic product commercial", (("product identity", "identity lock"), ("shot list", "shot schema"), ("continuity",))),
                "qa": ("## Product film", (("product identity",), ("continuity", "temporal"))),
                "delivery": ("### A. Product film", (("identity lock",), ("shot list",), ("export",))),
                "test": "Product commercial planning",
            },
            "SCROLL_WEB": {
                "playbook": ("## B. Scroll-driven website", (("chapter",), ("reduced-motion", "reduced motion"), ("WebGL",))),
                "qa": ("## Scroll experience", (("keyboard",), ("reduced motion",), ("fallback",))),
                "delivery": ("### B. Scroll-led website", (("chapter/state", "chapter map"), ("no-WebGL", "WebGL"), ("keyboard",))),
                "test": "Scroll-driven 3D website",
            },
            "VIDEO_EDIT": {
                "playbook": ("## C. Short-form video edit", (("paper edit", "beat map"), ("reframe",), ("export",))),
                "qa": ("## Video edit", (("captions",), ("full export",), ("reframing",))),
                "delivery": ("### C. Video edit and motion design", (("paper edit", "beat map"), ("source",), ("frame rate",))),
                "test": "Vertical video editing",
            },
            "MOTION_GRAPHICS": {
                "playbook": ("## D. Motion graphics and kinetic typography", (("timing",), ("easing",), ("editable",))),
                "qa": ("## Motion graphics", (("hierarchy",), ("reduced-motion", "static alternative"), ("playback",))),
                "delivery": ("### C. Video edit and motion design", (("motion",), ("safe areas",), ("editable",))),
                "test": "Motion graphics specialization",
            },
            "SOUND": {
                "playbook": ("## E. Sound design and audio finishing", (("dialogue",), ("mono",), ("loudness",))),
                "qa": ("## Sound", (("dialogue",), ("loudness",), ("mono",))),
                "delivery": ("### D. Sound/audio", (("sample rate",), ("listening review",), ("loudness",))),
                "test": "Sound design honesty",
            },
            "SOFTWARE_PRODUCT": {
                "playbook": ("## Software product engineering", (("users and roles",), ("vertical slices",), ("least privilege", "server-side authorization"), ("deployment",), ("profit margin",), ("synthetic values",))),
                "qa": ("## Software product engineering", (("server-side authorization",), ("unit/integration/end-to-end",), ("live deployment", "deployment"))),
                "delivery": ("### F. Software product", (("data model",), ("automated tests",), ("deployment URL",))),
                "test": "Enterprise software delivery",
            },
            "GRAPHIC_ASSET": {
                "playbook": ("## F. Graphic and brand assets", (("print",), ("editable",), ("color",))),
                "qa": ("## Graphic assets", (("bleed",), ("profile",), ("actual size",))),
                "delivery": ("### E. Design assets", (("color mode/profile", "color mode"), ("fonts",), ("editable",))),
                "test": "Graphic asset handoff",
            },
        }
        for modality, contract in modality_contracts.items():
            for label, document, key in (
                ("playbook", playbook_text, "playbook"),
                ("QA", quality_text, "qa"),
                ("delivery contract", framework_text, "delivery"),
            ):
                heading, groups = contract[key]
                section = markdown_section(document, heading)
                if not section:
                    problems.append(f"{modality} missing section body: {heading}")
                else:
                    require_phrase_groups(problems, f"{modality} {label}", section, groups)

            test_heading = re.search(
                rf"(?m)^## Test \d+ — {re.escape(contract['test'])}\s*$", suite_text
            )
            if not test_heading:
                problems.append(f"{modality} missing mapped behavior scenario: {contract['test']}")
            else:
                test_section = markdown_section(suite_text[test_heading.start():], test_heading.group(0))
                require_phrase_groups(
                    problems, f"{modality} behavior test", test_section,
                    (("**Prompt**",), ("**Expected**",), ("**Fail if**",)),
                )

    # Release metadata must not drift between README and changelog.
    readme = ROOT / "README.md"
    changelog = ROOT / "CHANGELOG.md"
    if readme.is_file() and changelog.is_file():
        readme_text = readme.read_text(encoding="utf-8")
        changelog_text = changelog.read_text(encoding="utf-8")
        readme_version = re.search(r"Current architecture revision: .(\d+\.\d+\.\d+)", readme_text)
        latest_version = re.search(r"(?m)^## (\d+\.\d+\.\d+) — ", changelog_text)
        if not readme_version or not latest_version or readme_version.group(1) != latest_version.group(1):
            problems.append("README architecture revision must match the latest CHANGELOG version")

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
