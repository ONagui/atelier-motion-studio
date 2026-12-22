# Using Atelier Motion Studio with Claude

**Plan/feature snapshot verified: 2026-12-22.** Anthropic's current Help Center says custom Skills are available on Free, Pro, Max, Ultra, Team, and Enterprise, provided Code execution and file creation is enabled for individual plans. Claude Projects are also available on Free; the current Help Center states a maximum of five Projects for Free accounts. These limits and interface labels can change.

Official references:
- Skills overview: https://support.claude.com/en/articles/12512176-what-are-skills
- Use/upload Skills: https://support.claude.com/en/articles/12512180-use-skills-in-claude
- Projects: https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects

## Recommended: upload as a Custom Skill

1. In Claude, open Settings → Capabilities and enable Code execution and file creation (the exact label may change).
2. Open the Skills area. If the upload option is not visible, check the current Help Center instructions and account availability.
3. Package the Skill folder as a ZIP with `SKILL.md` at the root and the required `references/`, `templates/`, and `scripts/` folders inside.
4. Upload the ZIP and enable the Skill.
5. Start a new conversation and test it with the prompts in `references/test-suite.md`.

The Skill supplies instructions, scripts, and reference material; it does not grant Blender, a local filesystem, browser control, video generation, deployment, paid credits, or permissions that the active Claude environment does not expose.

## Alternative: Claude Project

Use a Project when you want a persistent workspace with project-specific instructions and knowledge:

1. Create a Project named **Atelier Motion Studio**.
2. Paste `templates/claude-project-instructions.md` into Project Instructions.
3. Add `SKILL.md` and the core references: decision framework, production playbooks, advanced craft standards, free toolchain, and Quality Lab.
4. Add only the modality-specific reference and current project files needed for the task.
5. Start a fresh chat inside the Project and run a relevant acceptance prompt.

Projects are available on Free according to Anthropic's Help Center; Free accounts currently have a stated maximum of five. Project instructions/knowledge are useful, but are not identical to dynamically activated Custom Skills.

## Context and usage discipline

- Give one clear deliverable per request.
- Attach only assets needed for the current milestone.
- Work in stages: brief/route, first artifact, QA, correction, delivery.
- Keep local copies of the brief and PROJECT_STATE.md.
- If a usage limit is reached, resume from saved state rather than assuming work was preserved.

## Manual fallback

If Skills or Projects are unavailable in the account, paste the contents of `templates/claude-project-instructions.md`, then provide `SKILL.md`, the decision framework, and only the relevant modality playbook/reference. This uses more context and is less persistent.

## Verification record

Last checked: 2026-12-22. Re-check the three official Anthropic links above before relying on plan limits, UI labels, or upload procedures. This document records the state found on that date; it is not a promise that the feature remains unchanged.
