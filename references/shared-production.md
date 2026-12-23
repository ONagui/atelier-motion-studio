# Shared production references

Load only the subsection needed.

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
