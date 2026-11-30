# Benchmark Run 001 — Video: Documentary Vlogger (Before vs After URI)

**Purpose:** A controlled A/B test of whether URI measurably improves AI video realism.

## Design

| Control | Test A — Baseline | Test B — URI ON |
|---|---|---|
| Brief | Master benchmark brief | The exact same brief |
| Prompt submitted | `prompt-a-baseline.txt` — verbatim | `prompt-b-uri.txt` — the same brief processed through URI's modules only (skin block, entropy pass, motion budget, gaze/blink numbers, lip-sync discipline, camera physics, consistency locks) |
| Model / pipeline | Same generator, same session | Same generator, same session |
| Settings | Pipeline defaults | Identical pipeline defaults |
| Reference images | None | None |
| Manual extra instructions | None | None beyond URI's own prescribed blocks |

## Fairness notes (recorded honestly)

- The generation pipeline available in this environment does not expose seed or raw sampling controls; both runs use the identical pipeline and defaults back-to-back, which is the strongest control available here. This limitation is recorded, not hidden.
- Generation is stochastic. This run is trial 1 per condition; further trials should be appended as run-001-t2, t3… before drawing strong conclusions.
- Scoring in `SCORECARD.md` is by a single rater with frame-level inspection. Independent blind review (reviewers who do not know which output used URI) is the gold standard and is recommended before publishing claims.

## Status

- 2026-11-29: Experiment designed; both prompts frozen and committed.
- Generation attempt 1: the video generation service returned an upstream error (502) for both calls before any video was produced.
- 2026-11-29 (retry, user-approved): **Trial 1 generated.** `test-a.mp4` and `test-b.mp4` — both 1280×720, 10.0 s, with audio. Scored in `SCORECARD.md`: **A 79.9 — B 74.9**. B wins 6/12 dimensions (URI texture/entropy gains confirmed on screen) but critically fails camera authenticity (45): the model filmed the vlogger in third person with the phone at his ear instead of selfie-recording. Finding logged for URI v1.1: add a camera-relationship lock to the Decision Engine. Trial 2 pending.
- 2026-11-30: **Trial 2 generated (URI v1.1).** `test-c-uri-v11.mp4` (`prompt-c-uri-v11.txt`) — 1280×720, 10.0 s, audio. Scored in `SCORECARD.md`: **C 83.3 vs A 79.9 vs B 74.9**. The Camera-Relationship Lock fixed Trial 1's critical failure (camera authenticity 45 → 90); no dimension under 50. Acceptance gates 1–2 passed on this single trial; gate 3 (≥3 trials) and blind review still owed.

## Trial 3 (2026-11-30) — fresh baseline vs URI v1.1.1
`test-d.mp4` (baseline A, fresh draw) vs `test-e-uri-v111.mp4` (prompt-e-uri-v111.txt, full repo loaded). Result: **tie, 80.7 vs 80.4** — Gate 1 passed, Gate 2 not passed on this trial. Two new drift findings logged for v1.1.2 (skin colour-accent amplification; closing-expression escalation). Full table and verdict in SCORECARD.md.
