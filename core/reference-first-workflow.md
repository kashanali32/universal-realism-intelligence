# Reference-First Workflow — Reconstruct, Compare, Accept by Stage

**Purpose:** When a real reference exists (photo, still, screenshot, location), realism work starts from the reference — not from adjectives. Camera and layout are constraints set first; materials and polish come last.
**Used by:** image/video generation, 3D reconstruction, UI redesign; pairs with `physical-scene-audit.md` and `independent-reviewer.md`.

> **Evidence (module):** confidence: medium · source: practitioner workflow synthesis (competitor landscape review, 2026-12-18) · status: untested as a standalone URI protocol · limits: reference must be legally usable; never present a reconstruction of someone else's work as original. Schema: `research/evidence-policy.md`.

## Stages (accept each before spending on the next)

1. **Reference analysis.** Write down what the reference actually shows: subject, era, materials, light direction, camera height, lens feel, what is worn/dirty/broken. Note what the reference does *not* show (hidden sides, off-frame space) — those are invention zones, flag them.
2. **Camera & layout.** Fix camera position, focal length, framing and the spatial layout of major objects before any surface detail. Camera is a starting constraint, not a filter added later.
3. **White-model / blockout review.** Review shapes, proportions, occlusion and contact with materials stripped to neutral. If it does not read correctly as plain shapes, shading will not save it.
4. **Materials & lighting.** Apply per-material behaviour (`materials/`) and one motivated light source (`cinematography/lighting.md`). Re-run the physical scene audit.
5. **Multi-view inspection.** Check from at least one additional angle or crop (for video: first/middle/last frame). Single-view approval hides interpenetration and scale errors.
6. **Reference-vs-output comparison.** Side-by-side at matched size. List differences explicitly; classify each as acceptable interpretation, fixable error, or Floor-tier blocker.
7. **Stage acceptance.** Each stage is accepted in writing (who, when, known deviations) before the next stage spends generation budget.
8. **Unseen-view validation.** Final check of areas the reference never showed: do invented sides/backs/off-frame continuations stay consistent with the visible evidence?

## Rules

- Metrics passing never auto-accepts a stage; a human/agent reviewer accepts.
- Keep the reference, brief, settings and every stage output — reproducibility is part of the deliverable.
- If no reference exists, say so and use the brief-first process in the domain module instead; do not fake a reference stage.
