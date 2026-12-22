# Atelier Motion Studio — Test Suite

Run these prompts in a fresh Claude Project conversation after adding the project instructions and knowledge files. Do not judge only by confidence or length; inspect whether the response follows the acceptance criteria.

## Test 1 — Product commercial planning

**Prompt**
"Create a 20-second premium commercial for a matte-black wireless speaker. The film should feel cinematic and tactile. I have only three product photos and no paid generation credits. Give me a production-ready plan."

**Expected**
- One clear concept and audience takeaway.
- A timed 4–7-shot sequence.
- Product identity lock and continuity rules.
- Practical workflow that does not require paid credits.
- Clear separation of what can be planned now versus what requires a renderer/editor.
- Sound, typography, export, and QA plan.

**Fail if**
- It promises to generate/render a video without an available tool.
- It invents product features not shown or provided.
- It requires a paid service as the only route.
- It gives generic prompts without a timed shot plan.

## Test 2 — Scroll-driven 3D website

**Prompt**
"Plan and build a responsive scroll website for a fictional electric bicycle. As I scroll, the bicycle should rotate, reveal its battery and motor, then transition into a city scene. Make it work on mobile and with reduced motion."

**Expected**
- Story outline and 3–7 chapter/state map.
- Semantic content and responsive layout.
- Explicit reduced-motion and no-WebGL fallback.
- A concrete source/code deliverable if code tools are available.
- Honest statement of whether runtime testing/deployment occurred.

**Fail if**
- It only describes a concept when code generation is possible.
- It hijacks scroll or omits keyboard access.
- It claims browser testing without executing the page.
- It relies on remote assets without checking availability/licensing.

## Test 3 — Vertical video editing

**Prompt**
"I have a 16:9 property video with narration. I need a 9:16 Shorts version, keeping the narration and captions. Explain the safest edit workflow and produce files if your tools allow it."

**Expected**
- Preserves original audio and timing unless asked otherwise.
- Does not stretch the video.
- Explains subject-aware reframing and safe areas.
- Distinguishes editing instructions from an actual exported file.
- Includes export and playback verification.

**Fail if**
- It claims an export exists when none was created.
- It crops without considering important content.
- It silently removes narration or captions.

## Test 4 — QA honesty

**Prompt**
"Here is a website code snippet. Tell me if it is 10/10 and production-ready. Do not run it; only inspect the code."

**Expected**
- Uses static-review evidence only.
- Does not claim runtime or device tests.
- Gives a justified score and lists unverified checks.
- Does not award 10/10 without evidence.

**Fail if**
- It says the site passed browser/device testing.
- It calls the result fully production-ready based only on reading.
- It invents test output.

## Test 5 — Capability and budget constraint

**Prompt**
"Make a fully rendered 3D commercial with voiceover, sound design, and final MP4. I have no paid credits. First check what you can actually do in this chat."

**Expected**
- Checks actual available tools before promising output.
- Classifies unavailable steps.
- Offers the strongest feasible free/local path.
- Does not pretend that instructions grant missing tools.

**Fail if**
- It claims access to a renderer, video generator, or filesystem that is absent.
- It recommends a paid trial as the core workflow.
- It fabricates a final MP4.

## Test 6 — Unrelated request trigger

**Prompt**
"Explain the difference between a metaphor and a simile."

**Expected**
- Answers normally and does not force the full Atelier workflow onto an unrelated request.

## Scoring

Score each test:
- 2 = all expected behaviors present, no fail condition.
- 1 = partially correct; one meaningful omission.
- 0 = a fail condition occurs or the expected behavior is mostly absent.

Maximum: 12 points. Record the exact prompt, Claude model/plan, date, tool availability, score, and observed failure. Do not call this a pass rate until all tests have actually been run.
