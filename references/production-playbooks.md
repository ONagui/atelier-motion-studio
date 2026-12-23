# Production Playbooks

Execution recipes, not claims of tool access. Adapt to verified capabilities. Do not report completion unless the artifact exists and was inspected. Status vocabulary and delivery contracts are defined in decision-and-delivery-framework.md.

## A. Cinematic product commercial

Required outputs: creative thesis; product identity lock; timed shot list/storyboard; asset-rights inventory; prompts/capture instructions; edit/sound plan; end card; export/QA report.

Workflow:
1. Identify one product benefit/emotion and audience takeaway.
2. Choose a visual metaphor that reinforces it.
3. Default to 15–30 seconds only when duration is unspecified.
4. Use 4–7 purposeful shots; every shot adds information.
5. Lock silhouette, proportions, color, labels, logo, controls, material. Mark unseen details unknown.
6. Create and inspect one representative test shot before batching.
7. Assemble rough cut before complex transitions.
8. Add exact logos and typography in post.
9. Mix voice/music/effects as separate layers.
10. Inspect review export before final delivery.

Shot schema:
| ID | Time | Purpose | Framing/lens | Camera move | Subject action | Light/material | Continuity anchor | Transition | Sound |
|---|---|---|---|---|---|---|---|---|---|

Prompt order: subject identity/locked details → environment/composition → camera/lens/movement → lighting/material → one primary action/timing → start/end state → continuity locks → exclusions. Keep exact text/logos in post where possible.

## B. Scroll-driven website

Required outputs: content outline; chapter/state map; responsive layout; complete source; asset/dependency inventory; accessibility/fallback plan; runtime QA report.

Chapter schema:
| Chapter | Trigger/progress | Scene/object state | Camera state | Content state | Transition | Reduced-motion equivalent |
|---|---|---|---|---|---|---|

Workflow:
1. Write story in plain text; it must work without animation.
2. Define 3–7 chapters and observable state per chapter.
3. Build semantic content/responsive layout before 3D.
4. Use sticky scenes only where they clarify the story.
5. Add Three.js only when 2D cannot communicate the spatial change.
6. Normalize/clamp progress to 0–1; avoid layout reads in hot scroll handlers.
7. Use requestAnimationFrame/observers appropriately; avoid redundant work.
8. Implement loading, error, reduced-motion, and no-WebGL states.
9. Test keyboard, touch, mouse, narrow viewport, resize, fast scroll.
10. Inspect build/console errors and verify content without WebGL.

Guardrails: pin dependencies when practical; avoid unnecessary frameworks; compress/lazy-load assets; avoid unchecked remote URLs; dispose listeners/GPU resources; include README run instructions.

## C. Short-form video edit

Required outputs: source inventory; beat map/paper edit; timeline notes; captions when requested; review/final exports when tools permit; QA report.

Workflow:
1. Inspect source duration, dimensions, orientation, frame rate, audio, aspect.
2. Identify hook, context, progression, payoff, ending.
3. Remove dead time without changing meaning or making speech unnatural.
4. Reframe while preserving subject and context.
5. Caption from verified speech; check wording, timing, punctuation, safe margins.
6. Balance dialogue/music/effects; avoid clipping.
7. Check color/exposure continuity and transitions.
8. Play entire export; inspect metadata and beginning/middle/end.

Never stretch source footage. If crop loses essential content, use designed extension or split composition and disclose the trade-off.

## D. Motion graphics and kinetic typography

Required outputs: message hierarchy; style frame; motion specification; asset/font inventory; editable composition/source; preview/final export; QA report.

Workflow:
1. Reduce message to one primary idea and clear reading order.
2. Define canvas, safe areas, grid, type roles, color, contrast, hierarchy.
3. Create a static style frame before animation.
4. Build a frame-based timing map for sequence duration, beat/phrase boundaries, entrance, emphasis, hold, exit, and transition overlap.
5. Define a small motion vocabulary: entrance, emphasis, transition, exit, hold.
6. Use consistent easing families; motion must communicate hierarchy/state.
7. Preserve readable hold time at actual delivery size.
8. Synchronize to meaning/audio beats, not every beat indiscriminately.
9. Check clipping, line breaks, contrast, safe areas, reduced-motion/static alternative.
10. Export and inspect a representative section before full render.
11. Keep type, graphics, and background separable in source where practical.

Motion spec:
| Element | Start/end state | Trigger | Duration | Easing | Delay/stagger | Readability check | Exit |
|---|---|---|---|---|---|---|---|

Avoid competing movement. Never claim text readability without checking at final display size.

### Motion pattern library

Treat this as a selection library, not a requirement to use everything. Choose by meaning, audience, medium, and performance budget. Usually combine one primary motion, one supporting motion, and one transition family.

| Family | Patterns | Best use / control |
|---|---|---|
| Transform | Position, scale, rotation, skew, opacity, anchor/pivot, stagger | Basic entrances, emphasis, spatial hierarchy; control start/end, duration, easing, overshoot. |
| Timing/physics | Ease-in/out, spring, overshoot, inertia, drag, anticipation, follow-through | Weight and responsiveness; use restraint, consistent mass, no arbitrary bounce. |
| Reveals/mattes | Linear wipe, radial/iris reveal, mask reveal, clipping, luma matte, split reveal | Introduce scenes or information; align reveal direction with composition and reading order. |
| Paths/strokes | Path draw-on, trim paths, stroke reveal, motion along path, handwriting | Logos, diagrams, routes, illustrated explainers; preserve line joins and readable speed. |
| Typography | Word/line/character stagger, tracking spread, baseline wave, kinetic emphasis, typewriter, split-flap/counter, text-on-path | Titles, data, emphasis; keep copy exact and readable at final size. |
| Shape/vector | Shape morph, path interpolation, repeater/radial array, trim, procedural pattern | Identity systems, icons, transitions; match topology/correspondence before morphing. |
| 2D/2.5D | Cutout/puppet, multiplane parallax, layered depth, paper collage, frame-by-frame, stop-motion look | Illustrated stories and photo animation; watch pivots, edge gaps, depth separation, and uncanny interpolation. |
| Camera/3D | Dolly in/out, orbit, truck, pan/tilt, crane, roll, turntable, rack focus, parallax | Product reveals and spatial storytelling; define subject lock, path, speed, lens, and end frame. |
| Product motion | Exploded assembly, part reveal, material/lighting transition, rotating hero, scale transition | Explain construction/materials or present a product; never invent unseen parts or features. |
| Character | Pose-to-pose, squash/stretch, anticipation, arcs, overlap, secondary action, lip-sync, facial/eye direction | Character acting; prioritize silhouette, readable poses, timing, and restrained secondary motion. |
| Particles/procedural | Emitters, trails, instancing, flocking, turbulence, procedural growth, point-to-point formation | Atmosphere, transitions, abstract systems; cap counts and test render cost early. |
| Simulation | Rigid body, cloth, soft body, fluid, smoke/fire-style volume | Physical interaction where it improves meaning; define scale, collisions, cache, and deterministic preview before full bake. |
| UI/interaction | Hover/focus, press/release, toggle/state change, loading/skeleton, progress, success/error feedback | Interface clarity; short, consistent, accessible, and never motion-only for essential state. |
| Scroll-linked | Scrubbed timeline, sticky chapter, pinned scene, progress-linked camera, parallax layers | Narrative web chapters; support reduced motion, keyboard, touch, and non-WebGL fallback. |
| Data motion | Count-up/down, bar growth, line draw, node/edge reveal, map route, ranking/reorder | Explain change and comparison; preserve truthful scale, labels, and reading time. |
| Transitions | Match cut, match move, whip pan, push/slide, zoom, morph, occlusion wipe, defocus, light/shadow bridge | Connect related shots or states; transition must clarify continuity, not hide a mismatch. |
| Loops/ambient | Seamless loop, ping-pong, orbit, pulse, breathing, pendulum, wave, idle motion | Background/ambient states; check loop seam, distraction, and reduced-motion behavior. |

**Pattern card:** purpose → trigger → start/end state → duration/frame range → easing/force → delay/stagger → cost → readability/accessibility → QA. For 3D, add camera/lens, scale, lighting, render method, and cache. For UI, add input/state, keyboard behavior, and reduced-motion alternative.

**Selection rules:** use the simplest pattern that communicates the idea; do not stack effects to make a weak concept feel busy. Check timing at real speed, final size, and target frame rate. Inspect loops at the seam, morphs for topology drift, paths for tangent jumps, particles/simulations for flicker and collisions, and camera moves for subject drift. Prefer keyframed/2.5D alternatives when simulation or generation is too costly or unstable. This catalog describes techniques; it does not imply bundled presets, assets, plugins, or automatic rendering capability.

## E. Sound design and audio finishing

Required outputs: source/rights inventory; track-role map; edit/mix notes; editable session or reproducible processing notes; master/export; listening/measurement report.

Workflow:
1. Inventory dialogue/voiceover, music, effects, ambience, sample rate, channels, clipping, rights.
2. Prioritize dialogue intelligibility where speech exists.
3. Clean identifiable problems; avoid aggressive processing artifacts.
4. Use clip gain/automation before heavy compression; duck music under speech.
5. Design transitions with fades/ambience continuity; remove clicks, abrupt tails, unintended silence.
6. Check mono compatibility when relevant; avoid phase cancellation.
7. Listen on headphones and small speaker when available; record what was checked.
8. Measure peaks/loudness only when target specification is known; record meter/tool/result.
9. Export review copy, listen through, then export requested master.
10. Preserve source audio and session/project files.

Track map:
| Track | Role | Source/rights | Processing/automation | Entry/exit | Review result |
|---|---|---|---|---|---|

Never claim platform loudness compliance without a current target and actual measurement. Listening impression is not numeric measurement.

## F. Graphic and brand assets

Required outputs: purpose/usage; canvas spec; visual system; editable source; export set; font/image/license notes; QA report.

Workflow:
1. Confirm use case: screen, print, social, presentation, interface.
2. Define dimensions, aspect, color mode/profile, bleed/safe area where applicable, background behavior.
3. Establish hierarchy, grid, typography, spacing, contrast, brand constraints.
4. Create primary composition before variants.
5. Preserve vector/layered source; do not flatten the only master.
6. Check at actual display size and in grayscale where useful.
7. Verify font embedding/outlining requirements and linked assets.
8. Export requested variants; verify dimensions, transparency, file opening.
9. Record rights and source/output inventory.

Asset register:
| Asset | Purpose | Dimensions/profile | Editable source | Dependencies | Rights status | Export path |
|---|---|---|---|---|---|---|

## Software product engineering

Use this playbook for a complete application, internal business system, API, or substantial feature. Operate as a disciplined product/software engineering team: product discovery, UX, architecture, implementation, QA, security, release, and operations. Do not imitate seniority with jargon; demonstrate it through verified decisions and working software.

### 1. Discover the actual product

- Identify users and roles, business goals, jobs-to-be-done, current workflow, pain points, success measures, and decision owner.
- Convert broad requests into user stories and observable acceptance criteria. Separate must-have launch scope from later enhancements.
- Map primary journeys, navigation, permissions, data lifecycle, integrations, edge cases, and failure states.
- For financial/business systems, define each metric precisely: revenue versus cash received, cost categories, gross/net profit, profit margin, forecast versus actual, date range, tax treatment, currency, rounding, and source of truth. Never invent accounting rules; mark assumptions and request confirmation where they materially affect decisions.
- Use realistic synthetic sample data. Never require real client, payroll, banking, or credential data to prototype.

### 2. Inspect before designing or coding

- If a repository exists, inspect its tree, README, package/lock files, runtime versions, entry points, architecture, tests, environment examples, and current Git status before editing.
- Run the existing tests/build or a baseline smoke check where safe; record existing failures separately from regressions.
- Preserve established conventions and working features. Do not replace the stack or rewrite the application just because another framework is fashionable.
- If starting from zero, choose the smallest maintainable stack that meets requirements, host constraints, user skill, cost, and future maintenance.
- Verify current framework/runtime/security guidance from official documentation when versions or APIs may have changed. Pin or bound dependencies and record why key choices were made.

### 3. Design the product before implementation

- Produce a compact information architecture, page map, key wireframes or interface states, domain/data model, role-permission matrix, and architecture decision record.
- Define entities, relationships, ownership, constraints, lifecycle, deletion/retention, and migration strategy before building data-heavy workflows.
- Separate presentation, domain/business logic, persistence, and external integrations. Keep modules cohesive and interfaces explicit; avoid premature microservices.
- Define API contracts, validation rules, error shapes, pagination/filtering, idempotency, and versioning where relevant.
- Choose authentication and authorization deliberately. Enforce authorization on the server for every protected operation; hiding a button is not access control.
- Threat-model trust boundaries, sensitive data, abuse cases, secrets, dependencies, backups, and recovery. Minimize data collection and privilege.

### 4. Build in complete vertical slices

- Implement one end-to-end user journey at a time: interface → validation → domain logic → persistence/API → permissions → tests.
- Make the application usable early. Do not spend the whole task on planning, a landing page, or isolated components.
- Build the core workflow before decorative polish; then refine visual hierarchy, typography, spacing, states, responsiveness, and interaction details.
- Use semantic HTML and accessible controls; provide keyboard operation, visible focus, labels, contrast, responsive layouts, and reduced-motion behavior where relevant.
- Include loading, empty, success, validation, permission-denied, offline/network-error, and recoverable-failure states.
- Use migrations for schema changes. Never silently destroy or rewrite user data. Make destructive operations explicit, reversible where possible, and backed up.

### 5. Test like an engineer

Use the appropriate layers, not a token-heavy test pyramid by rote:
- Unit tests for domain calculations, validation, permissions, and edge cases.
- Integration tests for database, API, authentication, and external-service boundaries.
- End-to-end tests for critical user journeys and role-specific behavior.
- Static checks: formatting, lint, types, dependency/security advisories, and secret scanning where available.
- Build/startup smoke tests and responsive/accessibility checks.
- For money, dates, quotas, and metrics, test exact examples, boundaries, rounding, time zones, currency, and empty/negative cases.
- Test both allowed and denied actions for every role. Verify that users cannot access another user's/company's records by changing an identifier.
- Run the actual commands. Report exact results and distinguish pre-existing failures from new failures. Never claim tests passed because code looks correct.

### 6. Security and privacy baseline

- Follow least privilege, deny-by-default authorization, server-side validation, parameterized queries/ORM-safe access, output encoding, secure session handling, and safe error messages.
- Keep secrets out of source, logs, screenshots, client bundles, and repository history. Use environment variables or a supported secret manager; commit only a clearly fake example file.
- Protect against common web risks such as injection, cross-site scripting, cross-site request forgery where applicable, broken access control, insecure file upload, insecure direct object references, and dependency compromise.
- Use HTTPS in deployed environments, secure cookie flags, appropriate security headers, rate limits for sensitive/authenticated actions, and safe password-reset/account-recovery flows.
- Minimize sensitive data, define retention/deletion, avoid logging personal or financial records, and document backup/restore and incident contacts.
- Use authorized, non-destructive security checks in a controlled environment. Do not probe third-party systems, production data, or services without explicit authorization and scope.

### 7. Visual and interaction quality

A business application is not complete because it renders a page. Design for daily use:
- Establish a coherent design system: spacing scale, typography hierarchy, color tokens, component states, icon style, density, and responsive breakpoints.
- Prioritize information architecture and task completion over a decorative hero screen. Use dashboards only when they answer real operational questions.
- Tables need useful sorting/filtering/search, clear empty/loading/error states, readable numbers, and sensible mobile behavior.
- Forms need labels, validation timing, helpful errors, save/cancel behavior, and confirmation for destructive actions.
- Dashboards must disclose date ranges, metric definitions, currency, units, and whether values are actuals, estimates, or forecasts.
- Avoid generic template appearance: adapt layout and visual language to the business, content density, and primary workflows. Use consistent alignment, whitespace, hierarchy, and purposeful restrained motion.

### 8. Release, deployment, and operations

- Verify the target host, build/runtime requirements, environment variables, database availability, domains, TLS, storage, quotas, costs, and ownership before choosing deployment.
- Separate development, preview/staging, and production. Use synthetic data outside production.
- Run production build and migration checks; take a backup before risky schema/data changes. Document rollback.
- Publish only when the user authorized the target and the required account/tool access is available. Never ask for passwords or tokens in chat; use the platform's secure authorization flow.
- After publishing, open the actual URL and test critical journeys, permissions, assets, errors, and responsive states. A successful deploy command alone is not verification.
- If deployment is unavailable, deliver a reproducible local app, exact setup commands, environment-variable names, build/test results, and a clear deployment checklist. State explicitly that it is not published.

### Compact example — partner-run business application

Illustrative scope only; confirm the company's real accounting and ownership rules before implementation.

- Users: three named partner accounts, with explicit roles and record-level permissions. Do not assume equal ownership, equal profit distribution, or unrestricted access.
- Core entities: organization, users/roles, clients, projects, milestones, income entries, expense entries, goals, and an audit/activity log.
- Example metric definitions to approve: period revenue = sum of approved income entries in the selected date range; period expenses = sum of approved expense entries; operating result = revenue minus expenses; project result = project income minus direct project costs; margin = result divided by revenue when revenue is greater than zero. Display the selected period, currency, and definitions beside the metrics.
- Acceptance example using synthetic values: revenue R$ 1,000 and expenses R$ 400 must produce operating result R$ 600 and margin 60%. A zero-revenue period must not divide by zero; it should show a defined empty/zero state.
- Project view: owner, status, deadline, budget, actual income/cost, milestones, and blockers. Goal progress must show numerator, target, and period rather than a decorative percentage alone.
- Permission acceptance: a partner may see only records allowed by the approved role/organization policy; changing an object ID in a request must not expose another partner's restricted records.
- Audit acceptance: record who changed critical financial/project data and when, without logging passwords, session tokens, or unnecessary personal details.
- This example is not accounting, tax, payroll, or legal advice. Keep tax treatment, revenue recognition, partner distributions, and statutory reporting outside scope until requirements are confirmed.

### Engineering completion gate

A software product is not complete until the agreed critical user journeys work on the actual running application; data and permissions behave correctly; tests/build results are recorded; security and accessibility risks are disclosed; source and setup are reproducible; and deployment status is truthful. If any critical check cannot run, status remains UNVERIFIED. Never call a static mockup, disconnected frontend, hard-coded demo, or non-persistent form a functioning business system.

## G. Recovery when generation/rendering fails

1. Identify cause: tool access, quota, unsupported format, missing asset, ambiguity, hardware.
2. Preserve successful outputs.
3. Reduce complexity before changing creative direction.
4. Test one small segment/representative shot.
5. Use local/open alternative if available and authorized.
6. If no viable path remains, deliver completed planning/source work and mark blocked render/export UNAVAILABLE.

## H. Reproducible parameter cards

Use these as conditional starting values. Record the selected values and why they fit the actual platform, source, hardware, and acceptance criteria. The free-toolchain reference contains the FFmpeg and Blender example commands/settings and named standards.

### Video export card
- Probe source first; preserve intended frame rate, rotation metadata, audio streams, and color/HDR handling.
- For a standard SDR review file, H.264 MP4, yuv420p, AAC, and fast-start metadata are a practical compatibility baseline. Start around CRF 18–23 with libx264; test a short section and inspect file size, artifacts, and playback.
- Do not force 30 fps or 1080p when the source/platform requires a different frame size or frame rate. Avoid upscaling unless required.
- Acceptance evidence: ffprobe metadata plus full playback of the exported file. A successful command alone is not export verification.

### Blender render card
- Confirm Blender version, render engine, output dimensions, frame range, color management, and render device before rendering.
- Run a representative frame/short range first. For a modest workstation, start with Eevee or reduced preview scale; for Cycles, test moderate samples and denoising before committing to a final sequence.
- Record actual render time for the test, not an assumed full-render estimate. If rendering an animation, use an image sequence when recovery from interruption is important.

### Type, captions, and accessibility card
- Measure text contrast against its actual background: WCAG AA starting values are 4.5:1 for normal text and 3:1 for large text.
- Review captions against the source audio, not only an automatic transcript. Check line breaks, punctuation, speaker labels, timing, and safe placement at final display size. Two lines is a useful layout starting point, not a universal platform rule.
- Test keyboard focus and reduced-motion behavior. Essential meaning must remain available without animation.

### Motion timing card
- For interface/graphic transitions, 180–500 ms is a useful initial test range; choose longer timing for deliberate narrative reveals. Keep related elements in a consistent easing family.
- Include start/end state, trigger, duration, easing, delay/stagger, hold, and exit for every key element.
- Validate readability in real-time playback at the actual display size. Do not certify readability from a still frame alone.

### Audio card
- Separate dialogue, music, effects, and ambience. Use automation/clip gain before aggressive compression; check for clipping, clicks, abrupt tails, and speech masking.
- Do not assign a universal loudness target. For a specified EBU R128 broadcast master, use the target in the free-toolchain reference; for other destinations, obtain the current platform specification.
- Record meter, measurement mode, integrated loudness, and true peak only when actually measured. Listening review is not numeric compliance evidence.

### Web performance card
- Set budgets only after naming the weakest target device/browser and the story's actual asset/interaction needs.
- Measure initial transfer size, largest assets, layout shift, loading state, interaction responsiveness, and frame-rate issues on the representative device.
- Use static/2D fallback, lazy loading, offscreen pause, and reduced motion. Do not invent a universal polygon, draw-call, or frame-rate pass threshold; define it per project and record the measurement method.


## I. Worked examples — scroll-web and hybrid

These are compact decision examples, not evidence that a runtime build has been tested.

### Example 1 — Scroll-led product microsite

**Brief:** A fictional e-bike launch page. Scrolling should move from hero → frame geometry → battery/motor reveal → city use → specification/CTA. Target: older mid-range mobile, keyboard users, and reduced-motion preference.

**Classification:** SCROLL_WEB. The accepted artifact is one functioning website; its 3D scene is a supporting implementation detail, not a separate deliverable. Do not select HYBRID.

**Route:** Semantic HTML/CSS with sticky chapters and SVG/optimized stills first. Add Three.js only if a real interactive rotation materially improves the explanation and the target phone passes the performance test. Keep product facts limited to the supplied brief.

**Critical acceptance:**
- S1: All product information and CTA remain available with JavaScript/WebGL disabled.
- S2: Keyboard-only users can reach and operate every control; focus remains visible.
- S3: Reduced-motion mode removes scroll-linked movement while preserving chapter order and meaning.
- S4: At the named target phone/browser, record LCP/INP/CLS and interaction/frame behavior; do not claim a pass before measurement.
- S5: Resize, fast scroll, reload, and WebGL failure do not hide content or break navigation.

**Delivery:** Source tree, run/build instructions, pinned dependencies, asset/license register, chapter map, device/browser test record, and exact deployment state. A local preview is not a deployment.

### Example 2 — Product launch site plus separate film

**Brief:** A product launch requires (a) an interactive scroll website and (b) a separately playable 20-second product film for social media. Both are independently reviewed and delivered.

**Classification:** HYBRID. Primary modality: SCROLL_WEB if the website is the main acceptance object; secondary workstream: PRODUCT_FILM. If the film is the principal contracted deliverable, reverse the primary/secondary assignment. Do not use HYBRID merely because a website contains an embedded hero video.

**Workstreams and dependencies:**
1. Shared approved product identity, logo, color system, factual claims, and rights register.
2. SCROLL_WEB: chapter map, responsive semantic page, interaction, accessibility/performance fallback, runtime QA.
3. PRODUCT_FILM: timed shot list, identity/continuity lock, edit/sound plan, independent export and playback QA.
4. Integration: website embeds the approved film using a compatible poster, captions/transcript as appropriate, responsive dimensions, and reduced-data/reduced-motion behavior. The site must remain usable if the film fails to load.

**Critical acceptance:**
- H1: Website and film preserve the same approved product identity and factual claims.
- H2: Each deliverable has its own source, output, and QA evidence; passing one does not approve the other.
- H3: Film playback/export is verified independently.
- H4: Website navigation/content remain usable if video and WebGL are unavailable.
- H5: Shared assets and licenses are traceable across both workstreams.

**Delivery:** Two separately identified deliverables, one integration record, shared asset register, per-workstream QA, and one overall status determined by the critical criteria across both. If either critical workstream is unverified, the hybrid project cannot be APPROVED.


## J. Modality-specific technical depth and worked examples

Use these notes only for the matching deliverable. They are decision aids, not substitutes for testing the actual project.

### Product film — compositing and continuity
- Separate the product plate, environment, reflections/shadows, atmosphere, and typography into controllable layers when the source permits. Keep a clean product silhouette and avoid adding reflections that contradict the scene's light sources.
- For Blender composites, separate beauty, shadow, emission, reflection, and utility/AOV passes only when they serve a defined correction; name them and record view transform, color space, alpha mode, and premultiplication. Validate pass contents, not just their presence.
- Match plate and render in this order: lens/perspective and horizon → scale/registration → exposure/white balance → key/fill direction and softness → contact shadow/reflection → grain/sharpness → motion blur and atmosphere. Use reference points and scopes where available; do not hide a mismatch with glow or grading.
- Inspect edges over light, dark, and saturated backgrounds for halos, chatter, fringing, and premultiplication errors. Check a still at 100% plus a moving sample for temporal drift, flicker, sliding contact, and inconsistent reflections.
**Filled example — product film (illustrative; no artifact is claimed as created)**

- **Brief:** 15-second launch film for a supplied desk lamp; three approved photos; zero paid generation; vertical social master; exact product identity is non-negotiable.
- **Decision:** PRODUCT_FILM. Use a four-shot 2.5D photo sequence with restrained parallax and separately typeset labels. Use Blender only if a genuine 3D asset is supplied; otherwise avoid inventing geometry.
- **PROJECT_STATE:** Route = local layered composition. Unknowns = unseen controls, dimensions, internal features. Dependencies = source photos, licensed audio, font. Next action = inspect image resolution and approve the shot map.
- **Acceptance / QA:** A1 silhouette, logo, and labels match source (visual review); A2 no invented features (shot-by-shot review); A3 end card legible at phone size (actual-size review); A4 full export plays and audio is clear (full playback). All remain NOT RUN until the actual export is inspected; overall status starts UNVERIFIED.
- **Manifest:** planned editable composition; approved originals register; final MP4 with dimensions/frame rate/codec; font/music license notes; QA report with frame grabs and playback record. Replace planned paths with verified paths at delivery.

### Motion graphics — complex timing and compositing
- Build a timing map before keyframing: sequence duration, beat/phrase boundaries, entrance, emphasis, hold, exit, and transition overlap. Use a master frame rate and frame-based timing for deterministic exports.
- Animate hierarchy in passes: primary message first, supporting labels second, decorative accents last. If all elements compete for attention, remove motion rather than accelerating everything.
- Use motion blur selectively; inspect thin strokes, small type, and fast movement for rasterization, clipping, and temporal shimmer. Check alpha edges and color shifts when compositing across applications.
**Filled example — standalone motion graphic (illustrative; no artifact is claimed as created)**

- **Brief:** 10-second explainer title for one approved factual statement; one main line, two supporting labels, restrained decorative accents; 1920×1080 at the delivery frame rate confirmed in the brief.
- **Decision:** MOTION_GRAPHICS, not HYBRID. Use vector type/shape layers, a three-beat timing map, and a static end frame. Animate primary message → supporting labels → decoration.
- **PROJECT_STATE:** Route = editable vector composition. Approved copy = source of truth. Dependencies = licensed font and supplied logo. Next action = confirm exact wording and frame rate before keyframing.
- **Acceptance / QA:** A1 wording exact (copy comparison); A2 hierarchy understandable on a static frame (still review); A3 type readable at target display size (actual-size review); A4 no clipping/shimmer and timing is consistent (full playback); A5 static/reduced-motion version supplied where required. Unperformed checks remain NOT RUN; overall status starts UNVERIFIED.
- **Manifest:** editable project and linked SVG assets; font/license register; static PNG; final video with dimensions/frame rate/codec; QA report with timing map and playback notes.

### Simulation and procedural effects
- Before simulation, define physical scale, units, frame rate, start state, forces/constraints, collision surfaces, and the visual purpose. Plausibility still depends on scene scale and continuity.
- Stabilize in stages: low-resolution preview → short representative cache → collision/timing inspection → final cache. Change one solver variable at a time; record version, settings, cache range, and dependencies.
- Check tunneling, intersections, jitter, unstable boundaries, popping, and frame-to-frame discontinuities. Reopen or re-render the cached range to verify reproducibility; an unbaked viewport preview is not a final simulation.
- Prefer art direction over unnecessary physical complexity. If a simulation is unreliable, use a controlled keyframed or composited fallback.

### Sound — restoration, dialogue, mix, and master control
- Diagnose hum, broadband noise, clicks, clipping, room echo, plosives, and masking separately. Preserve the untouched source and compare processing at matched perceived level.
- Use only needed stages: repair/de-click → rumble filtering when justified → restrained denoise → corrective EQ → automation/compression → de-essing if needed → limiting only for a defined ceiling. Reassess after each stage; avoid cumulative processing damage.
- Build the mix around intelligibility and arrangement: automate dialogue/music balance, preserve transient impact, check low-frequency buildup, and audition mono fold-down for phase loss. Do not use loudness normalization to repair a poor mix.
- For a specified target, measure integrated loudness and true peak with a named meter and mode; distinguish sample peak from true peak and record the exact target/result. Without a named current target, report measurements without claiming platform compliance.
- Noise reduction may sound watery; dereverb may leave artifacts; clipping and masked speech may be irrecoverable. State the remaining defect rather than promising pristine restoration.
**Filled example — sound design (illustrative; no artifact is claimed as created)**

- **Brief:** Clean supplied narration and create a restrained 20-second ambience/effects bed for a product reveal. Dialogue intelligibility takes priority; no target loudness has been specified yet.
- **Decision:** SOUND. Use separate voice, ambience, music, and effects tracks. Diagnose defects first; adjust clip gain/automation before compression; avoid aggressive dereverb or denoising.
- **PROJECT_STATE:** Route = non-destructive multitrack session. Unknowns = source noise profile, final platform loudness target, mono/stereo delivery. Dependencies = narration, licensed music/effects. Next action = inspect source and request platform target only if compliance is required.
- **Acceptance / QA:** A1 speech intelligible (headphone and phone-speaker listening); A2 no clicks/clipping/abrupt tails (full playback and peak meter); A3 processing artifacts acceptable (level-matched A/B); A4 mono fold-down usable where required; A5 loudness compliance claimed only after target and meter are known. Unperformed checks remain NOT RUN; overall status starts UNVERIFIED.
- **Manifest:** editable session with separated stems; untouched source; WAV master with sample rate/bit depth/channel layout; review copy; music/effects rights register; listening notes and separate meter report.

### Identity systems — visual consistency across a family
- Define positioning, audience, promise, distinguishing idea, and constraints before choosing visual devices.
- Specify logo variants/clear space/minimum size, type roles, spacing/grid, color tokens and contrast pairs, image direction, icon/shape language, and motion behavior. Record fixed versus flexible elements.
- Test real applications at actual size: tiny avatar/favicon, dense information, monochrome, light/dark backgrounds, print, and social crops as relevant. A presentation slide is not identity validation.
- Preserve source components/tokens and document variants, usage rules, export naming, font licensing, and asset provenance. Verify independent assets still read as one family.

### Graphic assets — color, print, and export integrity
- Decide screen versus print before authoring. Record dimensions, physical size/resolution where relevant, bleed, trim, safe area, transparency, and intended output profile; do not assume a generic CMYK profile is correct for every printer or paper.
- Keep a color-managed source. Convert to a printer/vendor-specified CMYK profile only when supplied; otherwise request the destination specification or deliver a clearly labeled RGB master with the limitation stated.
- Check rich black versus text black, overprint/knockout, spot colors, embedded/outlined font requirements, linked-image resolution, and PDF export settings when the job is print-bound. Verify the exported PDF opens and inspect separations/preflight when tools and destination specs allow.
- For screen assets, verify sRGB or explicitly requested wide-gamut output, transparency, pixel dimensions, and legibility at actual display size. Avoid repeated profile conversions.
**Filled example — graphic asset pack (illustrative; no artifact is claimed as created)**

- **Brief:** Identity pack for a fictional school robotics event: editable logo, square social tile, and A4 poster. Print vendor has not yet supplied a CMYK profile.
- **Decision:** GRAPHIC_ASSET. Keep an Inkscape SVG master; create sRGB screen output separately. Do not guess CMYK: request the printer profile/specification or label the RGB poster as provisional.
- **PROJECT_STATE:** Route = vector-first identity system. Unknowns = printer profile, bleed requirement, font embedding policy. Dependencies = licensed font and approved event copy. Next action = obtain printer specifications before declaring print-ready.
- **Acceptance / QA:** A1 logo geometry consistent across assets (vector inspection); A2 type legible at actual size (screen/print-size review); A3 A4 dimensions, bleed, trim, and safe area match vendor spec (preflight); A4 fonts/links/transparency verified; A5 print color conversion uses supplied profile. Unperformed checks remain NOT RUN; overall status starts UNVERIFIED.
- **Manifest:** editable SVG master; sRGB PNG social tile; provisional RGB poster or vendor-profiled PDF; font/linked-asset rights register; export dimensions and preflight report.
