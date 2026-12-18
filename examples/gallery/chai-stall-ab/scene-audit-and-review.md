# Chai-stall A/B — Physical Scene Audit + Independent Review + Quality Gates

- **Date:** 2026-12-18 · **URI version at review:** 1.3.0 · **Reviewer:** fresh-context agent review (not the generating agent; blindness level: partial — reviewer knew which arm was which, so this is NOT blind scoring)
- **Assets:** Version A `assets/examples/ab-test/media-generation-a-32-year-old-pakistani-man-wi-0-1061ad5f-ed7e-461f-b0d1-dce8584a0b6e.webp` (base prompt only); Version B `...-586ded75-...webp` (base prompt + URI direction). Same model, 2048×1152, single run each.
- **Executable QC:** both pass technical pre-screen (`tools/qc/sample-output-ab-test.json`): A sharpness 2135.9, saturation 0.357; B sharpness 1145.4, saturation 0.344; no flags either arm. Note: B is measurably softer/darker — consistent with its late-afternoon brief, not automatically better.

## 1. Physical Scene Audit (`core/physical-scene-audit.md`)

### Version A (base prompt)
| Area | Pass/Fail | Worst offender | Cause | Fix |
|---|---|---|---|---|
| Geometry | Partial | Background scale/perspective broadly plausible; stall counter depth and hanging fan placement slightly staged | Generic scene assembly | Reference-first layout pass |
| Contact | Partial | Subject sits on stool plausibly; chai glass grip readable; contact shadows present but soft/uniform | No contact-shadow direction in prompt | Specify touch-point shadow darkening |
| Material | Partial | Steel kettle/cups read as metal; blue counter paint too uniform/saturated, biscuit jar very clean | Default material settings | Wear history: chipped paint, stains, dust |
| Lighting | Partial | Bright midday, shadows mostly agree; slight commercial-photo evenness, weak falloff | No motivated source specified | One source + falloff instruction |

Floor blockers: none clearly visible at delivery size. Verdict: ship-quality still, generic-photo feel.

### Version B (base + URI direction)
| Area | Pass/Fail | Worst offender | Cause | Fix |
|---|---|---|---|---|
| Geometry | Partial | Counter/stall geometry plausible; background figures small but coherent | — | — |
| Contact | Pass (better) | Stool contact, counter objects, hanging glass bag all grounded; darker touch-point shadows | URI contact direction applied | Keep |
| Material | Pass (better) | Chipped blue paint, stained kettle, dusty ground, worn stool — wear has history | URI material direction applied | Keep |
| Lighting | Partial | Warm late-afternoon source mostly consistent; subject face slightly shadowed vs background brightness; overall darker exposure | Single-source instruction traded exposure for mood | Add exposure/fill constraint next run |

Floor blockers: none clearly visible. Verdict: fix-and-recheck on exposure only.

## 2. Independent Reviewer scoring (`core/independent-reviewer.md`, 12 dimensions, evidence-cited)

Scores are single-reviewer, unblinded, single-run — indicative only, not a benchmark result.

| Dimension | A | B | Evidence |
|---|---|---|---|
| 1 Physical plausibility | 78 | 84 | B: grounded contacts, hanging items supported. A: plausible but staged counter depth |
| 2 Environmental authenticity | 76 | 86 | B: dust, litter, worn stall, lived-in clutter. A: cleaner, more commercial |
| 3 Human realism | 80 | 79 | Both: readable hands/face. B face slightly shadowed, skin detail less visible |
| 4 Camera authenticity | 74 | 82 | B: documentary framing, imperfect composition. A: centred, catalogue-like |
| 5 Material realism | 72 | 87 | B: chipped paint, stained steel. A: uniform blue, clean jar |
| 6 Lighting consistency | 76 | 80 | B: one warm source. A: even midday, weak falloff |
| 7 Spatial coherence | 78 | 82 | B depth layering stronger |
| 8 Temporal consistency | n/a | n/a | Stills |
| 9 Color authenticity | 75 | 83 | B muted real-world palette. A saturated default cast |
| 10 Contextual accuracy | 82 | 84 | Both: Urdu signage, local brands, street logic plausible |
| 11 Design quality | n/a | n/a | Photograph, not design artefact |
| 12 Absence of artifacts | 80 | 78 | B softer (QC sharpness 1145 vs 2136); small background text less legible |

**Honest verdict:** B is better on environment/material/camera/color — exactly what the URI direction targeted — and slightly worse on sharpness/face visibility. Net: B preferred by this reviewer, margin modest, **not proof**: one scene, one run, unblinded, no replication (acceptance gates in `quality-control.md` require ≥3 trials + blind raters).

### Accepted / rejected changes (one-change-at-a-time log)
- Accepted for next run: keep material-wear + contact-shadow + single-source direction.
- Rejected/adjust: exposure — B too dark on subject; next iteration changes ONLY exposure/fill constraint, nothing else.
- Rejected claim: "URI proven better" — rejected until blind multi-run protocol completes.

## 3. Quality Gates (`quality-control.md` §13)

| Tier | A | B |
|---|---|---|
| Floor (blockers) | Pass — no broken anatomy/floating/garbled hero text | Pass — same |
| Reflex (default rules) | 3 findings: uniform material wear, weak contact shadows, default saturation — documented, not excepted | 1 finding: subject exposure vs motivated source |
| Finish (polish) | Grain/vignette absent, over-clean | Slight softness; grain present in feel |

Gate order respected: no Finish polish proposed while Reflex findings open.

## 4. Reference-first stage record (retroactive, honest)

| Stage | Followed? |
|---|---|
| Reference analysis | No — text brief only, no reference photo |
| Camera/layout before materials | Partial — in prompt order only, no layout approval |
| White-model/blockout review | No |
| Materials/lighting stage | Partial — single generation, no stage gate |
| Multi-view inspection | No — single view |
| Reference-vs-output comparison | No reference existed |
| Stage acceptance records | No — this file is the first record |
| Unseen-view validation | No |

Conclusion: the A/B test was a prompt comparison, not a reference-first production. Future gallery entries must run the stages for real.
