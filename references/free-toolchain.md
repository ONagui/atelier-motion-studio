# Free-first Creative Toolchain

This is a practical selection guide, not a guarantee that every feature, asset, build, or commercial use is free. Snapshot reviewed: 2026-12-22. Re-check official release pages, OS support, binary build options, licenses, and platform delivery requirements at project start; versions and terms change.

## Tool decision matrix

| Need | Primary | Alternative/fallback | Boundary |
|---|---|---|---|
| 3D modeling, animation, rendering | Blender | Kdenlive + Inkscape/GIMP for 2.5D/still-based motion | No full like-for-like replacement is assumed; the fallback changes the deliverable from true 3D to composited 2D. |
| Timeline editing | Kdenlive | Shotcut | Verify codecs, hardware decode/encode, proxy workflow. |
| Media probe/transcode | FFmpeg | HandBrake for common transcodes | Exact filters and codecs depend on the installed build. |
| Audio editing/cleanup | Audacity | Kdenlive audio tools | Use a dedicated meter for numeric loudness claims. |
| Vector graphics | Inkscape | SVG edited directly | Verify font substitution and SVG compatibility. |
| Raster/compositing | GIMP | Krita | Preserve layers and color-profile intent. |
| Interactive 3D web | Three.js | CSS/SVG/2D | Use 2D when it meets the story with less performance cost. |
| Web authoring | HTML/CSS/JS | Static-site tooling | Pin dependencies and provide run instructions. |
| Captions/transcripts | Subtitle editor or editor caption tools | SRT/VTT edited as text | Always correct automatic transcription against the actual speech. |

## Selection and compatibility procedure

1. Translate the brief into required operations, not product names.
2. Choose the smallest tool set that satisfies every must-have.
3. Record OS/version, CPU/GPU/RAM, target browser/device, and available storage when relevant.
4. Verify the exact required feature in the installed version; a tool being free does not mean every codec, plugin, cloud feature, asset, or service is free.
5. Verify application license and asset licenses separately. Check fonts, music, footage, models, textures, plugins, and generated assets for the intended use, including commercial use.
6. Prefer local processing for private client assets unless upload permission is explicit.
7. Test one representative file, shot, or scene before committing the full project.
8. Record exact app version, OS, important settings, dependency versions, and fallback in PROJECT_STATE.md.

### License and version record

Do not guess a license from the application name. Record the exact installed release and inspect its bundled license/about page or official repository. Common project licenses include Blender GPL-3.0-or-later, Kdenlive GPL-3.0-or-later, Audacity GPL-3.0-or-later, Inkscape GPL-3.0-or-later, and GIMP GPL-3.0-or-later; FFmpeg licensing depends on build configuration and enabled libraries. These application licenses do not grant rights to third-party assets. Verify the actual build and current license before distribution.

Official starting points:
- Blender: https://www.blender.org/download/ and https://docs.blender.org/manual/en/latest/
- FFmpeg: https://ffmpeg.org/download.html and https://ffmpeg.org/ffmpeg.html
- Kdenlive: https://kdenlive.org/en/download/ and https://docs.kdenlive.org/
- Shotcut: https://shotcut.org/download/
- Audacity: https://www.audacityteam.org/download/
- Inkscape: https://inkscape.org/release/
- GIMP: https://www.gimp.org/downloads/
- Three.js: https://threejs.org/docs/

## Reproducible starting parameters

These are starting points for a test render/export, not universal delivery specifications. Change them when the platform, source media, scene, hardware, or quality target requires it.

### FFmpeg: inspect and create a review MP4

Inspect streams and metadata first:

```bash
ffprobe -v error -show_format -show_streams -of json input.mp4
```

Create a broadly compatible H.264 review copy from a supported input:

```bash
ffmpeg -i input.mov -map 0:v:0 -map 0:a? -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart review.mp4
```

Starting range: CRF 18–23 (lower means larger/higher-quality output); preset medium balances speed and compression. Confirm the input has the intended streams, and inspect the result with ffprobe and full playback. Do not copy this command blindly for variable-frame-rate, HDR, interlaced, multi-audio, alpha, or unusual color workflows.

### Blender: representative preview before final render

- Choose Eevee for fast look-development when its lighting/material behavior is adequate; use Cycles only when the scene needs its path-tracing behavior and the hardware/time budget allows it.
- Render a short frame range or a single representative frame before the full sequence.
- Starting preview: 25–50% render scale and low sample counts; enable denoising only after checking for detail loss.
- Starting final test: 100% scale and a moderate sample count (for example 64–128 in Cycles), then compare noise, render time, and denoising artifacts on the actual scene.
- Use the target output resolution and frame rate only after the brief/platform is known. Save incrementally and render to an image sequence when interruption recovery matters.
- Record Blender version, engine, resolution, frame range, samples, denoiser, device, and color-management transform. Do not claim a render time estimate without a test on the target machine.

### Web contrast, captions, and motion

- Contrast starting criterion: WCAG AA 4.5:1 for ordinary text and 3:1 for large text. Measure foreground/background pairs; do not judge by color appearance alone.
- Keyboard focus: visible and not obscured; test the actual tab sequence and interactive states.
- Captions: verify every word against speech, timing, punctuation, speaker changes, and safe placement. A practical starting layout is no more than two lines at once; adjust font size and line breaks at the actual phone/display size. Do not treat auto-caption output as verified.
- Motion: use a small number of easing families. A starting duration range for UI/graphic transitions is roughly 180–500 ms; longer cinematic moves should be paced to the narrative. Check reduced-motion behavior and provide an immediate/static equivalent for essential information.
- Performance: measure on the weakest target device. Record device/browser, page weight, largest assets, loading behavior, and observed interaction/frame-rate issues. Never substitute a desktop estimate for mobile testing.

### Audio measurement

- Dialogue clarity is a listening requirement; loudness compliance is a separate measurement.
- For a named EBU R128 broadcast delivery, the reference target is -23 LUFS integrated with a maximum true peak of -1 dBTP. This is not a universal social-video target; use the destination's current specification when it differs.
- For an unspecified web/social delivery, avoid inventing an integrated loudness target. Prevent clipping, retain headroom, listen on headphones and a small speaker, and report numeric values only when a suitable meter actually measured them.
- Record meter name/version, measurement mode, integrated loudness, true peak, and target whenever compliance is claimed.

## Free-first workflow patterns

- Product film: Blender for controlled 3D; Kdenlive/Shotcut for edit; Audacity or editor tools for audio; FFmpeg for inspection/conversion.
- Short-form edit: Kdenlive/Shotcut for timeline; FFmpeg for probing/conversion; correct SRT/VTT captions against speech.
- Motion graphics: Inkscape/SVG for vector assets; Blender or editor keyframes for animation; keep type editable.
- Sound: Audacity for cleanup/edit; editor for sync/mix; measure only against a named target.
- Graphic assets: Inkscape for vector-first work; GIMP/Krita for raster; preserve source and export variants.
- Scroll web: semantic HTML/CSS/JS first; Three.js only when spatial interaction materially improves understanding.

## Modest-hardware workflow

Use proxies for high-bitrate media; low-resolution previews; textures matched to output; Eevee previews where suitable; short representative renders; reduced simulations, volumetrics, geometry, particles, and post-processing; incremental saves; and preserved originals. Prefer a stable complete output over unstable overspecification.

## Fallback ladder

1. Same result in an already available local tool.
2. Lower-complexity version that still satisfies the acceptance criteria.
3. Explicitly approved 2.5D/still-based substitute when true 3D is unavailable.
4. Manual but reproducible workflow.
5. Mark the blocked feature UNAVAILABLE and deliver the remaining work.

Never silently replace a requested feature with a materially different result.
