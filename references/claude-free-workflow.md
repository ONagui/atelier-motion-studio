# Using Atelier Motion Studio with Claude Free

**Feature snapshot checked: 2026-12-23.** Anthropic currently lists custom Skills on Free, Pro, Max, Ultra, Team, and Enterprise. For individual plans, Skills require Code execution and file creation to be enabled. Skills use progressive disclosure: Claude can load relevant instructions as needed rather than placing every reference in every prompt. Free accounts currently have a maximum of five Projects. Limits and UI labels can change.

Official sources:
- Skills overview: https://support.claude.com/en/articles/12512176-what-are-skills
- Use/upload Skills: https://support.claude.com/en/articles/12512180-use-skills-in-claude
- Projects: https://support.claude.com/en/articles/9517075-what-are-projects
- Usage and length limits: https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work
- Usage-limit best practices: https://support.claude.com/en/articles/9797557-usage-limit-best-practices
- Plans: https://claude.com/pricing

## Best setup for the Free plan

**Prefer a Custom Skill for reusable production rules.** It is the most token-efficient route because the skill can expose detailed references progressively.

1. In Claude, open Settings → Capabilities and enable Code execution and file creation (labels may change).
2. Open Skills and upload a ZIP whose root contains `SKILL.md`, plus only the supporting `references/`, `templates/`, and `scripts/` needed by the Skill.
3. Enable Atelier Motion Studio. Start a fresh chat and request one clear deliverable.
4. The source repository keeps separate manual behavior suites for occasional evaluation; they are excluded from both runtime ZIP packages and should never be loaded for normal projects.

A Skill provides instructions and resources, not extra quota, a stronger model, or automatic access to Blender, local files, browser control, video generation, paid credits, or permissions.

## When using a Project instead

Projects are available on Free, currently up to five per account. Use a Project for persistent context around a specific ongoing project, not as a dump of the whole repository.

- Paste the compact `templates/claude-project-instructions.md` into Project Instructions.
- Add only the current brief, compact PROJECT_STATE, and only the selected modality's playbook and QA file.
- Do not upload all playbooks, all examples, the full test suite, and unrelated source assets by default.
- Keep approved source assets in the Project only when Claude needs them for the current milestone.

Project instructions/knowledge are not identical to a dynamically activated Custom Skill. If both are available, use the Skill for reusable production behavior and a Project only for persistent project-specific files.

## Token and usage budget protocol

Claude Free has limited usage over time; Anthropic describes both session and weekly usage limits. Consumption varies with message and attachment size, conversation length, model, effort, tools/search, artifacts, and multi-step work. No Skill can increase those quotas.

To get more useful work from each session:

1. **One deliverable per chat.** Combine tightly related requirements, but do not turn one prompt into several unrelated projects.
2. **Start focused chats.** For a new major deliverable, begin a fresh conversation and carry over only the latest compact PROJECT_STATE and necessary assets.
3. **Keep context small.** Use QUICK / STANDARD / DEEP from SKILL.md. Load only the selected modality's playbook and QA file, not combined reference files.
4. **Choose effort proportionally.** Use the lowest available effort/model that meets the task; reserve deeper reasoning for high-risk decisions and difficult QA. If the interface offers no effort control, simply keep the task scoped.
5. **Use tools selectively.** Search the web only for changing facts or when requested. Do not invoke connectors, code execution, or file generation unless they materially help create or verify the deliverable.
6. **Avoid wasteful output.** Ask for one recommended route, not a list of alternatives. Do not ask Claude to repeat the brief, summarize every source, or narrate every step.
7. **Make assets do work.** Attach only relevant source files; avoid repeated uploads and oversized unrelated bundles.
8. **Stop at acceptance.** Use the agreed criteria and a limited correction pass; do not chase endless micro-polish.
9. **Save continuity compactly.** PROJECT_STATE records decisions, changed files, evidence, blockers, and next action—not a transcript. At each meaningful milestone and before likely usage exhaustion, emit RESUME_CHECKPOINT.md (maximum 15 lines) using the template; include exact next action and verified evidence.

Anthropic notes that project content may be cached and count less against usage, but this is not a guarantee of unlimited or fixed usage. Start a new focused chat when a long conversation becomes expensive.

### Software projects on the Free plan

- Ask Claude to work in the connected repository/files when that capability is actually available; do not accept a code-only description when file editing and execution tools are available.
- Keep each session focused on one complete vertical slice (for example: project creation through database save and permission check), not an entire enterprise platform with every feature at once.
- Start by inspecting the existing codebase and recording the stack, baseline tests, core user journey, and first acceptance criteria. Continue with the next slice only after the current one is runnable and its checks are recorded.
- For debugging, provide the exact failing command and the smallest relevant error excerpt, not thousands of lines of logs. Ask Claude to run the narrowest affected test, then the full relevant suite.
- Carry forward only the compact PROJECT_STATE, changed-file list, test results, and next action into a fresh chat. Do not repeatedly paste the whole repository or request a full codebase dump.
- Require an explicit handoff: what files changed, what commands actually ran, what passed/failed, what remains unverified, and whether the app is truly deployed.

## Free-plan capabilities and boundaries

The current Free plan includes limited usage, web search, file creation, and code execution; custom Skills are available when the required capability is enabled. Exact models, tools, availability, and limits can vary by account and change over time. Projects are useful but limited to five on Free at the time checked. Do not promise a fixed message count or a guaranteed amount of work per reset.

## Manual fallback

If Skills are unavailable, paste the compact Project Instructions and provide only:
- the relevant decision-framework headings;
- the selected modality's playbook section;
- the matching QA checklist;
- the current brief/state.

Do not paste the entire repository unless a specific audit requires it.

## Verification record

Last checked: 2026-12-23. Re-check official Anthropic links before relying on plan limits, feature availability, or interface labels.
