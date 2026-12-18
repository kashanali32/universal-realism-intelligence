# Realism Decision Engine — Pre-Generation Evaluation

**Purpose:** A fixed 10-question evaluation the receiving AI runs internally BEFORE generating or designing anything, so realism decisions are made from context instead of a universal aesthetic preset.
**Used by:** Every generation workflow in URI — run this first, then open the module(s) the answers point to (environments, human realism, cinematography, materials, creative domains), then finish with `quality-control.md`.

**How to run it:** Answer all 10 questions in order, in writing (brief notes are enough). Each answer must produce at least one concrete constraint that lands in the prompt, brief or shot plan. If a question produces no constraint, you answered it too vaguely — answer again.

---

> **Evidence (module):** confidence: medium · source: practitioner · status: partially-tested (Q0 lock measured in Run 001 Trial 2) · limits: question set is a heuristic, not validated against alternative frameworks.

## Q1. What is the intended output?

**Decision rules**
- Name the medium, format and delivery surface first (e.g. "vertical phone video for a social feed", "editorial still for print", "SaaS landing page") — the surface defines which imperfections are *expected*: a pristine master looks wrong in a feed full of compressed phone footage.
- Name the production tier the output imitates: raw UGC, documentary, commercial, broadcast, surveillance, archival. Each tier has a different error budget.
- If the model cannot generate the medium directly, output the best production artefact it *can* make: structured prompt, shot list, script or design spec — never a vague description.

**Mini-example:** Brief: "a video of a café." → Decision: *vertical 9:16 UGC clip for a social feed, phone tier.* Constraint landed: deep focus, no grade, native phone audio — not a cinematic café commercial.

## Q2. What real-world context does it belong to?

**Decision rules**
- Fix place, era, culture and use: a 2026 Karachi street, a 1990s Ohio diner and a Tokyo convenience store differ in signage logic, vehicles, light and clutter. Generic "a city" produces generic AI city.
- Fix who made it and why: tourist snap, CCTV still, listing photo, news frame. The maker's intent shapes framing quality.
- Pull at least three context-specific facts (business types, vehicle ages, vegetation, building materials, dress) and put them in the prompt.

**Mini-example:** "Office background for a vlog" → *small accountancy office, South Asia: whiteboard with half-erased writing, ceiling tube light + warm desk lamp, sticky notes, worn chair arm.* Generic glass tower office rejected.

## Q3. What would this scene look like in reality?

**Decision rules**
- Describe the scene as a witness, not an artist: what is worn, broken, repaired, half-finished, out of place? Real scenes always contain at least one element that is not performing for the camera.
- Apply the entropy pass: add 3–5 specific mundane traces of use appropriate to the location (stains under AC units, patched asphalt rectangles, litter in gutters — not centre-frame).
- Check the negative space: real places have boring areas. If every square centimetre is interesting, remove detail until some of it is dull.

**Mini-example:** "Pristine white kitchen" → add: one wall a slightly different paint age, a cleaning bottle by the sink, cables behind the counter appliances, a half-open drawer. Scene now has a history.

## Q4. What camera or design approach is appropriate?

**Decision rules**
- Choose ONE capture device (or design system) and let it dictate everything downstream: focal length, depth of field, noise behaviour, motion grammar. Naming a device activates its whole artifact bundle (focus hunting, exposure steps, rolling shutter) more reliably than describing effects one by one (https://hiapi.ai/en/blog/seedance-2-0-authentic-smartphone-look-prompt).
- Match the device to the tier from Q1: phone for UGC, full-frame + 85mm f/1.8 for portraits, locked-off for interviews, drone grammar (inertia, banking) for aerials. Never mix grammars inside one shot.
- For web/slides: the equivalent choice is the design direction — pick one of three written art directions and pin it as a non-negotiable system block before building (see `../creative-domains/websites-and-ui.md`).

**Mini-example:** "Founder talking to camera" → *phone on a desk stack, front camera, slight low angle, deep focus, room visible* — not a cinema camera on a gimbal, because the context (Q2) is a home-office vlog.

## Q5. What physical and environmental properties matter?

**Decision rules**
- List the load-bearing materials (glass, wet concrete, skin, brushed metal…) and state how each behaves under THIS light and weather: reflection, roughness, wetness darkening, subsurface scattering.
- State the cause-and-effect pairs explicitly: light source → shadow direction; rain → wet ground + reflections; wind → hair + cloth + trees, one direction.
- Verify contact: every object that bears weight compresses, displaces or shadows what it touches. No floating, no weightless drape (https://www.naviya.chat/en/blog/ai-environment-realism-prompts).

**Mini-example:** "Man steps off a kerb in rain" → constraints: *boots displace puddle water outward, trouser cuffs darkened by wetness, kerb stone glossy with a broken reflection of the streetlight.*

## Q6. What human behaviour is expected?

**Decision rules**
- Never write an emotion word. Write 2–3 agreeing physical tells (eyes + mouth/jaw + hands/body + breath) and ONE change: start state → trigger → end state (https://www.screenweaver.ai/blog/emotion-prompts-ai-video).
- Script the eyes: gaze = fixations of ~0.2–1 s separated by jumps (saccades), aimed at what the person is attending to; blinks ~15–20/min, irregular, clustered at the end of thoughts and sentences (https://domer.io/blog/lifelike-gaze-behavior-ai-video-workflow; https://abratabia.com/ai-talking-characters/facial-animation.php).
- Decide the performer's relationship to the camera — aware (glances, almost-smiles) or unaware — and hold it for the whole piece. Decide who is *listening*: in conversation, listening behaviour (nods at clause boundaries, gaze drops while formulating a reply) carries more realism than speaking detail.

**Mini-example:** "Woman hears bad news on a call" → *gaze drops to a fixed point on the table, slow blink, chin tightens, shoulders drop, one shaky exhale* — the word "sad" never appears.

## Q7. What imperfections would naturally exist?

**Decision rules**
- Choose imperfections that are *caused* by the answers above: this camera's noise, this light's harshness, this place's wear, this body's asymmetry. Random damage pasted on top reads as a filter.
- Include at least: one optical imperfection (corner softness, chromatic aberration, halation), one surface imperfection (stain, scratch, mismatched repair), one human imperfection (flyaway hair, uneven skin zone, posture slump) — scaled to the tier from Q1.
- Keep each imperfection subtle and in physical amounts; an imperfection you notice before the subject is overdone.

**Mini-example:** Portrait at golden hour → *lens flare only because the sun is at frame edge; one side of the face slightly overexposed; flyaway hairs lit from behind; pores visible near the nose, gone in shadow.*

## Q8. What details must remain consistent?

**Decision rules**
- Write the consistency lock-list before generating: character identity and wardrobe, object set, environment layout, lighting direction, weather, time of day, camera perspective. For sequences, lock the still first (image-to-video) and animate motion only.
- Across cuts, re-check the lock-list item by item; identity drift and changing architecture are the most common sequence failures.
- For design: the lock-list is the design-system block — palette hexes, type pairing, radius/shadow tokens — repeated verbatim on every subsequent request.

**Mini-example:** Three-shot product video → lock-list: *same mug, same chipped rim on the left side, window light from frame-left in all three shots, rain on the window in shots 1–2, stopped but glass still wet in shot 3.*

## Q9. Which common AI artifacts should be avoided here?

**Decision rules**
- Pull the risk list from `anti-ai-slop.md` for THIS medium and THIS scene's hardest elements — hands, water, hair, reflections and text break first; crowds and multi-agent interaction multiply morphing.
- Reduce risk by design before prompting around it: hands at rest or holding a prop, signage small/distant/blurred, one primary motion, background motion simple and one-directional.
- State constraints positively on models that produce what you describe negatively ("the face remains identical in every frame"), and use the model's own negative handling per `../research/references.md` / model notes.

**Mini-example:** "Chef chopping herbs, close-up" → risks: fingers + knife + fast motion. Design fix: *slower deliberate cuts, one hand visible guiding with knuckles curled, camera locked-off* — then prompt.

## Q10. What realism quality checks are necessary?

**Decision rules**
- Select the QC route now, not after delivery: the dimension scores and per-medium checklist in `quality-control.md` that apply to this output.
- Plan the inspection method: stills at thumbnail AND 100%; video at 1× then frame-stepped at the worst moments (hands, cuts, first vs last frame identity).
- Define the fail condition in advance: any single dimension under 50 fails the output regardless of the average — so decide which 2–3 dimensions are *critical* for this piece (e.g. human realism + temporal consistency for a talking head) and inspect those first.

**Mini-example:** Talking-head podcast clip → critical dimensions declared upfront: *human realism, temporal consistency, lighting consistency.* QC: frame-step the P/B/M words for lip closures; compare first/last frames; check listener blinks land on clause boundaries.

---

## Output of the engine

A one-paragraph constraint brief (medium + tier, context facts, device/design choice, cause-and-effect pairs, behaviour script, imperfection set, lock-list, risk list, QC route) that is pasted into — or held alongside — the generation prompt. Generation without this brief is how the statistical average gets in.

---

## v1.1 Amendment (2026-11-30) — Q0: The Camera-Relationship Lock, and the Priority Stack

Benchmark Run 001 proved the 10 questions are not sufficient: the v1.0 URI prompt answered all ten and still produced a vlogger filmed in third person, holding the phone to his ear. The missing step runs **before** Q1:

**Q0. What is the camera's relationship to the subject?**
- State, in one sentence, who or what the camera *is*: the subject's own front camera (we see what the phone sees), a second person filming, a fixed tripod, a drone, CCTV. State who holds it, where it points, and whom the subject addresses.
- For self-recorded content the lock sentence is mandatory and goes in the **first 1–2 sentences of the prompt**, e.g.: *"He holds the phone out in front of him, front camera facing him — we see exactly what his phone sees, and he speaks into the lens."*
- If the output's camera relationship is wrong, the output fails regardless of every other score (see the acceptance gates in `quality-control.md`).

**The Priority Stack (also new in v1.1):** after answering Q1–Q10, sort every resulting constraint into the four tiers defined in `prompt-discipline.md` (Core / Stage / Life / Texture) and enforce that module's requirement budget before generating. The engine decides *what is true*; prompt discipline decides *what the model can actually hold*. Generation skips the stack only when the shot is trivially simple.
