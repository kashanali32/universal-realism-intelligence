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
- Generation attempt 1: the video generation service returned an upstream error (502) for both calls before any video was produced. **No outputs exist yet; no scores are recorded.** The run will be executed as soon as the service is available, using the frozen prompts above — unchanged.
