# Independent Reviewer Workflow — Fresh Eyes, Evidence-Based Review

**Purpose:** The agent that generated an output is the worst judge of it: it knows what it intended and grades the intention. This workflow separates maker from reviewer for video, human-performance and animation work.
**Used by:** `quality-control.md`; `reference-first-workflow.md`; benchmark runs (`research/validation.md`).

> **Evidence (module):** confidence: medium · source: practitioner workflow synthesis (competitor landscape review, 2026-12-18) · status: untested as a standalone URI protocol · limits: needs a second agent/human or a genuinely fresh context; same-context self-review does not count. Schema: `research/evidence-policy.md`.

## 1. Roles

- **Maker** — generates, iterates, and writes the brief + settings log. Does not score the final.
- **Reviewer** — fresh context. Receives only: the brief, the output, the reference (if any), and the QC rubric. Does **not** receive the maker's reasoning, prompts-that-failed, or self-scores before scoring.
- **Arbiter (optional)** — resolves maker/reviewer disagreement by re-checking the named frame/moment, not by averaging opinions.

## 2. Review procedure

1. Reviewer watches/views at delivery size first, records first-impression tells in writing before inspecting closely.
2. Reviewer scores with `quality-control.md` (12 dimensions, worst sustained moment) and runs the per-medium checklist literally.
3. Every score below 75 must cite evidence: timestamp/region + the physical cause that is broken. "Looks AI" is not evidence.
4. Reviewer classifies each finding by gate tier (Floor / Reflex / Finish — see `quality-control.md` §13).
5. Maker fixes **one change at a time** (one variable per iteration), so improvements and regressions are attributable.
6. Re-review only the changed aspect plus a regression pass on Floor-tier items.

## 3. Animation quality gates

For character/animation work, add these gates before final render:

- [ ] **Test frame first:** approve a single representative frame (pose, contact, lighting) before committing to full motion.
- [ ] **Golden poses:** key poses read clearly as silhouettes; action is legible without in-betweens.
- [ ] **Contact validation:** hands/feet contact points are measured against surfaces each key pose; no sliding during weight-bearing.
- [ ] **Collision check:** limbs, props and environment never interpenetrate at keys or extremes.
- [ ] **Hands visibility:** hands are either clearly readable or deliberately out of frame — never half-hidden to dodge anatomy.
- [ ] **Before/after review:** side-by-side of previous approved version vs new; reviewer confirms the change improved the named problem and broke nothing else.

## 4. Contact & interaction validation (video/human)

- Grip: object weight, finger wrap and wrist angle agree (see `physical-scene-audit.md` §2).
- Gaze: eyes fixate on the interaction target before the hand arrives.
- Timing: anticipation → action → settle; no instant starts/stops without cause (`human-realism/movement.md`).

## 5. Honesty limits

Independent review reduces self-grading bias; it does not make scores objective. Record reviewer identity and blindness level in every report (see `benchmarks/multi-model-protocol.md`).
