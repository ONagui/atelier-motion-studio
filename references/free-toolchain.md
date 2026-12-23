# Free-first Creative Toolchain

This is a practical selection guide, not a guarantee that every feature, asset, build, or commercial use is free. Documentation baseline: 2026-12-22; no installed tool version is implied. Re-check official release pages, OS support, binary build options, licenses, and platform delivery requirements at project start; versions and terms change.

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

Do not guess a license from the application name. Record the exact installed release and inspect its bundled license/about page or official repository; license family and version can differ by application release, distribution, and enabled build options. FFmpeg licensing in particular depends on build configuration and enabled libraries. Application licenses do not grant rights to third-party assets. Verify the actual build and current license before distribution.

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

## Software product toolchain and deployment

Choose tools by existing repository, team familiarity, supported runtime, security maintenance, hosting constraints, and total operating cost. Do not select a stack from trend alone.

| Need | Free/open-source-first candidates | Verify before choosing |
|---|---|---|
| Version control | Git; hosted Git forge or self-hosted remote | Repository access, branch protections, backups, license |
| Web UI | HTML/CSS/TypeScript; React/Vue/Svelte or server-rendered framework | Current supported version, accessibility, bundle/runtime cost |
| Backend/API | Python (FastAPI/Django), Node.js (Express/Nest), or existing server stack | Runtime support, security advisories, deployment compatibility |
| Data | SQLite for local/single-user prototypes; PostgreSQL for concurrent multi-user systems | Concurrency, backups, migrations, access controls, hosting |
| Testing | pytest, Vitest/Jest, Playwright, framework-native test tools | Browser/runtime compatibility, reproducibility, CI time |
| Quality/security | Formatter, linter, type checker, dependency audit, secret scan, static analysis | False positives, supported language versions, data handling |
| Packaging/deploy | Docker/Compose where useful; platform build/deploy pipeline | Free-tier limits, sleep/quotas, persistence, TLS, region, egress, ownership |

**Selection rules**
- Prefer an existing, supported stack if it meets requirements; avoid migrations without a measurable reason.
- Keep the architecture modular but simple. A well-structured monolith is usually a better starting point than microservices for a small business system.
- Separate client, server, domain rules, persistence, and integrations. Keep secrets server-side.
- Use migrations and backups before changing persistent data. Never assume a free hosting tier includes durable storage or backups.
- Pin dependency versions or lock them; check official release/security advisories for critical dependencies.
- Verify free-tier restrictions, commercial-use terms, data location, privacy terms, inactivity/sleep behavior, build minutes, database persistence, and upgrade pricing before relying on a host.
- Deployment is a separate capability: local filesystem access does not imply access to the user's hosting account, domain, database, or production secrets.

## Fallback ladder

1. Same result in an already available local tool.
2. Lower-complexity version that still satisfies the acceptance criteria.
3. Explicitly approved 2.5D/still-based substitute when true 3D is unavailable.
4. Manual but reproducible workflow.
5. Mark the blocked feature UNAVAILABLE and deliver the remaining work.

Never silently replace a requested feature with a materially different result.


## OS-aware installation and version control

Use the official download page first. Package managers are conveniences, not proof that a package is current or identical to the vendor build.

| Environment | Preferred path | Verify before production |
|---|---|---|
| Windows 10/11 | Official installer; use WinGet only after confirming the exact package ID and publisher. | App version, bundled FFmpeg/codecs, GPU driver, install architecture, export codecs. |
| macOS | Official signed installer/package; Homebrew only when the formula/cask and publisher match the intended app. | macOS compatibility, Apple Silicon vs Intel build, permissions, codec availability. |
| Linux | Distribution repository for integration/stability; official Flatpak/AppImage or vendor package when a newer supported release is required. | Distro/release, package version, sandbox file access, GPU/codec support, hardware acceleration. |

Do not invent a universal minimum OS version. For each project, record OS edition/release, application version/build, CPU architecture, GPU/driver, and the official compatibility statement for that exact release. Prefer the newest stable version supported by the user's OS and hardware, not automatically the newest release. Pin the tested version for a project; upgrade only after opening the project and checking a representative export. UI labels below can vary by release.

## Editing-project setup: Kdenlive and Shotcut

**Before importing media**
1. Probe representative sources with `ffprobe`; identify frame size, frame rate (including variable frame rate), scan type, rotation, audio layout, bit depth, and color/HDR metadata.
2. Choose the project profile to match the intended master/output, not merely the first clip. Set dimensions, aspect ratio, frame rate, progressive/interlaced mode, color space, and audio channels deliberately.
3. Do not change the profile mid-edit unless required; retiming, scaling, and keyframes can change behavior.
4. For demanding sources, enable proxies and confirm the editor swaps back to originals for final rendering.

**Kdenlive**
- Set the profile in Project → Project Settings before detailed editing. Confirm frame size, FPS, color space, and progressive/interlaced mode.
- In Project Settings → Proxy, enable proxies for large sources; a 640 px proxy width is a reasonable initial preview compromise, not a delivery size. Increase it if fine framing/focus checks are needed.
- Render a short section using a destination-appropriate profile. MP4 H.264/AAC is a broad compatibility starting point, not a universal master format.
- Record project profile, proxy profile, render preset, and Kdenlive version. Official references: [Project Settings](https://docs.kdenlive.org/en/project_and_asset_management/project_settings.html), [Proxy Settings](https://docs.kdenlive.org/en/project_and_asset_management/project_settings/proxy_settings.html), [Exporting](https://docs.kdenlive.org/en/exporting.html).

**Shotcut**
- Set Settings → Video Mode to the required output profile before detailed timeline work; verify resolution, frame rate, and progressive/interlaced mode.
- Use Properties/codec information to inspect source clips. Do not assume a project profile will correctly interpret unusual rotation, VFR, HDR, or mixed-frame-rate sources.
- In Export, choose a destination-compatible preset, then inspect advanced codec options only when a specific requirement justifies changing them. Render a short test and verify with ffprobe plus full playback.
- Record Video Mode, export preset, codec settings, Shotcut version, and any hardware-encoding option. Official manual: https://shotcut.org/howtos/.

**Codec/container decision table**

| Purpose | Practical starting point | Important caveat |
|---|---|---|
| Broad SDR delivery | MP4 container, H.264/AVC video, AAC audio, 8-bit 4:2:0 | Widely supported; still verify target platform/device and bitrate/profile/level. |
| Editable/intermediate master | ProRes or DNxHR where supported; otherwise a high-quality intraframe or image-sequence workflow | Larger files; editor and OS support vary. Preserve the project/source too. |
| Web delivery | H.264 baseline compatibility; add VP9/AV1 only when target-browser/device coverage and encoding budget justify it | Codec support and hardware decoding differ by device; provide a compatible fallback. |
| HDR delivery | 10-bit-capable codec/container and explicit PQ or HLG workflow as required by destination | Never label a file HDR merely because it is 10-bit or wide-gamut. Verify metadata, transfer function, primaries, and playback. |

A container (MP4, MOV, WebM) is not a codec. Do not force a frame rate, chroma format, bit depth, or color conversion without a source/destination reason. Distinguish constant from variable frame rate; convert VFR only when the edit/export path requires it, and inspect audio sync afterward.

## Color management and HDR safeguards

1. Classify the source and destination separately: SDR or HDR; primaries/gamut; transfer function; matrix; range; bit depth; chroma subsampling. Use metadata as evidence, but inspect the image and source documentation when tags are missing or contradictory.
2. For SDR delivery, establish a consistent Rec.709 working/output path and monitor transform. Avoid mixing unmanaged screenshots, wide-gamut stills, and camera footage without an intentional transform.
3. For HDR, identify PQ (ST 2084) versus HLG, target peak/display assumptions, 10-bit pipeline, output container/codec support, and required mastering/content metadata. Do not apply an SDR LUT or Rec.709 export preset to HDR footage without an explicit tone-map/transform decision.
4. Use waveform, RGB parade, vectorscope, and clipping warnings where available. Check skin/neutral references and highlight roll-off; scopes support judgment but do not replace a calibrated display or platform verification.
5. If the target is unknown, preserve the original, make a clearly labeled SDR review copy only after choosing a documented tone-map, and keep the HDR master/source untouched. Never silently discard HDR information.
6. Record source color tags, working space, transforms/LUTs, output tags, bit depth, and the display/playback conditions used for review.

## Accessibility acceptance beyond contrast

For a web or motion deliverable, turn applicable WCAG 2.2 AA requirements into observable checks rather than claiming generic “accessible” status:
- Text contrast: at least 4.5:1 for normal text and 3:1 for large text; measure actual foreground/background states, including hover/focus and text over imagery.
- Keyboard: every action reachable and operable without a pointer; logical focus order, visible focus, no keyboard trap, and focus not hidden by sticky elements.
- Pointer targets: at least 24 × 24 CSS px or a WCAG spacing/equivalent exception; larger targets are a usability preference for touch, not the AA minimum.
- Zoom/reflow: test 200% text resizing and narrow viewport/reflow without lost content or two-dimensional scrolling except where essential.
- Motion: honor `prefers-reduced-motion`; provide static equivalents for meaning; avoid flashing content that exceeds WCAG flash thresholds.
- Media: provide synchronized captions for prerecorded speech, identify speakers where needed, and supply a transcript; add audio description when essential visual information is not conveyed by the soundtrack.
- Evidence: record page/build, viewport, browser, keyboard path, contrast measurements, reduced-motion setting, and media/caption review. Automated scans alone cannot establish conformance.

Reference: [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/).

## Example performance budget for a modest mobile target

This is a deliberately conservative *project starting budget*, not a web standard. Adjust after naming the actual weakest supported phone and testing representative content.

| Measure | Initial target | How to verify |
|---|---|---|
| Core Web Vitals at p75 | LCP ≤ 2.5 s; INP ≤ 200 ms; CLS ≤ 0.1 | Field data when available; lab tests are diagnostic, not field proof. |
| Initial compressed transfer | ≤ 2 MB before optional/lazy chapters | Browser network panel with cache disabled; include HTML, CSS, JS, fonts, and first-screen media. |
| Initial JavaScript | ≤ 200 KB gzip before optional scene chunks | Build analyzer/network transfer size; separate third-party code. |
| Animation budget | Aim for a stable 30 fps on the weakest supported device; use 60 fps only if measured headroom exists | Remote/device test; 30 fps allows about 33.3 ms per frame, 60 fps about 16.7 ms. |
| 3D complexity | Start with one scene, limited draw calls, compressed textures, and no expensive post-processing | Profile GPU/frame time on the target device; do not use polygon count alone as a proxy. |

A budget is a gate, not a promise. If the target device misses it, simplify assets/effects or use the 2D/static fallback. Google's current Core Web Vitals good thresholds are defined at the 75th percentile; see [web.dev thresholds](https://web.dev/articles/defining-core-web-vitals-thresholds).
