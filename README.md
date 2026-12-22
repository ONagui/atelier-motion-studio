# Atelier Motion Studio

A creative-production system for cinematic product films, motion design, polished video edits, and interactive scroll-led web experiences.

## Important: Claude Free compatibility

Custom Skills uploaded to Claude.ai are currently documented for paid plans, not the Free plan. However, Claude Projects are available to Free users (currently up to five projects). The recommended Free workflow is therefore:

1. Create a Claude Project named **Atelier Motion Studio**.
2. Paste the contents of `templates/claude-project-instructions.md` into Project Instructions.
3. Add `SKILL.md` and the relevant files in `references/` to Project Knowledge.
4. Start a new chat inside that Project and run the test prompts in `references/test-suite.md`.

Check Anthropic's current Help Center before relying on plan-specific limits; availability can change.

## What it covers

- Product Film Studio: concept, shot lists, camera, lighting, continuity, edit, and sound.
- Scroll Experience Studio: narrative web experiences with HTML/CSS/JS and Three.js where supported.
- Motion & Editing: pacing, typography, transitions, captions, sound design, and export.
- Quality Lab: evidence-based checks, honest scores, and explicit limitations.
- Free-first production: Blender, Kdenlive, Shotcut, FFmpeg, Audacity, Inkscape, GIMP, and open web standards.

## Repository layout

- `SKILL.md` — core operating instructions.
- `references/` — production playbooks, advanced craft standards, free-toolchain, Free-plan setup, test suite, and QA criteria.
- `templates/` — creative brief, project state, and Claude Project Instructions.
- `scripts/new_project.py` — creates a non-destructive project scaffold.
- `scripts/project_audit.py` — checks a project folder's expected structure.
- `scripts/skill_audit.py` — basic structural checks for the Skill repository.

## Installing as a Custom Skill

For accounts where Claude.ai custom Skills are available, package the Skill folder with `SKILL.md` at its root and include only the supporting `references/`, `templates/`, and `scripts/` needed at runtime. Keep this repository README outside the uploaded Skill folder. Check Anthropic's current documentation for exact upload and plan requirements.

## Principles

Free-first, capability-aware, hardware-aware, rights-respecting, and honest about what was actually created and tested. A strong instruction set improves consistency but cannot unlock tools or capabilities the active Claude environment does not provide.
