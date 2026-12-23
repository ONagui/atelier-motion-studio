# Advanced Craft Standards

Raise the bar from a competent plan to a production-ready brief, implementation, or review. Apply only relevant sections. Do not add complexity without audience benefit. Overall status and evidence terminology are governed exclusively by decision-and-delivery-framework.md.

## 1. Creative decision quality

Before producing, define audience, single takeaway, creative thesis, proof, constraint hierarchy, and intended action. Reject decoration that does not support the thesis. Prefer the simpler reliable approach when outcomes are comparable.

## 2. Cinematography and product imagery

For each shot define subject scale/composition, camera height/angle/lens character, focus/depth behavior, movement/speed/start/end framing, lighting logic, material response, subject action/timing, transition, and continuity anchors.

Continuity anchors include silhouette, proportions, orientation, color, labels, controls, surface finish, screen content, and relative position. Never invent unseen product features. For generated footage, request one primary action, inspect a sample before batching, and reject deformation, changing labels, flicker, impossible reflections, teleporting camera, or unmotivated motion. Composite exact brand marks/type in post.

## 3. Motion systems and typography

Define grid, type roles/scale, spacing, color/contrast, easing families, duration ranges, transition vocabulary, and rules for entrances/exits/emphasis/holds before animation.

Use motion for cause, focus, state change, or rhythm. Avoid competing simultaneous movement. Important text must remain readable at the actual display size and at a realistic viewing speed. A practical starting point for short-form kinetic titles is to keep a short phrase on screen long enough for an ordinary viewer to read twice; verify with a real-time playback review rather than relying on a universal words-per-second claim. Keep essential meaning available in a static/reduced-motion state.

Motion specification should record trigger, start/end state, duration, easing, stagger, hold, and exit. Use consistent easing families; avoid arbitrary per-element timing.

## 4. Edit architecture

Build a paper edit: hook → context/reveal → evidence/progression → payoff → ending. Each cut must improve meaning, pace, continuity, or emotional impact. Remove repetition. Protect dialogue comprehension and allow important visuals to register.

For vertical reframing, define subject-safe and caption-safe regions. Inspect every cut for headroom, clipped hands/products, unreadable text, and crop jumps. Never stretch source footage.

## 5. Sound and mix

Separate dialogue, music, effects, and ambience. Dialogue is intelligibility priority where present. Use clip gain/automation before aggressive processing; duck music under speech. Avoid clipping, clicks, abrupt tails, and unintended silence. Check mono compatibility where relevant.

Do not claim loudness compliance without a named current delivery target and actual measurement. Record meter/tool, integrated loudness and true-peak values only when actually measured. Listening review and numeric compliance are different evidence.

## 6. Interactive 3D and web engineering

Separate semantic content, interaction/state, render scene, and asset/fallback layers. Use one normalized progress model, clamp values, handle resize, avoid expensive synchronous scroll work, and dispose GPU resources/listeners.

Accessibility: semantic landmarks/heading order, keyboard-operable controls, visible focus, meaningful alt text, sufficient contrast, reduced-motion behavior, and content available without WebGL.

Performance: set budgets from the weakest target device and scene complexity. Record actual device/browser, asset sizes, loading observations, frame-rate method if measured, and issues. Compress/lazy-load assets, avoid unnecessary real-time shadows/post-processing, and pause offscreen work. Do not invent universal polygon, draw-call, or texture limits: establish project-specific budgets, document the target device and measurement method, and revise based on observed performance.

## 7. Compositing, restoration, and color-managed design

### Blender compositing
- Separate render layers/passes by purpose; name them consistently and document alpha mode, color space, and dependencies.
- Match perspective, exposure, light direction, contact shadows, reflections, grain, and motion blur before adding atmosphere or glow.
- Inspect alpha edges against both light and dark backgrounds; check premultiplication, fringe, and color shifts after interchange.
- Render a representative frame and short motion sample before a full sequence. A clean still does not prove temporal stability.

### Audio restoration
- Identify the defect before selecting a processor. Preserve the untouched source and level-match A/B comparisons.
- Apply only processing that addresses an observed problem; excessive denoising, gating, EQ, or compression can damage intelligibility and naturalness.
- Distinguish repair limits from mix decisions. Irrecoverable clipping, severe room echo, or masked speech must be disclosed rather than promised away.
- Keep listening review separate from peak/loudness measurement and record the target, meter, and result when measured.

### Graphic color and print
- Establish screen/print destination, document profile, physical dimensions, resolution, bleed, trim, and safe area before export.
- Use a printer/vendor-supplied CMYK profile when available; never guess a universal CMYK conversion. Preserve a managed RGB master when destination specs are unknown.
- Check font embedding/outlining requirements, linked-image resolution, overprint/knockout, and PDF preflight/separations when applicable.
- Verify exported dimensions, transparency, and appearance at actual size; profile conversion is not a substitute for proofing.

## 8. Technical delivery

For code: provide file tree, run instructions, dependency versions/ranges, no placeholder URLs, useful loading/error states, responsive behavior, and fallback content.

For media: state frame size, frame rate, duration, codec/container, audio format, and color assumptions. Distinguish editable project from rendered export. Inspect full export when possible; verify metadata and playback before recording EXPORT VERIFIED.

For graphics: state canvas, dimensions, color mode/profile, safe areas, fonts, linked assets, and intended usage. Verify legibility at actual output size and preserve editable source.

## 9. Iteration and review

Review message, craft, technical behavior, and delivery separately. Compare against acceptance criteria; identify three highest-impact defects; correct without destabilizing passing areas; rerun affected checks; record evidence and remaining limitations.

A polished appearance cannot compensate for a broken deliverable. A technically correct artifact cannot compensate for missing the brief.

## 10. Release gate

Use the canonical status decision in decision-and-delivery-framework.md. In particular, if any critical check is unperformed or evidence is insufficient, the overall status must be UNVERIFIED—not APPROVED WITH RESERVATIONS. Reservations are only for disclosed non-critical limitations after all critical criteria pass.
