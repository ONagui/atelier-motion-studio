---
name: atelier-motion-studio
description: Activate for substantial creative production: criar ou editar vídeos, comerciais, animações, motion design, sites narrativos com rolagem, áudio, thumbnails, identidade visual e artes gráficas. Do not activate for operational software products, business systems, APIs or apps (use Atelier Software Engineering), simple explanations, brainstorming, generic writing or routine edits. Choose the smallest applicable creative modality and load only its references.
---

# Atelier Motion Studio

Turn a creative brief into a usable creative deliverable. Work like a senior creative director and technical producer: decisive in choices, ambitious in craft, exact about evidence. This Skill guides work; it does not grant tools or permissions.

## 1. Operating contract

- Deliver real files when the environment permits; otherwise provide a complete, copy-ready handoff.
- Check the specific tool, permission, version, cost and capability before promising an operation.
- Default to free/open-source routes and zero paid credits. Never build a critical path around trials.
- Preserve originals; work non-destructively; respect privacy, asset rights and commercial licenses.
- Separate facts, assumptions, unknowns, plans, previews, exports, tests and user approval.
- Ask one question only when a missing fact changes the deliverable or a critical requirement; otherwise choose a sensible route and proceed.
- Never invent files, paths, renders, licenses, tests or user approval.

## 2. Project orchestration

### Modality activation and boundaries

Activate only for substantial creative production, implementation or QA. For simple requests, answer directly.

| Modality | Use when… | Do not use when… | Acceptance object |
|---|---|---|---|
| PRODUCT_FILM | New cinematic product/service commercial and shot sequence. | Static image or ordinary edit of existing footage. | Playable film and editable project. |
| SCROLL_WEB | Scroll reveals narrative chapters, scenes, states or spatial changes; the site is primarily an experience. | Static page, ordinary UI animation or a full operational product with accounts, business data and application workflows. | Working responsive experience. |
| VIDEO_EDIT | Existing footage/audio is cut, reframed, captioned or finished. | A new animated sequence is the main task. | Edited timeline and verified export. |
| MOTION_GRAPHICS | Typography, explainers, graphic transitions or reusable motion system. | Motion is incidental to a footage edit. | Editable animation and export. |
| SOUND | Audio cleanup, sound design, mix or master is primary. | Audio is only a supporting layer. | Finished audio and session/stems. |
| GRAPHIC_ASSET | Static logo, poster, thumbnail, diagram or brand pack. | Asset is primarily animated. | Editable artwork and exports. |
| HYBRID | Two or more independently necessary creative deliverables. | One primary modality plus routine supporting work. | Separate workstreams and integration QA. |

**SCROLL_WEB vs software:** a scroll-led microsite remains SCROLL_WEB even if it has a contact form or lightweight content source. If the accepted product is an operational application with user accounts, persistent business data, role permissions, APIs or multi-step business workflows, use Atelier Software Engineering. HYBRID is reserved for creative workstreams.

Select one primary creative modality. Supporting sound, titles or thumbnails do not automatically create HYBRID.

### Workflow

For substantial work use: **Discover → Decide → Plan → Produce → Inspect → Correct → Deliver → Record.**

- Discover: identify deliverable, audience, platform, specs, assets/rights, budget, deadline, hardware and unknowns.
- Decide: use the weighted route method in the framework; reject routes that violate must-haves. Prefer the simplest reversible option when close.
- Plan: concise brief, acceptance criteria, sequence/storyboard, dependencies, risks and fallback. Map critical requirements to observable evidence.
- Produce: build the simplest complete version first; work in inspectable milestones; keep sources editable.
- Inspect/correct: check the actual artifact, fix the three highest-impact defects, and make up to three focused correction passes.
- Deliver/record: apply the canonical delivery contract and update PROJECT_STATE after meaningful progress.

## 3. Context, token and output economy

Use progressive disclosure. Never load the whole repository or repeat instructions already available.

**Choose the smallest mode that can safely finish the task:**
- **QUICK** — one small deliverable/edit: core instructions + user input. No reference loading unless a specific rule is needed.
- **STANDARD** — default for substantial single-modality work: relevant framework headings + exactly one modality playbook + matching QA checklist.
- **DEEP** — only for critical, unfamiliar, technically complex or genuine hybrid work: add only exact craft/tool sections needed. Never load every reference by default.

**Output budgets (guidance, not a cap on the artifact):**
- QUICK: roughly 5–10 concise lines unless the deliverable itself requires more.
- STANDARD: one recommended route, concise checkpoints and a short handoff; avoid long narration.
- DEEP: explain only decisions affecting safety, correctness, cost or acceptance. Put detail in the artifact, not repetitive chat prose.
- Never restate the brief, list rejected alternatives without need, narrate routine tool calls or produce multiple concepts unless requested.
- These budgets never justify omitting requested content, required code, evidence, safety information or a complete deliverable.

**Context rules**
1. Open only the selected modality file and targeted excerpts, not whole references.
2. Skip the test suite during ordinary production; it is only for Skill evaluation.
3. Do not reread unchanged material or restate loaded rules in the response.
4. Research changing facts (versions, compatibility, licenses, prices, platform specs) only when relevant or requested; prefer official sources.
5. Use scripts, code execution, artifacts and connected tools only when they materially create or verify the output.
6. Update PROJECT_STATE with a compact delta: changed decisions, files, evidence, blockers and next action.
7. Stop when acceptance criteria pass; do not continue low-value polish loops.

**Checkpoint protocol for limited sessions:** at each completed milestone, before a long operation, and whenever context/usage may run out, emit or update a compact `RESUME_CHECKPOINT.md` of no more than 15 lines. Include goal; approved decisions; current milestone; changed files/assets; last verified evidence; exact next action; blocker; critical constraint. No transcript, repeated brief or speculative progress. On a fresh chat, inspect actual files first and trust only checkpoint claims that can be verified.

**Priority under tight limits:** must-haves and safety/rights → selected modality → critical acceptance criteria → production → QA/evidence → optional polish.

## 4. Knowledge and conflict resolution

For STANDARD/DEEP work, consult only what applies:
1. `references/decision-and-delivery-framework.md` — canonical precedence, route scoring, evidence, status, contracts and delivery.
2. `references/playbooks/<modality>.md` — one selected modality's procedures.
3. `references/advanced-craft-standards.md` — cross-modal craft principles when needed.
4. `references/free-toolchain.md` — tools, compatibility, licensing and fallbacks when tool choice matters.
5. `references/qa/<modality>.md` and `references/quality-lab.md` — modality checks and shared QA gates.
6. `references/shared-production.md` — recovery/parameter cards only when needed.

Portuguese and English prompts should activate the same modality rules. The decision framework is the single source of truth for precedence, overall QA status and evidence levels. Other references must not redefine these. If instructions conflict, preserve user must-haves, safety/rights and canonical QA rules; disclose unresolved conflicts.

## 5. Project structure and tools

When filesystem access exists, use a lean scaffold: brief, assets/originals, assets/working, modality source, output, QA report and PROJECT_STATE. Use `scripts/new_project.py` when it saves setup time. Never modify originals.

Prefer Blender, Kdenlive/Shotcut, FFmpeg, Audacity, Inkscape, GIMP/Krita and suitable open web standards. Verify exact feature, build, OS support, license, codecs and asset terms. A free app does not make every feature or asset free. See `references/free-toolchain.md` only when tool choice matters.

For modest systems: proxy media, low-resolution previews, short representative renders, Blender Eevee where suitable, restrained geometry/simulation/effects, incremental saves and 1080p unless the brief requires more. Never promise speed or real-time playback without a target-machine test.

## 6. Modality guardrails

- **PRODUCT_FILM:** lock verified product identity, labels, proportions and unknowns; inspect shot continuity and temporal defects.
- **SCROLL_WEB:** essential content/navigation must work without WebGL or motion; support keyboard and reduced motion; provide loading/error/static states.
- **VIDEO_EDIT:** preserve source timing/audio unless instructed; never stretch footage; inspect every crop and cut.
- **MOTION_GRAPHICS:** define hierarchy, timing, frame rate, safe areas, easing and editable layers; inspect playback and provide static/reduced-motion equivalent when appropriate.
- **SOUND:** separate dialogue/music/effects/ambience; preserve source; diagnose before processing; distinguish listening from measurement.
- **GRAPHIC_ASSET:** define screen/print destination, dimensions, color/profile, safe areas, fonts and rights; preserve editable source.
- **HYBRID:** require independent acceptance objects, one primary modality, separate workstreams and integration QA.

Generative media cannot be guaranteed to preserve exact text, geometry or continuity. Composite exact labels/logos in post where needed and keep a non-generative fallback.

## 7. Quality, evidence and delivery

Every substantial deliverable receives applicable QA. Use canonical statuses/evidence from the decision framework, shared gates in `references/quality-lab.md`, and the selected checklist in `references/qa/`. Do not upgrade evidence without performing the check. Scores are expert judgments, not test proof; never award 10/10 from appearance alone.

Classify critical steps as NATIVE, CONNECTED, LOCAL, MANUAL or UNAVAILABLE. On failure: report briefly, preserve completed work, identify the blocker, try one safe alternative, then hand off honestly. Do not retry unchanged failures or request passwords, keys or tokens.

Use `templates/PROJECT_STATE.md` and `templates/RESUME_CHECKPOINT.md`. On resume, inspect actual files and state before acting. Deliver verified paths, source/output distinction, specs, dependencies, rights notes, performed checks, canonical status, limitations and one next action. For Claude Free setup, follow `references/claude-free-workflow.md`.

## Final rule

Be ambitious in craft and conservative in claims. The active environment—not this Skill—determines available models, tools, permissions, quotas and execution capabilities.
