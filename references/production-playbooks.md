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
- For Blender composites, name render passes/layers deliberately (for example, beauty, shadow, emission, and utility masks); verify alpha interpretation and premultiplication at the handoff. A pass that exists is not proof that its values are useful.
- Match camera perspective, focal character, horizon, light direction, contact shadow, grain, and motion blur before adding decorative effects. Review a representative frame at 100% and in motion.
- **Example — product film:** Brief: a 15-second launch film for a supplied desk lamp, using three approved photos and no paid generation. Classification: PRODUCT_FILM. Route: build a 4-shot 2.5D sequence from the real photos, with restrained parallax and separately typeset labels; use Blender only if a genuine 3D asset is supplied. Critical checks: silhouette/label fidelity, no invented controls or features, readable end card, audio clarity, and full export playback. Delivery: editable composition, original-image register, shot timing, export specs, and QA evidence. Mark any unrendered step UNVERIFIED.

### Motion graphics — complex timing and compositing
- Build a timing map before keyframing: sequence duration, beat/phrase boundaries, entrance, emphasis, hold, exit, and transition overlap. Use a master frame rate and frame-based timing for deterministic exports.
- Animate hierarchy in passes: primary message first, supporting labels second, decorative accents last. If all elements compete for attention, remove motion rather than accelerating everything.
- Use motion blur selectively; inspect thin strokes, small type, and fast movement for rasterization, clipping, and temporal shimmer. Check alpha edges and color shifts when compositing across applications.
- **Example — standalone motion graphic:** Brief: a 10-second animated explainer title for one factual statement. Classification: MOTION_GRAPHICS, not HYBRID. Route: vector type/shape layers with three timing beats and a static final frame. Critical checks: reading order is clear without motion, all wording matches approved copy, text remains readable at target size, transitions do not clip, and the export matches the requested frame rate/dimensions. Delivery: editable source, font/asset notes, preview, final export, and playback evidence.

### Sound — restoration, dialogue, and mix control
- Diagnose before processing: identify hum, broadband noise, clicks, clipping, room echo, plosives, and masking separately. Preserve an untouched source and compare processed audio at matched perceived level to avoid mistaking loudness for improvement.
- Use the least destructive order that fits the defect: clip repair/de-click → high-pass only when rumble is present → modest noise reduction → corrective EQ → compression/automation → de-essing if needed → limiting only for a defined peak ceiling. Do not stack processors by habit.
- Noise reduction can create watery/metallic artifacts; room reverb cannot reliably be removed without trade-offs. If speech is damaged or masked, disclose the limit rather than promising pristine restoration.
- **Example — sound design:** Brief: clean narration and create a subtle 20-second ambience/effects bed for a product reveal. Classification: SOUND. Route: dialogue-led session with separate voice, ambience, music, and effects tracks; use clip gain/automation before compression. Critical checks: words remain intelligible, no clicks/clipping/abrupt tails, mono fold-down remains usable where required, and any loudness claim has a named target plus meter evidence. Delivery: editable session, source/rights register, WAV master and review copy, listening notes, and separate measurement record.

### Graphic assets — color, print, and export integrity
- Decide screen versus print before authoring. Record dimensions, physical size/resolution where relevant, bleed, trim, safe area, transparency, and intended output profile; do not assume a generic CMYK profile is correct for every printer or paper.
- Keep a color-managed source. Convert to a printer/vendor-specified CMYK profile only when supplied; otherwise request the destination specification or deliver a clearly labeled RGB master with the limitation stated.
- Check rich black versus text black, overprint/knockout, spot colors, embedded/outlined font requirements, linked-image resolution, and PDF export settings when the job is print-bound. Verify the exported PDF opens and inspect separations/preflight when tools and destination specs allow.
- For screen assets, verify sRGB or explicitly requested wide-gamut output, transparency, pixel dimensions, and legibility at actual display size. Avoid repeated profile conversions.
- **Example — graphic asset pack:** Brief: a small identity pack for a fictional school robotics event: logo, square social tile, and A4 poster. Classification: GRAPHIC_ASSET. Route: Inkscape vector master with linked raster assets only where necessary; create screen and print exports separately. Critical checks: consistent logo geometry, readable type at intended sizes, correct bleed/safe area for the poster, embedded/available fonts, documented profile assumptions, and verified export dimensions/transparency. Delivery: SVG source, PDF print file, PNG social tile, font/asset register, and QA report.
