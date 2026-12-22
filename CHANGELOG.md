# Changelog

All notable architecture and documentation changes are recorded here. Dates use YYYY-MM-DD. This log records repository changes, not runtime validation.

## 1.1.0 — 2026-12-22

- Established one canonical authority for instruction precedence, overall QA statuses, and evidence levels.
- Replaced unweighted route selection with a weighted 100-point decision aid, explicit disqualification gates, and a low-score approval rule.
- Completed dedicated playbooks for motion graphics, sound design, and graphic assets.
- Added modality-specific QA checklists and aligned release-gate language.
- Expanded PROJECT_STATE and creative brief with route rationale, dependencies, measurable acceptance criteria, traceability, exceptions, and delivery manifest.
- Made project scaffolding modality-aware and Unicode-aware; missing templates now produce an explicit warning.
- Expanded project audit to check modality-specific files and required state sections.
- Expanded Skill audit to check required files, frontmatter, and repository-relative references.
- Expanded the acceptance suite from 8 to 12 scenarios.
- Clarified that all scripts perform static checks only and do not establish creative quality or runtime correctness.
- Added unit tests for all seven modality scaffolds, Unicode-safe project naming, overwrite protection, and acceptance-audit behavior.
- Added GitHub Actions CI for structural audits and scaffold tests.

## 1.0.0 — 2026-12-22

- Initial documented architecture with core Skill, decision framework, production references, templates, and starter audit scripts.
