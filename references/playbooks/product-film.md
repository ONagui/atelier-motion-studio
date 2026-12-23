# PRODUCT_FILM playbook

Load only for PRODUCT_FILM work.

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

