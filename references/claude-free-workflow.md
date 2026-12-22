# Using Atelier Motion Studio with Claude Free

## Important distinction

Claude.ai custom Skills and Claude Projects are different features. Check Anthropic's current Help Center for the latest plan and regional availability before relying on a specific limit or upload capability.

## Recommended Project setup

1. Open Claude and go to Projects.
2. Create a project named **Atelier Motion Studio**.
3. Open Project Instructions.
4. Paste the complete contents of `templates/claude-project-instructions.md`.
5. Add `SKILL.md` to Project Knowledge.
6. Add `references/decision-and-delivery-framework.md`, `references/production-playbooks.md`, `references/advanced-craft-standards.md`, `references/free-toolchain.md`, and `references/quality-lab.md`.
7. Add only the modality-specific references and project files needed for the current task; add `references/test-suite.md` when evaluating the Skill itself.
8. Start a new conversation inside the Project and describe one clear deliverable.

If the Project feature is missing in the account or region, use the manual fallback below.

## Knowledge-file usage

Follow the knowledge-file order and conflict precedence in Project Instructions. Do not paste every reference into every request. For a short or unrelated question, answer normally without forcing the full production workflow. For substantial work, load the decision framework first, then the chosen modality playbook and only the relevant craft, toolchain, and QA guidance.

## Manual fallback

Start a new chat and paste:
- the contents of `templates/claude-project-instructions.md`;
- `SKILL.md`;
- the decision framework and the specific relevant playbook/reference;
- the project brief and only the assets needed for the current milestone.

This is less persistent and may consume more context. Keep a local copy of the brief and PROJECT_STATE.md.

## Usage-limit strategy

- Give Claude one clear deliverable per request.
- Attach only the assets needed for the current milestone.
- Ask for a concise plan before requesting a large code or document output.
- Work in stages: brief/plan, first version, QA, corrections.
- Save important outputs and state outside the chat.
- If usage limits are reached, do not assume the project or files were lost; resume from saved state when access returns.

## What this setup does not provide

Project Instructions and Project Knowledge do not unlock custom Skills, Claude Code, paid models, extra usage, external services, local files, video generation, 3D rendering, or deployment by themselves. Use only the tools visible and available in the current account.
