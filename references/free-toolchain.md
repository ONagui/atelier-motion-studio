# Free-first Creative Toolchain

This is a selection guide, not a guarantee that every feature, asset, or commercial use is free. Verify official downloads, current terms, OS support, licensing, export limits, and exact feature availability before committing. Prefer local/open workflows when they meet the brief.

## Tool decision matrix

| Need | Primary option | Alternative | Typical role | Verify before use |
|---|---|---|---|---|
| 3D modeling/animation/render | Blender | — | Product scenes, lighting, animation, render | GPU/API support, render engine, project complexity, asset licenses |
| Timeline video editing | Kdenlive | Shotcut | Cutting, titles, audio tracks, export | Codec support, hardware decode/encode, proxy workflow |
| Media inspection/conversion | FFmpeg | HandBrake | Probe, transcode, trim, batch processing | Exact codec/container options and command behavior |
| Audio editing/cleanup | Audacity | Kdenlive audio tools | Cleanup, edits, fades, basic processing | Plugin availability, sample format, non-destructive needs |
| Vector graphics | Inkscape | SVG in editor | Logos, diagrams, scalable titles | Font handling, SVG compatibility, color profile |
| Raster/compositing | GIMP | Krita | Retouching, textures, compositing | Layer/export behavior, color management |
| Interactive 3D web | Three.js | CSS/SVG/2D | Spatial product interaction | Browser/WebGL support, mobile performance, bundle/asset size |
| Web authoring | HTML/CSS/JS | Static-site tooling | Responsive semantic sites | Build/deploy environment, dependency/license terms |
| Captions/transcripts | Existing editor tools | Manual timed captions | Subtitle creation and correction | Language accuracy, timing, export format, privacy |

## Selection procedure

1. Translate the brief into required operations, not brand names.
2. Choose the smallest tool set covering all required operations.
3. Confirm platform/OS compatibility and hardware needs.
4. Verify that required feature is available without payment, credits, or time-limited trial.
5. Check licenses for application, plugins, fonts, music, footage, models, textures, and generated assets separately.
6. Check whether local processing is needed for privacy.
7. Test one representative file/shot before committing the full project.
8. Record tool name/version, OS, key settings, and fallback in PROJECT_STATE.md.

## Free-first workflow patterns

- Product film: Blender for controlled 3D; editor for cut/titles; Audacity or editor tools for audio; FFmpeg for inspection/conversion.
- Short-form edit: Kdenlive or Shotcut for timeline; FFmpeg for probing/conversion; editor or manual workflow for captions.
- Motion graphics: Inkscape/SVG for vector assets; editor or Blender for animation; keep typography editable until final export.
- Sound: Audacity for cleanup/edit; editor for sync/mix; measure delivery targets only with a suitable meter.
- Graphic assets: Inkscape for vector-first work; GIMP/Krita for raster work; preserve source and export variants.
- Scroll web: semantic HTML/CSS/JS first; Three.js only when spatial interaction justifies its performance and maintenance cost.

## Export starting points (not universal platform requirements)

- Vertical social video: 1080×1920, 30 fps, H.264 MP4.
- Widescreen video: 1920×1080, 24 or 30 fps, H.264 MP4.
- Audio review/master: WAV; choose sample rate/bit depth based on source and delivery target.
- Web images: responsive WebP/AVIF with compatible fallback when needed.
- Web 3D: optimized GLB/GLTF, lazy-loaded, with static fallback.

Confirm the destination platform's current requirements before final export. Do not invent bitrate, loudness, or codec requirements when the target is unknown.

## Modest-hardware workflow

Use proxies for high-bitrate media; low-resolution previews; texture sizes matched to output; Eevee previews when appropriate; short representative renders; reduced simulations/volumetrics/geometry/particles; incremental saves; and preserved originals. Prefer stable, complete 1080p output over unstable overspecification.

## Fallback ladder

1. Same result in an already available local tool.
2. Simpler open format or reduced-complexity version.
3. Manual but reproducible workflow.
4. Mark blocked feature UNAVAILABLE and deliver remaining work.

Never silently replace a requested feature with a materially different result.
