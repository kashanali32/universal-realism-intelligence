# Evaluation Examples — How to Fill the URI QC Scorecard

Purpose: two fully worked sample evaluations that teach contributors how to score an output against the URI quality-control dimensions — how to use the 0–100 scales, apply the critical-failure rule, and write correction recommendations.

> ⚠️ **ILLUSTRATIVE — NOT A REAL BENCHMARK RUN.**
> Both evaluations below are teaching examples. The "outputs" they score are hypothetical flawed generations described in text; no real model was run, no real images or videos exist, and these scores must never be quoted as benchmark results. Real results live only in `research/validation.md`, filled from real runs. These examples exist so that when real runs happen, every evaluator fills the scorecard the same way.

## How scoring works (recap)

- Score each applicable dimension **0–100** (90+ = indistinguishable in that dimension at normal viewing; 70–89 = minor flaws on inspection; 40–69 = visible flaws; below 40 = broken). Mark non-applicable dimensions **n/a** — never guess a score for a dimension you cannot judge.
- **Critical-failure rule:** any dimension below 40, OR any single obvious artifact a casual viewer would spot, marks the output **FAIL — critical**, regardless of the mean. A high average must not hide a critical failure.
- Every low score must name the observed defect and a concrete correction (which module/rule fixes it), not just a number.

---

## Sample Evaluation 1 — Hypothetical portrait photograph

**Illustrative — not a real benchmark run.**

**The hypothetical output (described):** A generated portrait of a man in his 50s by a window. At thumbnail size it looks convincing. At full size: the skin is uniformly smooth with identical fine texture across forehead, cheeks and neck; the window light comes from the left but a second, sourceless rim light outlines the right side of his head and the catchlights in his eyes point in two directions; his teeth are uniformly bright white; the background is a generic blur with a bookshelf whose book spines carry almost-readable melted lettering; the collar of his shirt creases naturally and the window frame's shadow falls correctly across the desk.

### Scorecard

| Dimension | Score | Evidence |
|---|---|---|
| Physical plausibility | 62 | Collar crease and desk shadow behave; the double lighting does not. |
| Environmental authenticity | 48 | Generic blurred interior; bookshelf lettering melted (see critical check). |
| Human realism | 38 | Uniform skin texture at all scales; teeth uniformly white; no zone variation (T-zone vs cheeks identical). |
| Camera authenticity | 71 | Depth of field plausible for the implied lens; edges too clean to the corners. |
| Material realism | 66 | Shirt fabric creases well; book spines and teeth read as synthetic surfaces. |
| Lighting consistency | 29 | Two incompatible light logics: window key from left + unexplained rim; catchlights disagree. |
| Spatial coherence | 74 | Layout and occlusion are coherent; nothing floats. |
| Temporal consistency | n/a | Still image. |
| Color authenticity | 70 | Slightly oversaturated skin tones, but within a plausible grade. |
| Contextual accuracy | 68 | Reads as an office portrait; nothing contextually wrong beyond the books. |
| Design quality | n/a | Not a design output. |
| Absence of obvious artifacts | 35 | Melted almost-readable lettering is a casual-viewer-spottable artifact. |

**Mean of scored dimensions: ~57 — but the verdict is FAIL — critical.**
Two dimensions fall below 40 (Lighting consistency 29, Human realism 38) and one obvious artifact exists (melted lettering). The mean is irrelevant: this output does not ship.

### Correction recommendations (what the evaluator writes)
1. **Lighting (→ photo module §lighting):** re-prompt with ONE light source — window from camera-left only, shadow behaviour stated; delete the rim light. Verify: one catchlight per eye, agreeing with the window.
2. **Skin (→ skin block):** add the zone behaviour — pores near nose/mouth fading in shadow, T-zone sheen vs matte cheeks, slight tonal variation; re-check at 100%, not thumbnail.
3. **Teeth:** specify slightly off-white, individually varied.
4. **Background text (→ signage rule):** push the bookshelf further out of focus or replace with non-text objects; text must be legible-or-blurred, never almost-readable.
5. Re-score after correction; the run is only recorded once the corrected output passes with no dimension below 40.

---

## Sample Evaluation 2 — Hypothetical talking-head video (6 seconds)

**Illustrative — not a real benchmark run.**

**The hypothetical output (described):** A generated clip of a woman delivering one sentence to camera in a home office. Her identity is stable and the room is believable, with a desk lamp visibly lighting the near side of a bookshelf. However: she does not blink at all in 6 seconds and her gaze drifts smoothly across the lens instead of fixating; on the word "people" her lips never close; her right hand, resting on the desk, has stable fingers in the first half but two fingers briefly merge at second 4; the exposure jumps slightly at second 3; her shoulders never move with breath. The lamp's light direction stays consistent throughout, and her head movement is small and natural.

### Scorecard

| Dimension | Score | Evidence |
|---|---|---|
| Physical plausibility | 58 | Hand merge and exposure jump break physical continuity; head motion is plausible. |
| Environmental authenticity | 76 | Lived-in room, lamp motivates its light; believable clutter. |
| Human realism | 33 | No blink in 6 s; smooth gaze drift; no visible breathing — the performance reads as animated, not alive. |
| Camera authenticity | 72 | Stable framing consistent with a locked camera; the exposure jump is a generation artifact, not camera behaviour. |
| Material realism | 74 | Clothing and desk surfaces behave; nothing melts except the fingers (scored under artifacts). |
| Lighting consistency | 78 | One motivated source, direction held across the clip. |
| Spatial coherence | 75 | Room geometry stable; subject grounded at the desk. |
| Temporal consistency | 41 | Finger merge at ~4 s and exposure jump at ~3 s; identity itself holds. |
| Color authenticity | 73 | Natural skin colour, no oversaturation. |
| Contextual accuracy | 77 | Reads correctly as a home-office talking head. |
| Design quality | n/a | Not a design output. |
| Absence of obvious artifacts | 36 | Finger merge is casually spottable on a normal viewing pass. |

**Mean of scored dimensions: ~63 — but the verdict is FAIL — critical.**
Human realism (33) and Absence of obvious artifacts (36) are below 40, and a spottable artifact exists. Note how this example teaches the rule's point: the clip is *mostly* good — environment, light and colour all score in the 70s — and it still fails, because a viewer will remember the merging fingers and the unblinking stare, not the bookshelf.

### Correction recommendations (what the evaluator writes)
1. **Performance (→ gaze/blink rules):** re-prompt the beat structure — gaze fixates the lens, one blink placed right after the sentence ends, shoulders rising/falling with quiet breathing. If the model cannot do all three in one pass, shorten the shot.
2. **Lip-sync (→ viseme rules):** name the closure explicitly — lips fully close on the /p/ in "people"; lock final audio before animating where the workflow allows.
3. **Hands (→ risk reduction first):** restyle the shot so the hand is out of frame or holding a mug with a contact shadow; add the positive anatomy constraint ("hands keep stable anatomy with five fingers in every frame").
4. **Temporal (→ motion budget / finishing):** the exposure jump suggests the shot is at the model's stability limit — regenerate at 4 s instead of 6 and cut two shots together; de-flicker first in finishing, never upscale over flicker.
5. Re-score the corrected clip; record both attempts in the run log — failed attempts are data, not embarrassment.
