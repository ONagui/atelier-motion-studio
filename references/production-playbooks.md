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
4. Define a small motion vocabulary: entrance, emphasis, transition, exit, hold.
5. Use consistent easing families; motion must communicate hierarchy/state.
6. Preserve readable hold time at actual delivery size.
7. Synchronize to meaning/audio beats, not every beat indiscriminately.
8. Check clipping, line breaks, contrast, safe areas, reduced-motion/static alternative.
9. Export and inspect a representative section before full render.
10. Keep type, graphics, and background separable in source where practical.

Motion spec:
| Element | Start/end state | Trigger | Duration | Easing | Delay/stagger | Readability check | Exit |
|---|---|---|---|---|---|---|---|

Avoid competing movement. Never claim text readability without checking at final display size.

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
