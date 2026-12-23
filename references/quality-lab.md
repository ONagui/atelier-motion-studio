# Quality Lab

This file supplies checklists and scoring guidance. Canonical overall statuses and evidence levels are defined in decision-and-delivery-framework.md; this document does not redefine them.

## Status gate

Apply the canonical status decision and evidence vocabulary in `decision-and-delivery-framework.md`. This document intentionally does not restate those definitions. If a checklist or report conflicts with the framework, the framework prevails.

## Product film
- [ ] Hook communicates intrigue/value promptly.
- [ ] Product identity matches supplied evidence.
- [ ] Every shot has a clear purpose.
- [ ] Camera movement is motivated/readable.
- [ ] Lighting reveals material without losing important detail.
- [ ] Screen direction/transitions preserve continuity.
- [ ] Text/logo are accurate and legible.
- [ ] Dialogue/music/effects are balanced.
- [ ] No obvious flicker, warping, morphs, broken frames, temporal jumps.
- [ ] Duration, aspect, frame rate, codec, playback verified.

### Product-film compositing
- [ ] Product plate and environment agree in perspective, scale, exposure, and light direction.
- [ ] Contact shadows/reflections support the scene rather than contradicting it.
- [ ] Alpha edges, premultiplication, grain, and motion blur checked over light and dark backgrounds.
- [ ] Representative still and motion sample reviewed before full render.

## Scroll experience
- [ ] Story understandable without animation.
- [ ] Chapters map to explicit states.
- [ ] No scroll hijacking or trapped navigation.
- [ ] No major layout shift/overflow.
- [ ] Narrow and wide layouts checked.
- [ ] Keyboard navigation and visible focus checked.
- [ ] Reduced motion respected.
- [ ] Loading, error, no-WebGL fallbacks work.
- [ ] Touch and mouse interaction checked.
- [ ] Performance checked on representative device.
- [ ] Contrast measured for default, hover, focus, and text-over-image states; WCAG target sizes checked.
- [ ] Keyboard order, focus visibility, 200% zoom/reflow, reduced-motion, captions/transcript, and flash risk reviewed as applicable.
- [ ] Core Web Vitals and transfer budgets measured on a representative device; lab and field evidence distinguished.
- [ ] Build/console errors checked where possible.

## Video edit
- [ ] No accidental gaps, black/frozen frames, clipped shots.
- [ ] Reframing preserves important subjects/context.
- [ ] Dialogue/music/effects balanced.
- [ ] Captions match speech and stay in safe areas.
- [ ] Color/exposure continuity and source-to-output color transform acceptable.
- [ ] SDR/HDR, primaries, transfer function, range, bit depth, and output tags checked when relevant.
- [ ] Full export plays through to end.
- [ ] Dimensions, frame rate, duration, codec/container, audio, and playback compatibility verified.

## Motion graphics
- [ ] Reading order/hierarchy clear without motion.
- [ ] Motion communicates meaning/state.
- [ ] Text readable at final display size.
- [ ] Easing/timing consistent.
- [ ] Safe areas, clipping, contrast, line breaks checked.
- [ ] Reduced-motion/static alternative exists when appropriate.
- [ ] Editable source and export inventoried.
- [ ] Timing map and frame rate are consistent; thin strokes, alpha edges, motion blur, and temporal shimmer checked in playback.

## Sound
- [ ] Defect diagnosed before processing; untouched source preserved.
- [ ] Processed audio A/B compared at matched perceived level.
- [ ] Noise-reduction, gating, EQ, and compression artifacts checked for speech damage.
- [ ] Irrecoverable source limitations disclosed; no promise of perfect restoration.
- [ ] Dialogue intelligibility preserved where relevant.
- [ ] No unintended clipping, clicks, abrupt cuts/tails.
- [ ] Music/effects do not mask critical speech.
- [ ] Mono compatibility checked where relevant.
- [ ] Listening devices/conditions recorded.
- [ ] Loudness/peak compliance claimed only with known target and measurement.
- [ ] Source/session/master distinguished.

## Graphic assets
- [ ] Screen versus print destination established before authoring.
- [ ] Print dimensions, bleed, trim, safe area, and vendor profile verified where supplied.
- [ ] CMYK conversion is based on a destination profile, not a guessed universal preset.
- [ ] Fonts, linked-image resolution, overprint/knockout, and PDF preflight checked where applicable.
- [ ] Canvas dimensions/use correct.
- [ ] Hierarchy/legibility checked at actual size.
- [ ] Contrast/safe areas acceptable.
- [ ] Fonts/assets present and licensed for intended use.
- [ ] Color mode/profile/transparency correct; wide-gamut/HDR assets transformed intentionally.
- [ ] Editable source and exports inventoried separately.

## Software product engineering

- [ ] User roles, journeys, scope, and observable acceptance criteria are explicit.
- [ ] Existing repository and baseline tests/build were inspected before edits; existing failures are recorded.
- [ ] Core journeys work end-to-end in the running application, not only in a mockup or disconnected frontend.
- [ ] Domain calculations, financial metrics, date ranges, currency, rounding, and empty/boundary cases match approved examples.
- [ ] Data model, migrations, constraints, ownership, retention, and backup/restore approach are documented.
- [ ] Authentication and server-side authorization are checked for every protected operation and role; denied access is tested.
- [ ] Input validation, output encoding, safe database access, session/cookie handling, secrets, errors, and dependency risks are reviewed.
- [ ] No real secrets or sensitive user/company data are committed or exposed in logs/client code.
- [ ] Loading, empty, success, validation, permission-denied, network-error, and recovery states are usable.
- [ ] Responsive layouts, keyboard operation, focus, labels, contrast, and reduced motion are reviewed.
- [ ] Unit/integration/end-to-end tests run where applicable; exact commands and outcomes are recorded.
- [ ] Production build/startup is checked; no unresolved critical console/server errors.
- [ ] Deployment target, domain/TLS, environment variables, database, backup, rollback, and cost/ownership are addressed.
- [ ] Live deployment is claimed only after publication and verification of the actual URL and critical journeys.
- [ ] README/setup/run/test/build/deploy instructions reproduce the delivered state.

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
