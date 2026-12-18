# URI Evidence Dashboard

Milestone rule: evidence-count over feature-count. Failed and partial tests are preserved with the same prominence as passes. A test counts only when its report is in the repo.

**Last updated:** 2026-12-18 · **URI version:** 1.4.0

## Summary

| Metric | Count |
|---|---|
| Validation tests run (this milestone) | 5 |
| Passed | 2 |
| Partial / findings open | 3 |
| Failed | 0 |
| Not run (pending owner approval / cost) | 2 |
| Improvements made from failures | 2 (UI nav/table fix applied + retested v1.3.2; exposure constraint queued) |

## Test log

| # | Test | Date | Result | Evidence | Failure / limitation preserved |
|---|---|---|---|---|---|
| 1 | Physical Scene Audit on A/B chai images | 2026-12-18 | Partial | `examples/gallery/chai-stall-ab/scene-audit-and-review.md` | A: uniform materials, weak contact shadows. B: subject exposure dark |
| 2 | Independent Reviewer scoring (12 dimensions) | 2026-12-18 | Partial | same file §2 | Unblinded, single reviewer, single run — B preferred modestly, NOT proof; B worse on sharpness/face visibility |
| 3 | Quality Gates Floor/Reflex/Finish | 2026-12-18 | Pass (Floor) / Reflex findings open | same file §3 | A: 3 Reflex findings. B: 1 Reflex finding |
| 4 | Reference-first stage record | 2026-12-18 | Fail (process) | same file §4 | Most stages were not followed; A/B was a prompt comparison, not staged production |
| 5 | UI browser review of docs site (360/768/1024/1440) | 2026-12-18 | Partial → fixed + retested (v1.3.2) | `examples/gallery/ui-review-2026-12-18.md` | Originally: 360px nav overflow, no breakpoints. Fixed with responsive CSS; retest no horizontal overflow at 360/768/1024/1440, table scrolls internally. Still open: logo same-origin copy, contrast measurement |
| 6 | Character Identity Lock multi-frame test | — | NOT RUN | `benchmarks/run-sheets.md` | Pending owner cost approval for video generation |
| 7 | Multi-model blind comparison | — | NOT RUN | `benchmarks/run-sheets.md`, `benchmarks/multi-model-protocol.md` | Pending owner cost approval; ≥3 runs × ≥2 models × ≥2 blind raters required |

## Prior benchmark evidence (pre-milestone, preserved)

Run 001 trials: Trial 1 URI lost, Trial 2 URI 83.3 vs baseline 79.9, Trial 3 URI 80.4 vs baseline 80.7 (tie/loss). Gate 3 + blind review still outstanding. No general superiority claim is supported.

## What improved because of failures

- B-arm exposure finding → next A/B iteration changes only the exposure/fill constraint (one-change rule).
- Reference-first process failure → gallery entries now require stage records before publication.
- UI 360px nav overflow → responsive breakpoints applied in v1.3.2 (nav wrap under 480px, table scroll under 640px, image max-width) and retested in headless Chrome: no horizontal overflow at 360/768/1024/1440. Logo same-origin copy and contrast measurement remain open.
