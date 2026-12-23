# MOTION_GRAPHICS playbook

Load only for MOTION_GRAPHICS work.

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

