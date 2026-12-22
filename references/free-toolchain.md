# Free-first creative toolchain

This guide is a decision aid, not a promise that every feature or asset is free. Verify official downloads, operating-system support, licensing, export limits, and current terms before production.

| Need | First choice | Alternative | Use when |
|---|---|---|---|
| 3D / product animation | Blender | — | Modeling, lighting, animation, rendering |
| Video editing | Kdenlive | Shotcut | Timeline editing, titles, audio, exports |
| Media conversion / automation | FFmpeg | HandBrake | Batch conversion, trimming, codecs, inspection |
| Audio cleanup | Audacity | — | Noise reduction, cleanup, levels |
| Vector design | Inkscape | SVG in code editor | Logos, icons, diagrams, titles |
| Raster design | GIMP | Krita | Image cleanup, compositing, textures |
| Interactive 3D web | Three.js | CSS 3D / SVG | Only when 3D adds real narrative value |
| Web authoring | HTML/CSS/JavaScript | Static-site tooling | Responsive, deployable sites |

## Selection rules

1. Prefer open-source/local tools that do not require paid APIs or cloud credits.
2. Choose the fewest tools that can complete the brief; avoid tool collecting.
3. Prefer editable/open formats: SVG, PNG, WAV, MP4, GLB/GLTF, HTML/CSS/JS.
4. Check whether the app itself, plugins, fonts, music, models, textures, and export features have separate terms.
5. Do not build a critical workflow around trials, promotional credits, or a feature that may disappear.
6. Do not upload confidential client assets to third-party services without permission.
7. If a tool requires installation, give official download guidance and a fallback that does not depend on it.

## Modest-hardware workflow

- Use proxies for high-bitrate/high-resolution footage.
- Generate low-resolution previews before final renders.
- Keep texture sizes appropriate to output resolution.
- Use Blender Eevee for previews when suitable; render a short representative test first.
- Reduce simulations, volumetrics, dense geometry, particles, and expensive effects.
- Close unnecessary applications during heavy renders.
- Save incrementally and preserve original media.
- Prefer a complete, clean 1080p result over an unstable, oversized project.

## Export starting points

These are starting points, not universal platform requirements:
- Vertical social video: 1080 × 1920, 30 fps, H.264 MP4.
- Widescreen video: 1920 × 1080, 24 or 30 fps, H.264 MP4.
- Audio review: WAV, 48 kHz where practical.
- Web imagery: appropriately sized WebP/AVIF with a compatible fallback where needed.
- Web 3D: optimized GLB/GLTF, lazy-loaded, with a static fallback.

Confirm the destination platform's current specifications before final export.

## Fallback ladder

When the preferred tool is unavailable, use this order:
1. Same result with an already available local tool.
2. A simpler open format or reduced-complexity version.
3. A manual but reproducible workflow.
4. Clearly mark the blocked feature as UNAVAILABLE and deliver the remaining work.

Never silently replace a requested feature with a materially different result.
