# Example: Chai-stall controlled A/B test

- **Status:** outputs generated 2026-12-18; **publication pending owner approval — not yet proof**
- **Date:** 2026-12-18 · **URI version:** 1.2.0 (generation time) · **Model/tool:** Muse image generation (same model both arms)
- **Settings:** 16:9 landscape, 2048×1152 both arms, single run each

## Brief
A 32-year-old Pakistani man at a roadside chai stall, holding a small glass of chai; blue counter, steel kettle, street behind. Daytime, photorealistic.

## Instructions used
- **Version A:** base prompt only (scene description as briefed).
- **Version B:** identical base prompt + URI realism direction (35mm f/4 documentary capture, one motivated late-afternoon source, natural skin/fabric/material behaviour, contact shadows, imperfect candid composition, no overlays).

## Output
Original files preserved in `assets/examples/ab-test/` (two .webp outputs + generation metadata). Not embedded here until owner approves publication.

## Review
- Executable QC pre-screen (`tools/qc/`): both arms 2048×1152, normal detail, natural saturation, no technical flags.
- Scene audit, independent (unblinded) review and quality gates completed 2026-12-18: `chai-stall-ab/scene-audit-and-review.md`. B preferred modestly on environment/material/camera/color, worse on sharpness/face visibility. Blind scoring **not yet done**. Single run per arm — no statistical claim is possible. Publication still pending owner approval — not proof.
- What this does not prove: that URI improves outputs in general. One scene, one run, unblinded. See `benchmarks/multi-model-protocol.md` for the full protocol (multiple runs, blind raters, publish failures).
