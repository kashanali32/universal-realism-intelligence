# Prompt Discipline — The v1.1 Core Upgrade

**Added 2026-11-30 (URI v1.1.0).** This module exists because of a measured failure, not a theory: in Benchmark Run 001, the URI-processed prompt *lost* to the plain baseline (74.9 vs 79.9) even while winning 6 of 12 quality dimensions. The texture instructions worked; the prompt as a whole failed, because it asked the model to satisfy ~40 simultaneous requirements with no stated priority — and the model resolved the overload by picking the most statistically typical interpretation (a man on a phone call) over the brief's actual core (a man filming himself). External testers reported the same pattern: URI ON produced *worse* results than URI OFF. This module is the fix, and it now outranks every other module: **no generation leaves URI without passing through prompt discipline.**

**The principle:** generative models do not execute prompts like rule engines; they pattern-match toward the most plausible output (Creatide, 2026). Every added requirement competes with every other (Pippit, 2026, citing CVPR 2025 T2V-CompBench on compositional generation difficulty). Length is not the problem — *requirement load and missing priority* are (Aelia Vision, 2026). A prompt fails when its core instruction can be outvoted.

---

> **Evidence (module):** confidence: medium · source: practitioner + Benchmark Run 001/002 corrections · status: partially-tested · limits: budgets are model-specific; newer models tolerate longer prompts.

## 1. The Priority Stack (apply to every prompt, every medium)

Rank every candidate instruction before writing the prompt. Higher tiers are never sacrificed for lower ones.

| Tier | Contents | Rule |
|---|---|---|
| **1 — Core (never cut, never bury)** | Subject identity • **camera relationship** (who/what the camera is, who holds it, what it sees) • the ONE primary action | Written in the **first 1–2 sentences**. If the model remembers nothing else, it must remember this. |
| **2 — Stage** | Setting/context facts • the single light source and its direction/quality | One short block. Facts, not adjectives. |
| **3 — Life** | 3–5 entropy details (URI entropy pass) • material behaviours that carry the scene | Specific and few. These are URI's proven wins — keep them, cap them. |
| **4 — Texture** | Skin micro-detail, grain, micro-motion, gaze/blink behaviour | **Only if budget remains** (§2). Written qualitatively (§4). First thing cut when a generation fails. |

If an instruction cannot be assigned a tier, it does not go in the prompt.

## 2. Requirement budgets (hard caps)

- **Video, one shot:** ≤ **7 hard requirements** total across tiers 1–3, plus ≤ 3 tier-4 texture notes. One subject, one primary action, one camera behaviour, one readable ending state (Pippit, 2026).
- **Image:** ≤ **10 hard requirements**; a still can absorb more than motion can (PixVerse, 2026).
- **Sequences:** the budget applies **per shot**, not per sequence. Split scenes into shots instead of stacking requirements (Aelia Vision, 2026).
- **Quality fluff is banned at every tier:** "ultra-realistic, 8k, masterpiece, flawless, high quality" consume budget and push toward the CGI average (founding research). Replace with tier-2 facts.

## 3. Front-loading and structure

- Video models weight the opening most; the clearest statement of the core action survives the full clip (PixVerse, 2026). Tier 1 goes first, in plain words, before any style language.
- Chronological order for actions: describe events in the order they happen on screen (Creatide, 2026).
- One camera behaviour per shot. Opposing instructions (dolly-in + handheld shake, deep focus + shallow bokeh, two light directions) are conflicts, not richness — run the **conflict scan** before generating: list every camera, focus, light and motion instruction and delete one of each opposing pair.

## 4. Numbers discipline

URI v1.0 specified performance numerically (blinks 15–20/min, glances held 0.6 s, gaze 60% on lens). Models cannot execute numeric choreography; the numbers consume budget and create pseudo-requirements the model "satisfies" by distorting something else.

- **In prompts:** convert numbers to qualitative beats — "looks into the lens most of the time, glances once at the balcony, then back", "blinks naturally at the ends of phrases".
- **Numbers stay only where the model exposes them as parameters** (duration, aspect ratio, seed) or in reference-driven tools (Sora Characters clip length, etc.).
- The numeric science remains in the human-realism modules — as *evaluation* knowledge for QC (what to check in the output), not as prompt text.

## 5. Restraint defaults (calibration, from Benchmark Run 002)

- **Colour accents on skin** (cold-reddened cheeks, sunburn, flush) are specified at **low intensity** ("a hint of", "slightly") — v1.0's unqualified wording rendered sunburn-strength redness.
- **v1.1.2 video amendment — drop or anchor, never dose alone (Benchmark Run 001, Trial 3, 2026-11-30):** in **video** prompts, low-intensity dose words are NOT enough — "one cheek slightly redder" amplified frame by frame across the clip and the face broadened by the end (the Run 002 calibration flaw repeating on a new surface, now with a time axis). For selfie-vlog / video prompts, either **drop skin colour accents entirely** (preferred — the accent buys little and costs the colour and temporal-consistency dimensions) or **anchor the accent as constant across time** ("the same faint redness on one cheek in every frame, never growing, never spreading"). The low-intensity dose rule above remains the **image** rule only; video gets the drop-or-anchor rule.
- **When the brief fixes the light** (e.g. "overcast dawn"), restate its colour temperature and direction in tier 2 even if it feels redundant; unanchored, models drift toward warmer, more directional "prettier" light.
- Every imperfection is dosed: an imperfection noticed before the subject is overdone (Decision Engine Q7) — under discipline, dose words are mandatory for tier-3/4 items.

## 6. Mode rules

- **Text-to-video:** the prompt must carry the scene (tiers 1–3 in full).
- **Image-to-video:** the still already carries identity, setting and light — the prompt shrinks to **motion + camera + what must not change**. Re-describing the image wastes budget and fights the reference (reference-over-text prioritisation, Creatide 2026). Tier 1 becomes: the action + the camera relationship + the lock sentence.
- **Video-to-video / character tools:** identity comes from the reference; prompt carries action and scene changes only.

## 7. Failure-mode library (symptom → cause → fix)

| Symptom in output | Likely cause | Fix (in this order) |
|---|---|---|
| Right scene, wrong event (vlogger "on a phone call") | Camera relationship never locked; core outvoted | Add the Camera-Relationship Lock (Decision Engine Q0) in sentence 1–2; cut tier-4 until core holds |
| Subject changes clothes/face mid-clip | Too many actions or cuts in one generation; identity stated once, late | Front-load identity; one action per shot; lock still first (I2V) |
| Everything present, scene feels confused/generic | Requirement overload; no priority | Rebuild with the stack: ≤7 hard requirements; delete duplicates and fluff first |
| Face warps in final seconds | Long clip + close framing + heavy motion stack | Shorten the shot; end on a wider or calmer frame; cut tier-4 motion notes |
| Hands break during a task | Fast/complex hand action + both hands + close-up | Slow the action, one hand + prop, camera locked (Decision Engine Q9 design fix) |
| Skin looks sunburned / colour too strong | Unqualified colour-accent wording | Apply §5 restraint defaults |
| Skin colour accent grows across the clip; face broadens by the end (video) | Dose words alone — video amplifies a "slight" accent frame by frame (Run 001 Trial 3) | v1.1.2: drop the accent from video prompts, or anchor it constant across time (§5) |
| Closing expression escalates (half-smile → eyes-closed laugh) | Tail written as a small expression the model can overshoot | v1.1.2: write the tail as a settled, eyes-open state — "eyes stay open, small closed-lip smile, face relaxed" (§D) |
| Light warmer/prettier than brief | Unanchored light description | Restate temperature + direction in tier 2 (§5) |
| Model ignores the one thing that mattered | It was mid-prompt, surrounded by equals | Move it to sentence 1–2; delete two lower-tier items (PixVerse: the opening carries the weight) |
| Output got WORSE after adding a fix | Fixes stacked without removing anything | **Subtract before you add** (§8) |

## 8. The subtract-before-add loop (iteration rule)

When a generation fails: (1) name the failing dimension; (2) **remove** the lowest-tier requirements that compete with it; (3) change **one thing** per iteration (per the Sora 2 guide discipline, v1.0.1); (4) only re-add a detail after the core holds for a full generation. Never respond to a failure by making the prompt longer. A prompt that grows on every retry is the failure mode this module exists to kill.

## 9. Pre-flight checklist (30 seconds, every generation)

1. Tier 1 in the first two sentences? Camera relationship locked (Q0)?
2. Hard requirements within budget (§2)? One action, one camera behaviour?
3. Conflict scan done (camera/focus/light/motion pairs)?
4. Numbers converted to beats (§4)? Fluff words deleted?
5. Restraint doses on accents and imperfections (§5)?
6. Mode rule applied (§6) — not re-describing a reference image?

If any answer is no, fix the prompt, not the model.

---

*Sources: Aelia Vision, "Over-Detailed Prompts: Fix Overloaded AI Film Prompts" (2026); Pippit, "Why Long AI Video Prompts Fail and How to Fix Them" (2026, citing CVPR 2025 T2V-CompBench); Creatide AI, "Why AI Videos Ignore Prompts" (2026); PixVerse Blog, "7 AI Video Prompt Mistakes That Quietly Wreck Your Clips" (2026). Plus URI's own Benchmark Runs 001–002 (this repo). Full citations in `research/references.md`.*

---

## v1.1.1 Additions (2026-11-30) — distilled from six competitor skills

ChatGPT's own recommendations for this problem space (realistic-video-prompting, RealShot Director, Cinematic Video Skill, Cinematic, AI Film Skills, Cinema Skills) were read in full and mined. What follows passed URI's quality gate; what duplicated URI was skipped, and two genuine conflicts are ruled on explicitly, per the update policy. Full citations in `research/references.md`.

### A. States, not negations (nigo-studio R8; Cinematic Video Skill)
In prompt **prose**, never write what must NOT appear — the negated token still gets injected ("no gun" summons the gun; "no subtitles" can summon subtitles). Write the positive state instead: "holster stays clipped, both hands empty." To remove something from a draft, delete the sentence that caused it rather than adding a "don't."
**Ruling on the exclusion conflict:** HiAPI's skill *requires* ≥3 explicit exclusions per camera section. Both rules are kept, separated by channel: exclusions belong in the model's **negative-prompt parameter** or a clearly separated negative block where the model supports one — prose stays positive. Where a model has no negative channel, convert each exclusion to its positive state.

### B. Verbal-reinforcement asymmetry (nigo-studio R1) — with the unit distinction
- **Characters:** across separate generations/takes, re-state the reference's persistent traits in words (hairstyle, clothing, distinguishing gear), exactly as shown, never contradicting the reference. Verbal restatement is what holds identity across takes.
- **Scenery:** do the reverse — assign the reference its role and write motion *through* the space without re-describing its details; re-described scenery gets re-drawn on the prompt's terms and drifts.
- **Unit distinction (resolves the RealShot tension):** inside ONE multi-shot prompt, define the character once and refer back — re-describing from scratch per shot encourages drift. Across separate generations, restate in full. The rule flips with the unit.

### C. Word allocation by predictability (nigo-studio R2, R5, R11)
- Write **motion, not outcomes**: never double an action with its visual result ("walks to the far door" + "recedes, growing smaller") — outcome words become exaggerated performance goals.
- **Delegate predictable physics** (weight shift, cloth, dust) to 1–2 words ("with full weight transfer"); spend 1–3 explicit sentences only on what no viewer could guess (a feint, a deliberate miss, who is winning).
- **Speed is rendered, not effort-worded:** "sprints with explosive power" still reads as jogging. Instead: bring the background closer, let one foreground object cross once, clip the subject at the frame edge, state the motion blur.

### D. The Beat contract — head → turn → tail (Cinematic Video Skill)
Every shot prompt names three things: what is true at the **head**, the single **TURN** (the change), and what is true at the **tail** — "She is scanning the shelf; she finds it; her hand stops and her shoulders drop." If you cannot name the turn, you have an animated photo, not a shot. This block is the **last thing cut** when trimming to budget — it outranks texture.
**v1.1.2 tail rule (Benchmark Run 001, Trial 3, 2026-11-30):** the tail must be written as a **settled state with eyes open**, never as a small expression the model can escalate — a specified "small half-smile" became an eyes-closed laugh that broadened the face by the final frame. Write it as: "eyes stay open, small closed-lip smile, face relaxed" — a state the clip can hold, not a peak it can overshoot.

### E. Per-model token ceilings (Cinematic Video Skill — practitioner-reported, flagged for re-verification)
Requirement budgets (§2) count *demands*; models also cut *text*. Veo silently truncates input at ~480 tokens — and the tail is where imperfections and grade live, so they are what gets lost; working budget **260–340 words**. Runway is stricter (~1,000 characters). When over budget, cut the least load-bearing sentence — never the beat, the imperfections or the signature detail.

### F. Punctum — one signature detail per shot (Cinematic Video Skill)
Include exactly **one** small, specific, faintly irrational detail that makes this shot *this* shot — "a child's drawing taped inside the equipment door", "a wedding ring worn over a work glove." It is not a flaw and not an entropy trace; it is a fact with a story behind it, and it is what stops a shot reading as stock. Exactly one — more becomes clutter. (Sits at Tier 3, alongside the entropy pass, and is protected like it.)

### G. Two refinements to existing rules
- **Pick-two motion budget:** when a scene legitimately needs more movement than one primary motion, camera, subject and environment may move — **pick any two**; the third stays still. (A bounded relaxation of §2, not a repeal.)
- **Imperfection floor for UGC/documentary tiers:** restraint dosing (§5) caps *accents and colour*. For phone-footage and documentary tiers the commoner failure is under-flawing: hold a floor of ~5 *caused* flaws per shot (≥2 of them motion-specific) on those tiers. Ceiling for accents, floor for caused flaws — different dials, no conflict.

### H. Failure taxonomy P1–P6 with a fixed repair order (RealShot Director, Mode F)
Classify a failed generation before touching the prompt:
- **P1 Performance** — constant smiling, choreographed gestures → reduce acting instructions; add gaze-away and interrupted micro-actions; let the subject ignore the camera.
- **P2 Camera** — floating/perfect framing → script operator behaviour and latency (see `../cinematography/cameras.md`).
- **P3 Optical** — focus/exposure behaviour wrong → restate the device and its artifact bundle.
- **P4 Motion** — floaty, weightless → delegate physics in 1–2 words (§C); slow the action.
- **P5 Continuity** — identity/geometry drift → locks, references, shorter shots.
- **P6 Narrative Overload** — too much story → **cut 30–50% of the actions**; ceiling of **4–6 beats per 15 s**.
Repairs are applied in this strict order: **performance → action density → camera → continuity → focus/exposure → texture LAST** — texture defects cannot rescue unnatural acting. This extends the §7 library: diagnose by class first, then use the symptom table.
