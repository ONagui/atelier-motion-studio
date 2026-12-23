# SCROLL_WEB playbook

Load only for SCROLL_WEB work.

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
