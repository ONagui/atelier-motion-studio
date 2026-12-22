# Atelier Motion Studio

A capability-aware creative-production system for product films, interactive scroll websites, video editing, motion graphics, sound design, and graphic assets.

## Important: Claude Free compatibility

Custom Skills uploaded to Claude.ai are documented for eligible paid plans, not the Free plan. Claude Projects are available to Free users, subject to current account limits. The recommended Free workflow is therefore:

1. Create a Claude Project named **Atelier Motion Studio**.
2. Paste the contents of `templates/claude-project-instructions.md` into Project Instructions.
3. Add `SKILL.md` and follow the exact core-reference list in `references/claude-free-workflow.md`; add only the modality-specific files needed.
4. Start a new chat inside that Project and follow the instructions' knowledge-file order.
5. Run the prompts in `references/test-suite.md` as Skill acceptance exercises.

Check Anthropic's current Help Center before relying on plan-specific limits; availability can change.

## What it covers

- Product Film Studio: concept, shot lists, camera, lighting, continuity, edit, sound, and delivery.
- Scroll Experience Studio: narrative web experiences with HTML/CSS/JS and Three.js where supported.
- Motion Graphics, Sound, and Graphic Assets: dedicated playbooks, editable-source expectations, and modality-specific QA.
- Decision and Delivery Framework: route selection, instruction precedence, exception handling, modality contracts, acceptance traceability, and delivery manifests.
- Quality Lab: evidence-based checks, honest scores, and explicit limitations.
- Free-first production: Blender, Kdenlive, Shotcut, FFmpeg, Audacity, Inkscape, GIMP, and open web standards.

## Repository layout

- `SKILL.md` — core operating instructions.
- `CHANGELOG.md` — architecture revision history.
- `references/` — decision framework, production playbooks, advanced craft standards, free-toolchain, Free-plan setup, test suite, and QA criteria.
- `templates/` — creative brief, project state, and Claude Project Instructions.
- `scripts/new_project.py` — creates a non-destructive, modality-aware scaffold (`--type product-film|scroll-web|video-edit|motion-graphics|sound|graphic-asset|hybrid`).
- `scripts/project_audit.py` — checks common structure, modality-specific files, and acceptance/manifest sections.
- `scripts/skill_audit.py` — checks required files, frontmatter, and repository-relative references.

## Installing as a Custom Skill

For accounts where Claude.ai custom Skills are available, package the Skill folder with `SKILL.md` at its root and include only the supporting `references/`, `templates/`, and `scripts/` needed at runtime. Keep this repository README outside the uploaded Skill folder. Check Anthropic's current documentation for exact upload and plan requirements.

## Architecture and validation

The decision framework is the single source of truth for instruction precedence, route scoring, evidence levels, overall QA statuses, acceptance traceability, and delivery manifests. The playbooks provide modality-specific procedures; the Quality Lab provides checklists without redefining status rules. The scripts perform static structural checks only and do not prove creative quality, runtime correctness, accessibility, or export validity.

Run from the repository root:

- `python3 scripts/skill_audit.py`
- `python3 scripts/new_project.py \"Project Name\" --type motion-graphics`
- `python3 scripts/project_audit.py ./project-name`

## Automated checks\n\nGitHub Actions runs the structural audit and Python scaffold tests on pushes and pull requests to `main`. The local equivalents are `python3 scripts/skill_audit.py` and `python3 -m unittest discover -s tests -v`. These checks validate repository structure and scaffold behavior only; they do not validate creative quality, runtime rendering, accessibility, or external tool behavior.\n\n## Versioning

Current architecture revision: `1.1.0` (2026-12-22). See `CHANGELOG.md` for the revision summary.

## Principles

Free-first, capability-aware, hardware-aware, rights-respecting, traceable, and honest about what was actually created and inspected. A strong instruction set improves consistency but cannot unlock tools or capabilities that the active assistant environment does not expose.
