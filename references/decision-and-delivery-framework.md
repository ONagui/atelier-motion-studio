# Decision, Exception & Delivery Framework

This document is the operational authority for choosing a production route, resolving instruction conflicts, handling exceptions, and defining complete handoffs. Use only the sections relevant to the requested deliverable.

## 1. Instruction precedence

When instructions or references appear to conflict, resolve them in this order:

1. Platform/system safety, law, permissions, privacy, and tool policies.
2. The user's latest explicit requirements and approved project decisions.
3. The core operating contract in `SKILL.md`.
4. This framework for decision logic, exception handling, and delivery contracts.
5. The relevant modality playbook in `production-playbooks.md`.
6. Craft guidance in `advanced-craft-standards.md`.
7. Tool-specific guidance in `free-toolchain.md`.
8. QA criteria in `quality-lab.md` and scenario prompts in `test-suite.md`.

This order does not mean lower documents are optional: consult the applicable guidance. It means a narrower, higher-priority constraint wins over a broad recommendation. Never override safety, rights, privacy, or an explicit user constraint for visual polish.

If two user-approved project decisions conflict, do not silently choose. Identify the conflict and ask one focused question if it changes the deliverable. Otherwise preserve the latest clearly approved decision and record the assumption.

## 2. Production route decision

Choose the least complex route that can satisfy the brief at the required quality.

### Gate A — Define the outcome
Write, in one compact block:
- requested artifact and destination;
- audience and single takeaway;
- required interactions or visual moments;
- output format/specifications;
- must-haves, exclusions, budget, deadline, hardware, privacy and rights constraints;
- what must be editable or handed over.

Separate facts, assumptions, and unknowns. Do not invent product specifications, brand assets, footage, user permissions, or platform requirements.

### Gate B — Classify the work
Select one primary route; add a secondary route only when it solves a real dependency.

| Route | Choose when | Avoid when |
|---|---|---|
| Native/local production | Exact control, privacy, repeatability, or no-credit workflow matters | Required local software/hardware is unavailable |
| Generative media | A specific shot or asset benefits from synthesis and the user has an authorized available tool | Exact text, product geometry, continuity, or guaranteed output is essential |
| Hybrid | Generated elements need precise editing, typography, compositing, or sound | Tool handoffs add more complexity than value |
| Code-first web | Interaction, responsiveness, semantics, and maintainability matter | User only needs a static visual |
| CSS/SVG/2D | The story can be communicated clearly without real-time 3D | Real 3D motion is essential to the concept |
| 3D scene/webGL | Spatial depth or object manipulation materially improves understanding | Target hardware, accessibility, or loading budget cannot support it |
| Manual handoff | The active environment cannot create or export the artifact | A suitable connected/local tool is actually available |

### Gate C — Score route fit
Rate each candidate route 0–2 on:
- brief fidelity;
- visual/functional quality potential;
- tool availability and cost;
- target-device/hardware fit;
- privacy/licensing confidence;
- editability and handoff;
- reliability and recovery options.

Choose the highest-scoring route. If routes tie, choose the simpler one. A zero on a non-negotiable constraint disqualifies that route. State only the decisive trade-off, not a long comparison.

### Gate D — Confirm dependencies
Before committing, list critical dependencies and classify each as NATIVE, CONNECTED, LOCAL, MANUAL, or UNAVAILABLE. Verify that the specific feature—not merely the app—is available, free within the intended use, compatible, and permitted. If a dependency is unavailable, switch route before promising the result.

## 3. Modality delivery contracts

A deliverable is complete only when its applicable contract is satisfied or each missing item is explicitly marked unavailable/not applicable.

### A. Product film / commercial
**Plan package**
- creative thesis, audience, takeaway, duration, aspect ratio and platform;
- product identity lock and unknowns;
- visual system: palette, environment, lighting, camera language, typography, sound;
- timed shot list with purpose, framing, movement, action, continuity and transition;
- asset/rights inventory and generation/capture route;
- edit, sound, end-card and export plan;
- fallback for any critical shot or unavailable generation tool.

**Source/production package when tools allow**
- organized source assets and editable project;
- prompts/capture notes tied to shot IDs;
- title/logo overlays kept editable;
- media and font/license notes;
- review render and final render kept distinct.

**Handoff**
- duration, dimensions, frame rate, container/codec, audio format and color assumptions;
- source vs rendered-file inventory;
- known visual defects and continuity compromises;
- playback/metadata evidence and exact status.

### B. Scroll-led interactive website
**Plan package**
- content outline that works without animation;
- 3–7 chapter/state map with normalized progress or explicit triggers;
- responsive wireframe and interaction specification;
- semantic content, keyboard path and reduced-motion behavior;
- target device/browser and performance budget;
- asset/dependency/license inventory;
- loading, error, no-WebGL and static fallbacks.

**Source package when tools allow**
- complete HTML/CSS/JS or documented framework project;
- pinned or bounded dependencies and no placeholder URLs;
- local/verified assets, configuration separated where useful;
- README with install/run/build/deploy instructions;
- accessible controls, visible focus and meaningful alternatives;
- cleanup for listeners, animation loops and GPU resources.

**Handoff**
- file tree, entry point, runtime requirements and commands;
- browser/device coverage and exact interactions checked;
- known limitations, performance observations and fallback behavior;
- deployment status distinguished from source creation.

### C. Video edit / motion design
**Plan package**
- source inventory: duration, dimensions, orientation, frame rate, audio and aspect ratio;
- paper edit or beat map: hook, context, progression, payoff, ending;
- timeline notes for cuts, titles, motion, transitions and sound;
- subject-safe and caption-safe regions for reframing;
- caption source and verification approach;
- export target and fallback if a source asset is unsuitable.

**Source/production package when tools allow**
- non-destructive project/timeline and linked assets;
- captions/subtitles as editable files when requested;
- audio layers and graphics kept separable where practical;
- review export distinct from final export.

**Handoff**
- dimensions, frame rate, duration, codec/container and audio format;
- project/source files vs final media inventory;
- caption, audio, crop, color and playback checks;
- unresolved sync, crop, source-quality or licensing issues.

### D. Sound / audio deliverable
- identify dialogue, music, effects and ambience as separate roles;
- state source and rights status for each layer;
- preserve intelligibility and avoid clipping or abrupt tails;
- specify sample rate, bit depth, channel layout and file format when relevant;
- distinguish subjective listening review from measured loudness compliance;
- identify the playback systems actually checked.

### E. Design assets / graphics
- define canvas dimensions, aspect ratio, color mode, intended use and safe areas;
- preserve editable vector/layered source where possible;
- document fonts, linked images and asset licenses;
- check legibility at actual display size and contrast;
- inventory exports and source files separately.

## 4. Exception taxonomy and response

Classify a blocker before changing the plan. Use one primary category and any relevant secondary category.

| Category | Examples | Required response |
|---|---|---|
| Capability | No renderer, editor, browser, filesystem, or export action | Mark unavailable; deliver the strongest complete plan/source handoff possible |
| Access/permission | Login, denied repository, missing authorization | Stop; explain the permission boundary; request only the required user action |
| Budget/quota | Paid feature, exhausted credits, usage cap | Do not bypass; switch to a viable free/local/manual route |
| Compatibility | Unsupported codec, browser API, OS, file type | Preserve originals; convert a copy or choose a compatible format |
| Resource/performance | RAM, GPU, storage, render time, mobile limits | Reduce resolution/complexity, proxy, lazy-load, simplify, or change route |
| Source/asset | Missing, corrupt, low-resolution, inconsistent, unlicensed asset | Identify the exact gap; do not fabricate; request replacement or use a disclosed substitute |
| Quality/ambiguity | Unclear brief, distorted output, weak continuity, unreadable type | Isolate the defect; revise one variable; use a representative correction |
| External dependency | Remote URL, API, package, model, font, plugin unavailable | Verify availability and terms; pin/version or replace with a local/standard alternative |
| Safety/rights/privacy | Unsafe request, unclear media rights, sensitive client data | Do not proceed with the unsafe/unauthorized action; minimize exposure and explain safe boundary |

### Recovery sequence
1. Stop the failing operation; preserve successful work and originals.
2. Record the observed error or missing prerequisite without speculation.
3. Identify the smallest affected component.
4. Try one safe alternative that respects permissions, budget, and user constraints.
5. If blocked again, stop retrying unchanged steps; mark the item MANUAL or UNAVAILABLE.
6. Update the project state with the blocker, workaround, impact, and next action.

Never hide a downgrade. If the fallback changes the requested result materially, explain the trade-off and obtain approval before treating it as the chosen direction.

## 5. Acceptance criteria and traceability

Create a short acceptance table before substantial production:

| ID | Requirement | Priority | Planned evidence | Status |
|---|---|---|---|---|
| A1 | Observable user requirement | Critical / Important / Optional | Static / visual-audio / runtime / export / user acceptance | Not started |

Rules:
- Every critical requirement needs an observable acceptance criterion.
- Every critical criterion must map to an artifact, check, or explicit blocker.
- Do not use vague criteria such as "looks professional" without observable subcriteria.
- A requirement is not complete because it appears in a plan.
- Record deviations and obtain approval when a critical requirement changes.

## 6. Delivery manifest

For every substantial handoff, include a concise manifest:

| Item | Required information |
|---|---|
| Deliverable | Exact file/path or verified link; never infer a path |
| Source | Editable project/source files, or state why absent |
| Output | Format and relevant technical specifications |
| Dependencies | Versions, assets, fonts, services, licenses, setup |
| Evidence | Checks performed and evidence level |
| Status | APPROVED / APPROVED WITH RESERVATIONS / REJECTED / UNVERIFIED |
| Limitations | Known defects, unsupported features, unverified assumptions |
| Next action | One exact user or production action, if any |

Use exact filenames and verified locations. Never call a source project a rendered export, a preview a final, or a deployment a local build.

## 7. Scope control

- Keep one primary deliverable and a small number of milestones.
- Do not add effects, frameworks, dependencies, or assets without a clear benefit.
- Prioritize critical correctness, clarity, and usability before polish.
- After three focused correction passes, summarize remaining trade-offs instead of looping indefinitely.
- If the user changes the brief, preserve prior approved work and update only affected criteria.
