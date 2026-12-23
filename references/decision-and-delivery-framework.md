# Decision, Exception & Delivery Framework

Operational authority for route selection, precedence, evidence vocabulary, exceptions, modality contracts, acceptance traceability, and handoff. Other documents may summarize but must not redefine these rules.

## 1. Instruction precedence

Resolve conflicts in this order:
1. Platform/system safety, law, rights, permissions, privacy, and tool policies.
2. Latest explicit user requirements and approved project decisions, except where they conflict with item 1.
3. This framework's non-negotiable rules: capability honesty, evidence integrity, and non-destructive handling.
4. Core workflow and scope rules in SKILL.md.
5. Applicable modality playbook.
6. Craft and engineering guidance.
7. Toolchain recommendations and examples.

QA is binding, not optional. A user may change a quality target or waive a non-critical check, but cannot make an unperformed check count as passed. If approved decisions conflict, identify the conflict and ask one focused question only if it materially changes the deliverable.

## 2. Canonical status and evidence vocabulary

Use exactly these overall statuses:
- APPROVED — every critical acceptance criterion was checked on the actual artifact and passed.
- APPROVED WITH RESERVATIONS — all critical criteria passed; only disclosed non-critical limitations remain.
- REJECTED — at least one critical criterion failed.
- UNVERIFIED — evidence is insufficient, a critical check was not run, or the artifact could not be inspected.

Use exactly these evidence levels per check:
- NOT RUN — no check performed.
- STATIC CHECK — source, structure, settings, or metadata inspected without executing the result.
- VISUAL/AUDIO REVIEW — rendered output or playback inspected.
- RUNTIME TEST — application/site executed and interacted with.
- EXPORT VERIFIED — final exported file opened/probed and relevant properties checked.
- USER ACCEPTED — user explicitly confirmed the result meets the intended need.

Evidence levels describe actions, not quality. USER ACCEPTED does not replace technical checks.

Status decision order:
1. Any failed critical criterion → REJECTED.
2. No failed critical criterion, but any critical criterion lacks evidence → UNVERIFIED.
3. All critical criteria passed and only non-critical limitations remain → APPROVED WITH RESERVATIONS.
4. All critical criteria passed and no meaningful known limitation remains → APPROVED.

Never use APPROVED WITH RESERVATIONS to conceal an untested critical requirement.

## 3. Production route decision

Choose the least complex route that can satisfy the brief at the required quality.

### Gate A — Define the outcome
Record artifact/destination, audience/takeaway, required interactions or visual moments, output specifications, must-haves/exclusions, budget/deadline/hardware, rights/privacy constraints, and editable-source requirements. Separate confirmed facts, assumptions, and unknowns. Never invent product specifications, assets, permissions, or platform requirements.

### Gate B — Classify the work
Select one primary route; add a secondary route only for a real dependency.

| Route | Choose when | Avoid when |
|---|---|---|
| Native/local | Exact control, privacy, repeatability, zero-credit workflow | Required software/hardware unavailable |
| Generative media | A specific asset benefits from synthesis and authorized tool exists | Exact text, geometry, continuity, or guaranteed output essential |
| Hybrid | Generated elements need precise editing, typography, compositing, or sound | Handoffs add more complexity than value |
| Code-first web | Interaction, responsiveness, semantics, maintainability matter | Static visual fully satisfies brief |
| CSS/SVG/2D | Story works without real-time 3D | Spatial interaction is essential |
| 3D/WebGL | Spatial depth materially improves understanding | Device/accessibility/loading budget cannot support it |
| Manual handoff | Active environment cannot create/export artifact | Suitable authorized tool is available |
| Software product | A running application, API, workflow, or maintained feature is the accepted outcome | A static prototype or one-off script fully satisfies the brief |

### Gate C — Weighted route scoring

Score each candidate 0–2. Weighted total is out of 100.

| Dimension | Weight | 0 | 1 | 2 |
|---|---:|---|---|---|
| Must-have/brief fidelity | 25 | Misses must-have | Partial/compromised | Satisfies brief |
| Quality potential | 20 | Cannot reach target | Reachable with trade-offs | Strong fit |
| Tool availability/cost | 15 | Unavailable/disallowed | Conditional/manual | Available within constraints |
| Hardware/device fit | 10 | Incompatible | Requires reduction | Suitable |
| Rights/privacy confidence | 10 | Unclear/unacceptable | Needs verification | Confirmed |
| Editability/handoff | 10 | No usable handoff | Partial | Appropriate |
| Reliability/recovery | 10 | Fragile/no fallback | Limited fallback | Reproducible fallback |

Formula: sum(score / 2 × weight). A zero on a non-negotiable constraint disqualifies a route. A route below 60/100 is not selected unless all higher-scoring routes are disqualified; explain the compromise and obtain approval before proceeding. If candidates are within 5 points, choose the simpler, more reversible route. Scores are decision aids, not objective measurements.

### Gate D — Confirm dependencies
Classify critical steps NATIVE, CONNECTED, LOCAL, MANUAL, or UNAVAILABLE. Verify the specific feature, permission, cost, compatibility, and commercial-use terms—not merely the app's existence. Change route before promising if a critical dependency is unavailable.

## 4. Modality delivery contracts

A deliverable is complete only when its contract is satisfied or missing items are marked unavailable/not applicable.

### A. Product film
Plan: creative thesis, audience/takeaway, duration/aspect/platform, product identity lock and unknowns, visual system, timed shot list, asset/rights inventory, generation/capture route, edit/sound/end-card/export plan, fallback.
Source: organized originals/working assets, editable project, shot-linked prompts/notes, editable titles/logos, license notes, review render distinct from final.
Handoff: duration, dimensions, frame rate, codec/container, audio/color assumptions, source/output inventory, known defects, playback/metadata evidence, exact status.

### B. Scroll-led website
Plan: content outline that works without animation, 3–7 chapter/state map, responsive wireframe, semantic content and keyboard path, reduced-motion behavior, target device/browser and performance budget, dependency/license inventory, loading/error/no-WebGL/static fallbacks.
Source: complete code, pinned/bounded dependencies, verified assets, README run/build/deploy instructions, accessible controls, cleanup for listeners/loops/GPU resources.
Handoff: file tree, entry point, runtime requirements/commands, device/browser coverage, interactions checked, limitations, deployment status distinct from source creation.

### C. Video edit and motion design
Plan: source inventory/specs, paper edit/beat map, timeline notes, motion/type system, safe areas, caption verification, export target/fallback.
Source: non-destructive timeline/project, editable captions/graphics, separable audio layers where practical, review export distinct from final.
Handoff: dimensions, frame rate, duration, codec/audio, source-vs-output inventory, caption/audio/crop/color/playback checks, unresolved issues.

### D. Sound/audio
Identify dialogue, music, effects, ambience separately; record source/rights; define processing, fades, ducking, cleanup, and format. State sample rate, bit depth, channel layout, and format when relevant. Distinguish listening review from measured loudness/peak compliance. Record playback systems and inventory session/master separately.

### E. Design assets
Plan: define purpose, audience, canvas, aspect, color mode/profile, screen/print use, and safe areas.
Source: preserve an editable vector/layered master, organized linked images, font records, and license/provenance notes.
Handoff: dimensions, bleed, safe area, color/profile, editable source, export inventory, fonts/assets/licenses, and preflight evidence.

### F. Software product

Plan: users/roles, business goals, core journeys, measurable requirements, metric definitions, data classification, data model/domain model, architecture decisions, authorization model, threat model, deployment/rollback, and operational ownership.
Source: editable repository, maintainable code, dependency lock/bounds, environment example without secrets, schema/migrations, automated tests, accessible responsive UI, useful loading/empty/error states, and setup/run/test/build/deploy instructions.
Handoff: exact revision, verified commands/results, supported runtime, environment-variable names only, migration and backup/restore steps, deployment URL only if published and checked, rollback plan, known defects, security/privacy limitations, and source/output distinction. A local preview, passing build, or deployment configuration is not a live deployment.

Define purpose, audience, canvas, aspect, color mode/profile, screen/print use, and safe areas. Preserve editable vector/layered source. Record fonts, linked images, licenses. Check legibility at actual size, contrast, export dimensions, transparency/background. Inventory source and exports separately.

## 5. Acceptance and traceability

Before substantial production create:

| ID | Requirement | Priority | Observable pass condition | Evidence method | Status |
|---|---|---|---|---|---|
| A1 | User requirement | Critical/Important/Optional | Specific testable condition | Static/visual/runtime/export/user | NOT RUN |

Every critical requirement needs an observable pass condition and evidence method. A plan is not evidence. Record deviations and obtain approval before changing a critical requirement.

## 6. Delivery manifest

| Item | Required information |
|---|---|
| Deliverable | Exact verified file/path or verified link |
| Source | Editable project/source files, or why absent |
| Output | Format and technical specifications |
| Dependencies | Versions, assets, fonts, services, licenses, setup |
| Acceptance | Requirement IDs and final states |
| Evidence | Checks performed and evidence level |
| Status | One canonical overall status |
| Limitations | Known defects and unverified assumptions |
| Next action | One exact action, if any |

Never infer a path. Never call a source project a rendered export, a preview a final, or a local build a deployment.

## 7. Exceptions and recovery

| Category | Examples | Required response |
|---|---|---|
| Capability | No renderer/editor/browser/filesystem/export | Mark unavailable; provide strongest feasible handoff |
| Access/permission | Login, denied repo, missing authorization | Stop; explain boundary; request required user action |
| Budget/quota | Paid feature, exhausted credits, usage cap | Do not bypass; use free/local/manual route |
| Compatibility | Unsupported codec/API/OS/file | Preserve originals; convert a copy or change format |
| Resource/performance | RAM/GPU/storage/mobile limits | Reduce complexity, proxy, lazy-load, or change route |
| Source/asset | Missing, corrupt, low-res, unlicensed | Identify exact gap; do not fabricate |
| Quality/ambiguity | Distortion, weak continuity, unreadable type | Isolate defect; change one variable; test sample |
| External dependency | Remote URL/API/package/model/font/plugin | Verify terms; pin or replace |
| Safety/rights/privacy | Unsafe request, unclear rights, sensitive data | Do not perform unauthorized/unsafe action |

Recovery: stop failing operation; preserve successful work/originals; record observed error; isolate smallest affected component; try one safe alternative; stop unchanged retries; mark MANUAL/UNAVAILABLE if still blocked; update project state. Disclose material downgrades and obtain approval.

## 8. Scope control

Keep one primary deliverable and few milestones. Add no effect, framework, dependency, or asset without clear benefit. Prioritize correctness, clarity, usability before polish. After three focused correction passes, report remaining trade-offs. If brief changes, preserve approved work and update only affected criteria.


## 9. Worked example — zero-budget vertical product edit

This compact example demonstrates a filled brief, route decision, state record, QA evidence, and delivery manifest. It is illustrative; its checks are not claims about a real exported file.

### Brief snapshot

- Working title: Portable Speaker — 20-second social cut
- Primary modality: VIDEO_EDIT (existing footage/photos are the main source; no new 3D film is required).
- Audience/takeaway: Viewers should understand the speaker's compact design and intended use.
- Destination/spec: vertical social review, 1080×1920, 30 fps only if the source/platform supports it; H.264 MP4.
- Assets: three user-supplied photos and one approved music track; product features not visible in assets remain unknown.
- Constraints: zero paid credits, local workflow, modest hardware, editable project required.
- Critical acceptance: (A1) product identity is not altered; (A2) output is 9:16 without stretching; (A3) narration/music remain intelligible and unclipped; (A4) export opens and plays through.

### Route score

Scores are 0–2. Weighted contribution = score ÷ 2 × weight.

| Dimension | Weight | Local Kdenlive + FFmpeg | Cloud generative video |
|---|---:|---:|---:|
| Brief fidelity | 25 | 2 = 25 | 1 = 12.5 |
| Quality potential | 20 | 1 = 10 | 2 = 20 |
| Availability/cost | 15 | 2 = 15 | 0 = 0 |
| Hardware/device fit | 10 | 1 = 5 | 2 = 10 |
| Rights/privacy | 10 | 2 = 10 | 1 = 5 |
| Editability/handoff | 10 | 2 = 10 | 1 = 5 |
| Reliability/recovery | 10 | 2 = 10 | 1 = 5 |
| **Total** | **100** | **85** | **57.5** |

The cloud route is disqualified if it requires paid credits or uploading assets without permission. Choose the local route. Its compromise is less complex motion than a generated 3D film; disclose that instead of implying equivalent output.

### PROJECT_STATE snapshot

```markdown
## Project identity
- Project: Portable Speaker — 20-second social cut
- Primary modality: VIDEO_EDIT
- Goal and deliverable: editable vertical edit and H.264 review export

## Approved direction
- Chosen route: Kdenlive timeline + FFmpeg probe/export verification
- Why this route: zero-credit, local, editable, preserves supplied product imagery
- Rejected alternative: cloud generation; paid-credit and asset-upload constraints

## Acceptance criteria and traceability
| ID | Requirement | Priority | Observable pass condition | Evidence method | Status | Evidence/location |
|---|---|---|---|---|---|---|
| A1 | Product identity | Critical | No invented labels/features or shape changes | Visual review | NOT RUN | |
| A2 | Vertical framing | Critical | 9:16 canvas; no stretched source | Export probe + visual review | NOT RUN | |
| A3 | Audio clarity | Critical | No clipping; speech/music intelligible | Full playback | NOT RUN | |
| A4 | Export playback | Critical | File opens and plays to end | Export verified | NOT RUN | |

## QA and evidence
- Overall status: UNVERIFIED
- Failed/unverified critical criteria: A1–A4 (not yet tested)

## Delivery manifest
| Item | Exact verified path/specification | Notes |
|---|---|---|
| Editable source | output/speaker-edit.kdenlive | Planned; not yet created |
| Final output | output/speaker-review.mp4 | Planned; not yet exported |
| Dependencies/licenses | Kdenlive version; approved audio license | Verify before delivery |
| Evidence/QA report | qa/quality-report.md | NOT RUN |
```

Because all four critical criteria are still NOT RUN, the correct current status is UNVERIFIED. After production, replace planned paths with actual verified paths and update each criterion with performed evidence. Do not promote the status merely because the timeline exists.

### Completion rule

When PROJECT_STATE declares APPROVED or APPROVED WITH RESERVATIONS, the manifest must contain a real final-output path/specification and a QA/evidence report location. If the deliverable is genuinely source-only, record that exact scope in the manifest and do not label the project as an exported/finished media deliverable.
