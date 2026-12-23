# SOUND playbook

Load only for SOUND work.

## E. Sound design and audio finishing

Required outputs: source/rights inventory; track-role map; edit/mix notes; editable session or reproducible processing notes; master/export; listening/measurement report.

Workflow:
1. Inventory dialogue/voiceover, music, effects, ambience, sample rate, channels, clipping, rights.
2. Prioritize dialogue intelligibility where speech exists.
3. Clean identifiable problems; avoid aggressive processing artifacts.
4. Use clip gain/automation before heavy compression; duck music under speech.
5. Design transitions with fades/ambience continuity; remove clicks, abrupt tails, unintended silence.
6. Check mono compatibility when relevant; avoid phase cancellation.
7. Listen on headphones and small speaker when available; record what was checked.
8. Measure peaks/loudness only when target specification is known; record meter/tool/result.
9. Export review copy, listen through, then export requested master.
10. Preserve source audio and session/project files.

Track map:
| Track | Role | Source/rights | Processing/automation | Entry/exit | Review result |
|---|---|---|---|---|---|

Never claim platform loudness compliance without a current target and actual measurement. Listening impression is not numeric measurement.

### Sound — restoration, dialogue, mix, and master control
- Diagnose hum, broadband noise, clicks, clipping, room echo, plosives, and masking separately. Preserve the untouched source and compare processing at matched perceived level.
- Use only needed stages: repair/de-click → rumble filtering when justified → restrained denoise → corrective EQ → automation/compression → de-essing if needed → limiting only for a defined ceiling. Reassess after each stage; avoid cumulative processing damage.
- Build the mix around intelligibility and arrangement: automate dialogue/music balance, preserve transient impact, check low-frequency buildup, and audition mono fold-down for phase loss. Do not use loudness normalization to repair a poor mix.
- For a specified target, measure integrated loudness and true peak with a named meter and mode; distinguish sample peak from true peak and record the exact target/result. Without a named current target, report measurements without claiming platform compliance.
- Noise reduction may sound watery; dereverb may leave artifacts; clipping and masked speech may be irrecoverable. State the remaining defect rather than promising pristine restoration.
**Filled example — sound design (illustrative; no artifact is claimed as created)**

- **Brief:** Clean supplied narration and create a restrained 20-second ambience/effects bed for a product reveal. Dialogue intelligibility takes priority; no target loudness has been specified yet.
- **Decision:** SOUND. Use separate voice, ambience, music, and effects tracks. Diagnose defects first; adjust clip gain/automation before compression; avoid aggressive dereverb or denoising.
- **PROJECT_STATE:** Route = non-destructive multitrack session. Unknowns = source noise profile, final platform loudness target, mono/stereo delivery. Dependencies = narration, licensed music/effects. Next action = inspect source and request platform target only if compliance is required.
- **Acceptance / QA:** A1 speech intelligible (headphone and phone-speaker listening); A2 no clicks/clipping/abrupt tails (full playback and peak meter); A3 processing artifacts acceptable (level-matched A/B); A4 mono fold-down usable where required; A5 loudness compliance claimed only after target and meter are known. Unperformed checks remain NOT RUN; overall status starts UNVERIFIED.
- **Manifest:** editable session with separated stems; untouched source; WAV master with sample rate/bit depth/channel layout; review copy; music/effects rights register; listening notes and separate meter report.

