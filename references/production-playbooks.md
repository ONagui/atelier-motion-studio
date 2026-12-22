# Production Playbooks

Use these playbooks as execution recipes. Adapt them to the actual tools available; do not claim a step was completed unless its output exists and was inspected.

## A. Cinematic product commercial

### Required outputs
1. Creative brief and one-sentence concept.
2. Product identity/continuity lock.
3. Timed shot list and storyboard.
4. Asset and rights inventory.
5. Shot prompts or capture instructions.
6. Edit plan, sound plan, and end card.
7. Export and QA report.

### Workflow
1. Identify the single product benefit or emotion the film must communicate.
2. Select one visual metaphor that supports that message.
3. Design a 15–30 second structure unless the brief specifies otherwise.
4. Use 4–7 purposeful shots; each shot must add new information.
5. Lock product appearance and brand details before generating or shooting.
6. Generate/capture one test shot and inspect it before producing variations.
7. Assemble a rough cut before adding complex transitions or effects.
8. Add titles and logos in post-production for accuracy.
9. Mix voice, music, and effects; inspect on headphones and phone speakers.
10. Export a short review copy, inspect it, then produce the final only after critical issues are fixed.

### Shot-list schema
| # | Time | Story purpose | Framing | Camera | Subject action | Light/material | Transition | Sound |
|---|---|---|---|---|---|---|---|---|

### Prompt construction
Use this order:
- Subject identity and non-negotiable product details.
- Environment and composition.
- Camera position, lens character, and movement.
- Lighting and material response.
- One primary action and its timing.
- Start and end state.
- Continuity constraints.
- Negative constraints (unwanted text, extra objects, deformation, camera shake, etc.).

Avoid asking a generative model to perform multiple unrelated actions in one shot. Keep logos, labels, and fine print as post-production overlays whenever possible.

## B. Scroll-driven 3D website

### Required outputs
1. Content outline and story arc.
2. Chapter/state map.
3. Responsive wireframe.
4. Working HTML/CSS/JS source.
5. Asset/dependency inventory.
6. Fallback and accessibility plan.
7. Runtime and browser QA report.

### Chapter map
| Chapter | Scroll range | Scene/object state | Camera state | Text/content | Transition | Reduced-motion fallback |
|---|---|---|---|---|---|---|

### Workflow
1. Write the story in plain text first. It must make sense without animation.
2. Define 3–7 chapters and the exact state change in each.
3. Build semantic HTML content and responsive layout before adding 3D.
4. Add sticky scene behavior only where it improves the story.
5. Add Three.js only if a static image/CSS treatment cannot communicate the idea as well.
6. Keep scroll progress mapped to a normalized 0–1 value; clamp values and avoid layout reads in hot loops.
7. Use requestAnimationFrame or observer-driven updates; avoid expensive work on every scroll event.
8. Add loading, error, reduced-motion, and no-WebGL states.
9. Test keyboard, touch, mouse, narrow viewport, and fast scrolling.
10. Verify no console errors and that all essential information remains accessible.

### Engineering guardrails
- Pin dependency versions when practical.
- Avoid unnecessary frameworks for a single-page experience.
- Use local assets where privacy and reliability matter.
- Compress images and 3D assets; lazy-load non-critical content.
- Avoid huge textures, excessive lights, expensive post-processing, and high-poly meshes.
- Do not depend on a remote asset URL that has not been checked.
- Include a short README with run instructions.

## C. Short-form video edit

### Required outputs
1. Source inventory and media specs.
2. Story/edit outline.
3. Timeline notes.
4. Captions/subtitles where requested.
5. Exported review file and final file, if tools permit.
6. QA report.

### Workflow
1. Inspect source duration, orientation, frame rate, audio, and resolution.
2. Identify hook, core information, proof/payoff, and ending.
3. Remove dead time without damaging meaning or natural speech.
4. Reframe for destination format; preserve subject and text.
5. Add captions with safe margins and verify against the audio.
6. Balance dialogue, music, and effects.
7. Check color continuity, transitions, and pacing.
8. Export and play through the entire file; inspect beginning, middle, and end.

### Vertical reframing rules
Never stretch the original image. Prefer subject tracking/cropping. If important content is lost, use a designed background extension or split composition. Preserve original audio and timing unless the user asks for a change.

## D. Recovery when generation or rendering fails

1. Identify whether failure is caused by tool access, quota, unsupported format, missing asset, prompt ambiguity, or hardware.
2. Preserve successful outputs.
3. Reduce complexity before changing the creative direction.
4. Test one small segment or one representative shot.
5. Use a local/open alternative if available.
6. If no viable path remains, deliver the finished planning/source work and label the blocked render/export UNAVAILABLE.
