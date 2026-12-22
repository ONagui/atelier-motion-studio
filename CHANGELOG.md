# Changelog

All notable architecture and documentation changes are recorded here. Dates use YYYY-MM-DD. This log records repository changes, not runtime validation.

## 1.2.0 — 2026-12-22

- Added explicit modality activation triggers, exclusions, and hybrid-selection rules to SKILL.md.
- Added reproducible, conditional starting parameters for FFmpeg, Blender, contrast, captions, motion, audio measurement, and web performance.
- Added a worked project example with route scoring, traceable acceptance criteria, QA state, and delivery manifest.
- Strengthened project audit to require a populated Critical criterion, validate every declared hybrid secondary stream, and require meaningful final-output/QA manifest fields when delivery is marked complete.
- Added explicit hybrid integration planning and optional per-modality secondary workstream scaffolds.
- Fixed automatic Primary modality population in generated creative briefs and added secondary workstreams to PROJECT_STATE.
- Strengthened Skill audit with semantic definition checks and broader repository-path validation.
- Removed duplicated canonical status/evidence definitions from Quality Lab and reordered the acceptance suite scoring rubric after all scenarios.
- Added an MIT license for repository code/documentation; third-party asset rights remain separate.
- Updated Claude setup guidance using official Anthropic Help Center pages checked on 2026-12-22.
- Expanded tests for critical criteria, completed-delivery manifest requirements, hybrid workstreams, and brief population.

Validation scope: automated checks remain structural/scaffold tests. They do not validate creative output, rendering, runtime behavior, accessibility on target devices, or licensing of supplied assets.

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
