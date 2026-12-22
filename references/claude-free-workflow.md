# Using Atelier Motion Studio with Claude Free

## Important distinction

Claude.ai custom Skills and Claude Projects are different features. Anthropic's current documentation lists custom Skills for paid Claude.ai plans with code execution enabled. Claude Projects are documented as available to Free users, with a current limit of five projects. Plan features can change, so check the Help Center if the interface differs.

## Recommended Free setup

1. Open Claude and go to Projects.
2. Create a project named **Atelier Motion Studio**.
3. Open Project Instructions.
4. Paste the complete contents of `templates/claude-project-instructions.md`.
5. Add `SKILL.md` to Project Knowledge.
6. Add `references/quality-lab.md`, `references/free-toolchain.md`, and the relevant playbook/test files.
7. Start a new conversation inside the project.
8. Run the acceptance prompts in `references/test-suite.md`.

If the Project feature is missing in the account or region, use the manual fallback below.

## Manual fallback

Start a new chat and paste:
- the contents of `templates/claude-project-instructions.md`;
- then the specific relevant playbook or reference file;
- then the project brief and assets.

This is less persistent than Project Instructions and may consume more context. Keep a local copy of the brief and PROJECT_STATE.md.

## Usage-limit strategy

- Give Claude one clear deliverable per request.
- Attach only the assets needed for the current milestone.
- Ask for a concise plan before requesting a large code or document output.
- Work in stages: brief/plan, first version, QA, corrections.
- Save important outputs and state outside the chat.
- If usage limits are reached, do not assume the project or files were lost; resume from saved state when access returns.

## What this setup does not provide

Project Instructions do not unlock custom Skills, Claude Code, paid models, extra usage, external services, local files, video generation, 3D rendering, or deployment by themselves. Use only the tools visible and available in the current account.
