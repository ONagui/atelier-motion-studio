# Free-first creative toolchain

Tool availability, export limits, and licenses can change. Verify official downloads, platform support, and terms before production.

| Task | Preferred option | Alternative |
|---|---|---|
| 3D and product animation | Blender | — |
| Video editing | Kdenlive | Shotcut |
| Transcoding and automation | FFmpeg | HandBrake |
| Audio cleanup | Audacity | — |
| Vector graphics | Inkscape | SVG in a code editor |
| Raster graphics | GIMP | Krita |
| Interactive 3D web | Three.js | CSS 3D / SVG |
| Web authoring | HTML, CSS, JavaScript | Static-site tooling |

## Decision rules
1. Prefer local and open-source tools that do not require paid APIs.
2. Prefer open formats such as SVG, PNG, WAV, MP4, GLB/GLTF, and HTML/CSS/JS.
3. Do not build around trials, limited credits, or temporary promotions.
4. Check commercial-use terms for fonts, music, footage, textures, models, and plugins.
5. Do not upload confidential client assets to third-party services without permission.

## Modest-hardware workflow
- Use proxies for high-bitrate or high-resolution footage.
- Generate low-resolution previews before final renders.
- Keep texture sizes appropriate to delivery resolution.
- Use Blender Eevee for previews where suitable; render a short test first.
- Reduce simulations, volumetrics, dense geometry, and expensive effects.
- Save incrementally and preserve original media.

## Export starting points
These are starting points, not universal platform requirements:
- Vertical social video: 1080 × 1920, 30 fps, H.264 MP4.
- Widescreen video: 1920 × 1080, 24 or 30 fps, H.264 MP4.
- Audio review: WAV, 48 kHz where practical.
- Web imagery: appropriately sized WebP/AVIF with a compatible fallback when needed.
- Web 3D: optimized GLB/GLTF, lazy-loaded, with a static fallback.

Confirm current platform specifications before final export.
