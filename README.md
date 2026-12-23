# Atelier Motion Studio

A capability-aware creative-production and software-engineering system for product films, interactive websites, video editing, motion graphics, sound, graphic assets, and complete software products.

## Claude setup

See `references/claude-free-workflow.md` for the current Custom Skill upload and Claude Project workflows. The plan/feature snapshot was checked against Anthropic's official Help Center on 2026-12-22; re-check those links before relying on limits or interface labels.

## What it covers

- Product Film Studio: concept, shot lists, camera, lighting, continuity, edit, sound, and delivery.
- Scroll Experience Studio: narrative web experiences with HTML/CSS/JS and Three.js where supported.
- Motion Graphics: a categorized pattern library spanning typography, paths, shape/vector, 2D/2.5D, camera/3D, character, particles, simulation, UI/scroll, data motion, transitions, and loops.
- Sound and Graphic Assets: dedicated playbooks, editable-source expectations, and modality-specific QA.
- Software Product Engineering: product discovery, repository-first architecture, full-stack vertical slices, data modeling, secure authorization, automated tests, responsive UX, and verified deployment handoff.
- Decision and Delivery Framework: route selection, instruction precedence, exception handling, modality contracts, acceptance traceability, and delivery manifests.
- Quality Lab: evidence-based checks, honest scores, and explicit limitations.
- Free-first production: Blender, Kdenlive, Shotcut, FFmpeg, Audacity, Inkscape, GIMP, and open web standards.

## Repository layout

- `SKILL.md` — core operating instructions.
- `CHANGELOG.md` — architecture revision history.
- `LICENSE` — MIT license for repository code and documentation; third-party assets retain their own terms.
- `references/` — decision framework, production playbooks with filled creative examples across six creative modalities plus a dedicated software-engineering workflow and business-system example, advanced craft standards, OS-aware free-toolchain, Claude setup, 28-scenario test suite, and QA criteria.
- `templates/` — creative brief, project state, and Claude Project Instructions.
- `scripts/new_project.py` — creates a non-destructive, modality-aware scaffold (`--type product-film|scroll-web|video-edit|motion-graphics|sound|graphic-asset|software-product|hybrid`); hybrid projects accept repeated `--secondary` options.
- `scripts/project_audit.py` — checks primary and declared secondary workstream files, requires a populated critical criterion, and validates final-output and QA manifest fields when delivery is marked complete.
- `scripts/skill_audit.py` — checks required files, activation boundaries, contiguous core-section numbering, canonical status ownership, section-level modality semantics, filled-example fields, falsifiable test structure, scoring consistency, release-version parity, frontmatter, and repository-relative references. These semantic consistency checks are not proof of model behavior.

## Installing as a Custom Skill

For accounts where Claude.ai custom Skills are available, package the Skill folder with `SKILL.md` at its root and include only the supporting `references/`, `templates/`, and `scripts/` needed at runtime. Keep this repository README outside the uploaded Skill folder. Check Anthropic's current documentation for exact upload and plan requirements.

## Architecture and validation

The core uses QUICK / STANDARD / DEEP context modes and progressive disclosure to avoid loading unrelated references. The Claude Free workflow documents current Skill availability, Project limits, and practical usage discipline; it cannot increase plan quotas.

The decision framework is the single source of truth for instruction precedence, route scoring, evidence levels, overall QA statuses, acceptance traceability, and delivery manifests. The playbooks provide modality-specific procedures; the Quality Lab provides checklists without redefining status rules. The scripts perform static structural checks only and do not prove creative quality, runtime correctness, accessibility, or export validity.

Run from the repository root:

- `python3 scripts/skill_audit.py`
- `python3 scripts/new_project.py "Project Name" --type motion-graphics`
- `python3 scripts/project_audit.py ./project-name`

## Automated checks

GitHub Actions runs the structural audit and Python scaffold tests on pushes and pull requests to `main`. The local equivalents are `python3 scripts/skill_audit.py` and `python3 -m unittest discover -s tests -v`. These checks validate repository structure and scaffold behavior only; they do not validate creative quality, runtime rendering, accessibility, or external tool behavior.

## Versioning

Current architecture revision: `1.9.0` (2026-12-23). See `CHANGELOG.md` for the revision summary.

## Principles

Free-first, capability-aware, hardware-aware, rights-respecting, traceable, and honest about what was actually created and inspected. A strong instruction set improves consistency but cannot unlock tools or capabilities that the active assistant environment does not expose.
