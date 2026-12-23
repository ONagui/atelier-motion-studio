# Using Atelier Software Engineering with Claude Free

This is the software-specific quota and continuity guide. Upload the dedicated Software Engineering ZIP, not the creative Motion Studio package.

## Focused setup
- Enable Claude Skills and any required file/code capability shown in the current account UI.
- Upload `Atelier-Software-Engineering-Free.zip`; keep `SKILL.md` at the ZIP root.
- Connect or provide only the repository and files needed for the current vertical slice.
- Do not assume that a Skill grants terminal, browser, repository, hosting, database or credential access.

## Session discipline
1. One complete vertical slice per focused conversation.
2. Inspect the repository and baseline before changing files.
3. Carry forward only the compact PROJECT_STATE, a checkpoint of at most 15 lines, changed-file list, exact test results and next action.
4. For debugging, provide the failing command and the smallest relevant error excerpt, not full logs or repeated repository dumps.
5. Use QUICK for bounded changes, STANDARD for one slice and DEEP for high-risk architecture, data migration, security or release work.
6. Ask for one recommended implementation route; do not spend the quota narrating routine work or generating alternatives that are not needed.
7. Stop after critical acceptance criteria pass and disclose unverified areas.

## Checkpoint format
At each completed slice, before long operations and before likely usage exhaustion, emit/update `templates/RESUME_CHECKPOINT.md`. Keep it to 15 lines maximum. Include product goal, approved decisions, stack/baseline, completed slice, changed files, commands actually run and results, blocker, exact next action and deployment state. Do not copy the transcript.

## Limits and honesty
Free-plan limits, models, tools and interface labels can change. A Skill cannot increase quotas or guarantee a fixed amount of work. Distinguish source changes, tests, build, deployed service and verified live behavior. Never claim deployment without verifying the actual destination.
