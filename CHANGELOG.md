# Changelog

All notable architecture and documentation changes are recorded here. Dates use YYYY-MM-DD. This log records repository changes, not runtime validation.

## 2.0.0 — 2026-12-23

- Refocused Atelier Motion Studio on six creative modalities plus creative HYBRID; removed operational software engineering from its activation scope.
- Created independent Atelier Software Engineering Skill with its own engineering workflow, QA, evidence contract and templates.
- Split production playbooks and modality QA into one file per modality; retained shared recovery/parameter and common QA references separately.
- Added explicit SCROLL_WEB versus operational-software boundary examples.
- Added Portuguese and English activation phrases.
- Added QUICK/STANDARD/DEEP output budgets without sacrificing complete deliverables, code, evidence or safety information.
- Added a maximum-15-line resume checkpoint protocol for milestones, long operations and likely usage exhaustion.
- Added separate minimal Claude Custom Skill ZIP packaging, package-integrity tests and CI artifact upload.
- Removed software-only scaffolding fields and requirements from the creative project scaffold.
- Preserved the motion-pattern library and creative QA depth while enabling selective loading.

Validation scope: repository static audit, scaffold tests and package-integrity tests in CI. No Claude runtime, creative output, software runtime or deployment is certified by these checks.

## 1.9.0 — 2026-12-23

- Added SOFTWARE_PRODUCT as a seventh primary/secondary modality for complete web, desktop, mobile, API, and internal business applications.
- Added a repository-first engineering playbook covering product discovery, architecture, data modeling, complete vertical slices, automated testing, security/privacy, UI quality, deployment, rollback, and operations.
- Added software delivery and QA contracts, including server-side authorization, financial/business-rule validation, reproducible setup, test/build evidence, and truthful live-deployment verification.
- Added free-first software stack selection guidance without prescribing a fashionable fixed stack.
- Extended creative brief and PROJECT_STATE templates for users/roles, business rules, architecture, security, tests, deployment, and rollback.
- Added software-product project scaffolding and project-audit requirements, with automated tests for the new scaffold.
- Expanded the manual behavior suite from 24 to 28 scenarios, covering enterprise delivery, repository-first regression control, security/privacy, and deployment honesty.
- Extended static semantic traceability checks to include the seventh modality.
- Preserved the existing architecture and token-economy modes; no separate security modality or new governance layer was added.

Validation scope: static documentation/semantic audit and scaffold tests only. The 28 behavior scenarios remain manual; no Claude runtime behavior, production deployment, security certification, or software-product quality is certified by CI.

## 1.8.0 — 2026-12-23

- Rebuilt the core Skill around QUICK / STANDARD / DEEP context modes, progressive disclosure, targeted reference loading, concise outputs, and compact project-state updates.
- Reduced and simplified Claude Project Instructions so project setup does not duplicate the full operating manual.
- Updated Claude Free guidance against current Anthropic documentation: Skills availability, required capability toggle, Free Project limit, usage factors, and practical quota-aware workflow.
- Added a categorized motion pattern library spanning transform/timing, reveals, paths, typography, shape/vector, 2D/2.5D, camera/3D, product, character, particles, simulation, UI/scroll, data, transitions, and loops.
- Added falsifiable manual scenarios for token-efficient Free-plan operation and purposeful animation-pattern selection.
- Extended static audit checks for context modes, animation-family coverage, Claude Free guidance, and the new scenarios.
- Preserved the six modalities and existing file/governance architecture; no new files or modality were added.

Validation scope: repository static audit and scaffold tests only. The 24 behavior scenarios remain manual; no Claude runtime behavior, creative output quality, or quota reduction percentage is certified.

## 1.7.0 — 2026-12-22

- Centralized specialized craft procedures in the modality playbooks, removing a competing duplicate checklist from advanced-craft standards.
- Deepened compositing guidance with a defined plate-match order, purposeful render-pass/AOV use, alpha-edge inspection, and temporal continuity checks.
- Added simulation guidance for scale, collision/solver setup, staged caching, reproducible re-renders, and controlled fallbacks.
- Expanded audio finishing guidance to distinguish mix decisions, mono/phase checks, sample peak versus true peak, and measured target compliance.
- Added identity-system guidance for reusable tokens, logo variants, typography, color, real-use applications, and asset provenance.
- Strengthened skill_audit.py with section-level semantic checks across each modality's playbook, QA checklist, delivery contract, and mapped behavior scenario; added README/CHANGELOG version-parity validation.
- Kept the existing file set, six modalities, and governance structure; no new modality or process layer was introduced.

Validation scope: static semantic-contract checks and scaffold tests only. They do not establish model runtime behavior, actual compositing/simulation/mix quality, or independent evaluator scores. The 22 behavior scenarios remain manual.

## 1.6.0 — 2026-12-22

- Corrected the SKILL.md main section sequence from 1–5, 10–15 to a contiguous 1–11.
- Extended skill_audit.py to fail on missing, duplicate, or out-of-order main section numbers.
- Added a guard that the core points to the decision framework as the canonical authority and does not redefine overall QA statuses.
- Reduced repeated delivery-manifest and PROJECT_STATE field lists in the core; the framework and state template remain authoritative.
- Did not add files, modalities, or governance layers.

Validation scope: static audit and scaffold tests only. These checks verify editorial sequence and selected governance relationships; they do not prove full semantic consistency, Claude runtime behavior, or creative quality.


## 1.5.0 — 2026-12-22

- Compressed SKILL.md's modality sections into concise guardrails and delegated detailed execution procedures to the selected playbooks; reduced the core from 225 to 161 lines.
- Removed duplicated overall QA status definitions from SKILL.md so the decision framework remains the sole canonical authority.
- Upgraded the four newer modality examples (product film, motion graphics, sound, and graphic assets) into compact filled packets with brief, decision, PROJECT_STATE, acceptance/QA, and manifest fields.
- Made the activation-exclusion scenario explicitly falsifiable with a failure condition.
- Strengthened skill_audit.py to verify cross-document modality traceability across core, playbooks, QA checklists, delivery contracts, and behavior scenarios.
- Added semantic consistency checks for unique/contiguous scenario numbering, required Prompt/Expected/Fail-if sections, score maximum, and complete non-overlapping scoring bands.
- No new files, modalities, or governance layers were added.

Validation scope: repository static and scaffold tests only. These checks improve internal consistency but do not prove Claude's runtime behavior or creative output quality. All 22 model behavior scenarios remain manual.


## 1.4.0 — 2026-12-22

- Added compact worked examples for product film, standalone motion graphics, sound design, and graphic assets, completing example coverage across all six modalities.
- Added selective craft guidance for Blender compositing/alpha handling, frame-based motion timing and temporal artifacts, defect-led audio restoration, and color-managed print/screen asset delivery.
- Expanded modality QA with compositing, temporal, audio-restoration, and print-preflight checks.
- Expanded the manual behavior suite from 18 to 22 scenarios, covering product-film identity/compositing, motion hierarchy, audio-restoration limits, and print color handoff.
- Strengthened the static Skill audit to check all six modality examples, selected technical anchors, and all 22 manual scenarios.
- Kept the architecture single-source and file count unchanged; no new modality or governance layer was introduced.

Validation scope: static/documentation and repository tests only. The 22 Claude behavior scenarios remain manual and have not been executed by this commit; no runtime creative output is certified.


## 1.3.0 — 2026-12-22

- Tightened Skill frontmatter activation language with explicit substantial-deliverable triggers and exclusions.
- Added an activation gate and context-budget priority to prevent full-workflow activation and unnecessary reference loading.
- Reworked Claude Project Instructions as a compact bootstrap that defers to repository references instead of duplicating their rules.
- Expanded free-toolchain guidance with Windows/macOS/Linux installation paths, version/build verification, Kdenlive and Shotcut project setup, codec/container decisions, and HDR/color-management safeguards.
- Added measurable WCAG 2.2 accessibility checks and a clearly labeled example mobile performance budget using Core Web Vitals.
- Added compact worked examples for a scroll-led microsite and a true multi-deliverable hybrid project.
- Expanded Quality Lab checks for keyboard, zoom/reflow, motion, media captions, web performance, and color/HDR output.
- Expanded the manual behavior suite from 12 to 18 scenarios, adding activation exclusions, modality boundaries, hybrid acceptance, scroll fallback/performance, OS/editor configuration, and HDR preservation.
- Strengthened structural audit to check activation wording, technical sections, worked examples, all 18 scenarios, and scoring placement.

Validation scope: documentation and static structural checks only. Manual Claude behavior tests have not yet been executed; no runtime creative output is certified by this revision.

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
