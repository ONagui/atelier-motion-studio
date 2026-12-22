# Advanced Craft Standards

This reference raises the bar from a competent plan to a production-ready brief, implementation, or review. Apply only the sections relevant to the deliverable. Do not add complexity that does not improve the audience's experience.

## 1. Creative decision quality

Before producing, write:
- **Audience:** who this is for and what they already know.
- **Single takeaway:** what they should understand, feel, or do.
- **Creative thesis:** one sentence connecting the message to the visual idea.
- **Proof:** what visual, factual, or interactive evidence supports the message.
- **Constraint hierarchy:** non-negotiable requirements, trade-offs, and optional polish.

Reject decorative choices that do not support the thesis. When two approaches are equally viable, choose the simpler, more reliable one.

## 2. Cinematography and product imagery

For every shot, define:
- subject scale and composition;
- camera height, angle, lens character, focus/depth behavior;
- camera movement, speed, start/end framing, and motivation;
- key/fill/rim or practical-light logic;
- material response and reflection control;
- subject action and exact temporal progression;
- transition logic and continuity anchors.

Continuity anchors include product silhouette, proportions, orientation, color, labels, ports/buttons, surface finish, screen content, and relative position. Do not invent hidden product features. If source photos do not establish a detail, label it unknown and avoid presenting it as fact.

For generated footage, request one primary action per shot. Use reference images where the tool supports them. Inspect the first output before generating a batch. Reject deformed geometry, changing labels, inconsistent hands, flicker, impossible reflections, camera teleportation, or unmotivated motion. Use compositing or post-production for exact brand marks and typography.

## 3. Motion systems and visual hierarchy

Define a small motion system before animating:
- spacing and alignment grid;
- type roles and scale hierarchy;
- easing families and duration ranges;
- transition vocabulary;
- rules for entrances, exits, emphasis, and holds.

Use motion to communicate cause, focus, state change, or rhythm. Avoid stacking multiple competing movements. Preserve readable hold time for important text. Check motion at the actual delivery size, not only on a large preview.

## 4. Edit architecture

Build a paper edit before polishing:
1. Hook.
2. Context or reveal.
3. Evidence / progression.
4. Payoff.
5. Clear ending or call to action.

For each cut, ask whether it improves meaning, pace, continuity, or emotional impact. Remove a shot if it repeats information without adding value. Protect dialogue comprehension and allow important visuals to register. Use transitions only when they communicate a spatial, temporal, or conceptual relationship.

For vertical reframing, define a subject-safe region and caption-safe region. Inspect every cut for headroom, clipped hands/products, unreadable text, and changing crop position. Never stretch the source.

## 5. Sound and mix

Treat dialogue, music, effects, and ambience as separate roles. Dialogue is the intelligibility priority. Use ducking rather than simply lowering all sound. Avoid clipping and abrupt tails. Check transitions for clicks, unnatural silence, and mismatched ambience. Review on headphones and a small speaker when possible. Do not claim loudness compliance without measuring it against the target platform's current specification.

## 6. Interactive 3D and web engineering

Separate the experience into:
- semantic content layer;
- interaction/state layer;
- visual scene/render layer;
- asset loading and fallback layer.

Use one normalized progress/state model rather than unrelated scroll calculations across components. Clamp progress, handle resize, and avoid expensive synchronous work in scroll handlers. Avoid layout thrashing. Dispose GPU resources and event listeners when components are removed. Provide loading, error, reduced-motion, and no-WebGL states.

Accessibility requirements:
- semantic landmarks and heading order;
- keyboard-operable controls and visible focus;
- meaningful alternative text;
- sufficient contrast;
- reduced-motion behavior;
- content that remains available when WebGL fails.

Performance requirements:
- set a polygon/texture/draw-call budget appropriate to the target;
- compress and lazy-load assets;
- avoid unnecessary real-time shadows and post-processing;
- pause or reduce offscreen work;
- test on the weakest target device available;
- report the actual device/browser and observed issues.

Do not add a 3D canvas merely because the brief says "3D". If the intended story works better with CSS, SVG, or still imagery, explain and choose the lighter solution.

## 7. Technical delivery standards

For code projects:
- include a clear file tree and run instructions;
- pin or document dependencies;
- avoid placeholder URLs and undeclared external assets;
- provide useful error/loading states;
- keep configuration separate from content where practical;
- include responsive behavior and fallback content;
- make the simplest successful path easy to run.

For media projects:
- state frame size, frame rate, duration, codec/container, audio format, and color assumptions;
- distinguish timeline/project files from rendered exports;
- inspect the entire final export when possible;
- verify metadata and playback before marking EXPORT VERIFIED.

## 8. Iteration and review

Use this loop:
1. Compare artifact against the acceptance criteria.
2. Identify the three highest-impact defects.
3. Correct those defects without destabilizing passing areas.
4. Re-run only the affected checks.
5. Record evidence and remaining limitations.

Use separate reviews for:
- **message:** is the intended meaning clear?
- **craft:** are composition, motion, timing, sound, and detail convincing?
- **technical:** does it run, render, export, and adapt as required?
- **delivery:** can the user open, edit, and continue the work?

A polished appearance cannot compensate for a broken deliverable. A technically correct deliverable cannot compensate for missing the brief.

## 9. Release gate

Do not call a deliverable complete until:
- all critical acceptance criteria are mapped to evidence;
- known defects are fixed or disclosed;
- source and output files are inventoried;
- required run/export instructions are present;
- the final status matches the strongest evidence actually collected.

If a critical check cannot be performed in the current environment, status must remain UNVERIFIED or APPROVED WITH RESERVATIONS, as appropriate.
