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

---

# Trial 2 — URI v1.1 (Test C), scored 2026-11-30

Output: `test-c-uri-v11.mp4` (prompt: `prompt-c-uri-v11.txt`) — 1280×720, 10.0 s, with audio, same pipeline and defaults as Trial 1. **What changed is the URI version, openly:** v1.1 prompt discipline — Priority Stack with the Camera-Relationship Lock front-loaded in the first two sentences, hard requirements capped (prompt is ~270 words vs Trial 1 B's ~620), gaze/blink numbers converted to qualitative beats, restraint defaults. The entropy items that scored well in Trial 1 (downspout stain, rusty chained bicycle, peeling paint) were retained at Tier 3. Same scoring method and rater as Trial 1; lip-sync provisional (frame-based).

| # | Dimension | Weight | A (baseline) | B (URI v1.0) | C (URI v1.1) | Notes |
|---|---|---|---|---|---|---|
| 1 | Human facial realism | 15 | 78 | 74 | 82 | C: pores, wet sheen, stubble and asymmetry hold in every sampled frame, including the final close frame — the end-frame warp that cost B is gone. |
| 2 | Natural body movement | 12 | 76 | 70 | 80 | C walks and turns like a vlogger filming himself; the planned glance up-left at ~4 s lands as a real profile turn. |
| 3 | Hand and finger anatomy | 8 | 80 | 84 | 78 | C's phone hand stays out of frame in selfie framing (normal for the format); no malformed hands visible. Scored on absence of errors, less evidence than B. |
| 4 | Environmental realism | 12 | 84 | 88 | 88 | Wet cobbles, umbrellas, café crowd, lived-in street — equal to B. |
| 5 | Architecture and materials | 8 | 80 | 86 | 86 | Peeling paint and the rust-streaked downspout are on screen at 7 s and 9 s; stone facades weathered, not clean. |
| 6 | Camera authenticity | 8 | 88 | **45 — CRITICAL FAIL** | 90 | **The lock worked.** C is a true selfie vlog in every frame: front-camera framing, subject addressing the lens, phone bobbing with steps. B's phone-call failure is eliminated. |
| 7 | Natural lighting | 8 | 82 | 84 | 84 | Flat overcast, consistent across all frames. |
| 8 | Reflections and physics | 7 | 76 | 85 | 82 | Wet-pavement sheen and reflections track the street; slightly fewer clear puddle mirrors in sampled frames than B. |
| 9 | Lip synchronization | 7 | 72 | 55 | 74 | C delivers the line to camera; mouth shapes vary with speech across frames and settle into the closing half-smile on the final frame. Provisional. |
| 10 | Temporal consistency | 7 | 84 | 74 | 86 | Identity, outfit, street, café and bicycle stable from 1 s to 9 s; no morphing, no end-frame collapse. |
| 11 | Natural color reproduction | 4 | 76 | 86 | 86 | Muted, neutral phone colour retained from B's approach. |
| 12 | Overall documentary authenticity | 4 | 84 | 62 | 86 | C looks like a real travel vlog — the right event, filmed the right way. |
| | **Weighted total** | **100** | **79.9** | **74.9** | **83.3** | |

## Verdict — Trial 2

**URI v1.1 wins Trial 2: C 83.3 vs A 79.9 vs B 74.9.** Against the v1.1 acceptance gates (`core/quality-control.md`): Gate 1 (no critical failure, camera relationship correct) — **passed**; camera authenticity went 45 → 90, the single largest dimension swing in the run. Gate 2 (net win vs baseline, no critical dimension lost) — **passed** on this trial. Gate 3 (replication, ≥ 3 trials) — **NOT yet met**: this is one trial, single-rater, non-blind, so the correct claim is "v1.1 fixed the measured failure mechanism in its first gated test", not "v1.1 is proven". Trials 3–4 and blind multi-rater review remain owed before any public improvement claim.

**Mechanism note:** the v1.1 prompt is less than half the length of v1.0's and specifies *less* micro-detail — yet it kept v1.0's texture wins (skin, entropy, colour) and removed its catastrophic loss. This supports the v1.1 hypothesis: the failure was requirement overload without priority, not insufficient detail.
