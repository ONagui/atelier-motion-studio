# Quality Lab

The Quality Lab prevents polished-looking but incomplete work from being called finished.

## Status definitions

- **APPROVED:** every critical requirement was checked in the actual artifact and passed.
- **APPROVED WITH RESERVATIONS:** usable; only non-critical limitations remain and are disclosed.
- **REJECTED:** at least one critical requirement failed.
- **UNVERIFIED:** test access or evidence was insufficient.

Never use APPROVED when a required check was not run.

## Evidence levels

For each check, label the evidence:
- **NOT RUN:** no test was performed.
- **STATIC CHECK:** inspected source, structure, settings, or metadata without executing the result.
- **VISUAL/AUDIO REVIEW:** inspected the rendered output or playback.
- **RUNTIME TEST:** executed the website/app and interacted with it.
- **EXPORT VERIFIED:** opened or probed the final exported file and checked its properties.
- **USER ACCEPTED:** the user confirmed it meets the intended need.

Do not upgrade an evidence level without performing the corresponding action.

## Product film checklist

- [ ] Hook communicates intrigue/value immediately.
- [ ] Product identity, dimensions, color, labels, and logo remain consistent.
- [ ] Each shot has one clear purpose.
- [ ] Camera movement is motivated and readable.
- [ ] Lighting reveals materials without clipping key highlights.
- [ ] Screen direction and transitions preserve continuity.
- [ ] Text and logo are accurate, legible, and safe from distortion.
- [ ] Dialogue/music/effects are balanced.
- [ ] No obvious flicker, warping, morphs, broken frames, or temporal jumps.
- [ ] Duration, aspect ratio, frame rate, codec, and file playback are verified.

## Scroll experience checklist

- [ ] Story remains understandable without animation.
- [ ] Chapters map to explicit, testable scene states.
- [ ] No scroll hijacking or trapped navigation.
- [ ] Layout has no major shifts or overflow.
- [ ] Narrow and wide layouts checked.
- [ ] Keyboard navigation and visible focus checked.
- [ ] Reduced-motion preference respected.
- [ ] Loading, error, and no-WebGL fallbacks work.
- [ ] Touch and mouse interaction checked.
- [ ] Performance checked on a representative device.
- [ ] Contrast, semantic structure, labels, and alt text reviewed.
- [ ] No console/build errors remain, if tools permit inspection.

## Video edit checklist

- [ ] No accidental gaps, black frames, frozen frames, or clipped shots.
- [ ] Reframing preserves important subjects and text.
- [ ] Dialogue, music, and effects are balanced.
- [ ] Captions match speech and stay inside safe areas.
- [ ] Color and exposure are reasonably consistent.
- [ ] Export plays through to the end.
- [ ] Dimensions, frame rate, duration, and codec are verified.

## Code and delivery checklist

- [ ] Dependencies and referenced assets are present.
- [ ] No placeholder links or missing assets remain.
- [ ] Build/console errors checked when runtime access exists.
- [ ] Main interaction tested with actual input.
- [ ] Responsive and fallback states tested.
- [ ] Editable sources and outputs are organized.
- [ ] README or handoff explains how to run/use the result.

## Scoring rubric

Score only relevant dimensions from 0–10:
- 0–2: unusable or fundamentally misses the brief.
- 3–4: major weaknesses; substantial rework required.
- 5–6: partially successful; noticeable issues remain.
- 7–8: solid and usable; limited issues.
- 9: excellent; only minor, clearly identified compromises.
- 10: exceptional against explicit criteria, all critical checks passed, and no meaningful known compromise.

A score is an expert assessment, not proof of testing. Explain every score below 8. A 10 requires strong evidence and must never be awarded solely from a plan, prompt, code snippet, or screenshot.

## Evidence log template

| Requirement/check | Evidence level | Environment/tool | Result | Issue / evidence |
|---|---|---|---|---|
| | NOT RUN | | | |

## Correction protocol

1. List all failed or uncertain checks.
2. Rank by impact on the user's goal, then by effort.
3. Fix the three highest-impact issues.
4. Re-run affected checks only; do not claim unrelated checks passed.
5. Stop after three focused correction passes and report remaining issues.

## Final QA report

Include:
- Overall status.
- Dimension scores and brief rationale.
- Critical requirements passed/failed/unverified.
- Exact tests performed and environment.
- Known limitations and risks.
- Exact next action, if any.
