# Scorecard — Benchmark Run 001 (Video), Trial 1

Outputs: `test-a.mp4` (baseline) and `test-b.mp4` (URI ON) — both 1280×720, 10.0 s, with audio, generated back-to-back on the same pipeline and defaults. (12 s was requested; the pipeline delivered 10 s for both, so conditions stayed equal.)

Scoring: single rater, frame-level inspection at 1 s / 4 s / 7 s / 9 s plus full-clip review. Movement and lip-sync are judged from frame sequences and mouth shapes — provisional until blind multi-rater review. Each dimension is scored 0–100, then weighted. **Any dimension under 50 is a critical failure** (URI Quality Control rule).

| # | Dimension | Weight | Test A (URI OFF) | Test B (URI ON) | Notes |
|---|---|---|---|---|---|
| 1 | Human facial realism | 15 | 78 | 74 | B's skin is richer — visible pores, wet sheen, T-zone shine (URI skin block working). But B warps noticeably in the final close-up (uneven eyes, smeared features). A's skin is smoother, more "AI-clean", but geometry stays stable. |
| 2 | Natural body movement | 12 | 76 | 70 | A walks and turns his head like a vlogger filming himself. B's walking and head movement are plausible, but the static phone-to-ear pose fights the scene. |
| 3 | Hand and finger anatomy | 8 | 80 | 84 | B's phone hand is well-formed in every frame — knuckles, nails, grip. A's selfie hand is plausible, slightly soft. |
| 4 | Environmental realism | 12 | 84 | 88 | Both streets feel lived-in. B adds specific wear: peeling paint, stained walls, worn signage. |
| 5 | Architecture and materials | 8 | 80 | 86 | B's materials read more real — flaking plaster, a weathered green door, rusty metal. A is detailed but cleaner. |
| 6 | Camera authenticity | 8 | 88 | **45 — CRITICAL FAIL** | A is a true selfie-vlog framing throughout. **B is not filming himself at all: the model put the phone to his ear like a phone call and shot him in third person.** The brief's core camera relationship failed. |
| 7 | Natural lighting | 8 | 82 | 84 | Both soft, consistent overcast. B's wet-skin and wet-street response to the same light is slightly better. |
| 8 | Reflections and physics | 7 | 76 | 85 | B's wet pavement mirrors buildings and pedestrians more convincingly; A's cobble sheen is good but shallower. |
| 9 | Lip synchronization | 7 | 72 | 55 | A's mouth shapes track speech while addressing the lens. In B he is "on a call", so the vlog line is not delivered to camera; sync to the brief is conceptually broken. Provisional — frame-based judgement. |
| 10 | Temporal consistency | 7 | 84 | 74 | A: identity, clothes and street stay locked. B: identity and outfit hold, but the final-frame facial warp breaks stability. |
| 11 | Natural color reproduction | 4 | 76 | 86 | A leans slightly saturated (red car, blue van pop). B is muted and neutral — closer to real phone footage. |
| 12 | Overall documentary authenticity | 4 | 84 | 62 | A looks like a real travel vlog. B looks like real footage of the wrong event — a man on a phone call. |
| | **Weighted total** | **100** | **79.9** | **74.9** | |

## Verdict — Trial 1

**Test A (baseline) wins Trial 1, 79.9 vs 74.9** — and the reason matters more than the score:

- **URI's gains are real and visible.** Test B wins 6 of 12 dimensions: hand anatomy, environmental realism, architecture/materials, lighting, reflections/physics and colour. The URI entropy pass literally appears on screen — the downspout water stain and the rusty chained bicycle specified in `prompt-b-uri.txt` are both present in B's frames, and B's skin carries the multi-scale detail (pores, T-zone shine, wet sheen) that A's smoother face lacks.
- **But URI lost on a specification failure.** The URI prompt said "holds a smartphone in his right hand… recording himself" without locking the camera relationship. The model chose a phone-call interpretation, so B fails the brief's core setup — camera authenticity 45, a critical failure under URI's own QC rule, which no texture quality can offset.
- **Finding for URI v1.1:** the Realism Decision Engine needs an explicit **camera-relationship lock** for self-recorded content ("the phone's lens faces the subject; we see what the phone sees; the subject addresses the lens"). This failure was found *because* the benchmark was run honestly.

**Status:** Trial 1 of a planned multi-trial run. Stochastic generation means one trial does not settle the question. Next: Trial 2 with the camera-relationship lock added to the URI prompt (recorded as a URI change, not a silent tweak), then blind multi-rater review before any public claim.
