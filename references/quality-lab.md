# Quality Lab — common gates

The decision framework owns canonical status and evidence definitions. Modality checklists are in `references/qa/`.

## Status gate

Apply the canonical status decision and evidence vocabulary in `decision-and-delivery-framework.md`. This document intentionally does not restate those definitions. If a checklist or report conflicts with the framework, the framework prevails.

## Code and delivery
- [ ] Dependencies/referenced assets present.
- [ ] No placeholder links/missing assets.
- [ ] Build/console errors checked where runtime access exists.
- [ ] Main interaction tested with actual input.
- [ ] Responsive/fallback states tested.
- [ ] Sources and outputs organized.
- [ ] Run/use instructions present.

## Scoring

- 0–2: unusable or fundamentally misses brief.
- 3–4: major weaknesses; substantial rework.
- 5–6: partly successful; noticeable issues.
- 7–8: solid and usable; limited issues.
- 9: excellent; only minor identified compromises.
- 10: exceptional against explicit criteria; all critical checks passed; no meaningful known compromise.

A score is an expert assessment, not proof of testing. Explain every score below 8. Never give 10 solely from a plan, prompt, source snippet, or screenshot when acceptance criteria require execution/export review.

## Evidence log

| Requirement ID | Check | Evidence level | Environment/tool | Result | Issue/evidence |
|---|---|---|---|---|---|
| | | NOT RUN | | | |

## Correction protocol

1. List failed and uncertain checks.
2. Rank by user impact, then effort.
3. Fix three highest-impact issues.
4. Re-run affected checks only.
5. Stop after three focused passes and disclose remaining issues.

## Final QA report

Include overall status; criterion IDs/results; dimension scores/rationale; exact checks/environment; known limitations/risks; one exact next action.
