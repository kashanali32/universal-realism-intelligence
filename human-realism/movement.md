# Movement — Human Biomechanics

> Purpose: make bodies move with weight, inertia and contact — gait cycles, turns, breathing and secondary lag — so motion obeys physics instead of floating.

## 1. The physics vocabulary — write causes, not motions

Models learned pixel statistics, not physics. Name the boundary conditions explicitly:

- **Weight transfer:** every step, reach and turn moves the body's mass from one support to another. Write the transfer, not just the destination.
- **Inertia & momentum:** bodies and objects **accelerate and decelerate** — nothing starts or stops at constant speed. A walking person takes 2–3 steps to reach full pace and 2–3 to stop.
- **Contact & consequence:** feet plant and push; soles displace water; hands disturb dust; a hip bumps a table and the table's contents shift. No contact = floating.
- Master prompt line: `movement with real weight transfer, acceleration and deceleration, feet planting firmly with contact shadows, nothing moving at constant speed`.

## 2. Walking — the gait cycle

One full cycle per leg, in this order — prompt the phases and the model stops sliding:

1. **Heel-strike** — heel contacts ground first, leg near-extended.
2. **Weight shift** — body mass rolls over the planted foot; the pelvis drops a few centimetres toward the unsupported side.
3. **Toe-off** — the rear foot pushes off through the toes; that push is what propels the body.

Body signatures of a real walk:
- **Vertical bounce** synced to steps — the body rises and falls ~4–5 cm per cycle, lowest at double-support, highest mid-stride. No bounce = gliding mannequin.
- **Arms swing opposite to legs** (left arm with right leg), elbows soft, swing amplitude grows with pace. Arms pinned or swinging same-side = instant tell.
- **Feet land flat in sequence** with a contact shadow under each step — demand `planted steps, no sliding, no skating`.
- Head stays level (the neck stabilises it) while the shoulders and pelvis counter-rotate slightly.

Prompt-ready:
```
walks with a natural gait: heel-strike, weight shift, toe-off; body bouncing
slightly in sync with the steps; arms swinging opposite to the legs; each foot
planting firmly with a contact shadow, no sliding
```
Camera rule: locked-off OR a single tracking move — never both (see the motion budget: one primary motion per shot).

## 3. Running

- **Forward lean** from the ankles (~10–15° at speed), driving the whole body line.
- **Flight phase:** both feet leave the ground each cycle — the defining difference from walking.
- Knees drive higher, arms pump in compact arcs close to the body (no wide swinging), foot strike moves toward the forefoot.
- Secondary motion speeds up: cloth snaps, hair streams and bounces harder, motion blur on limbs consistent with the stated shutter.
- Slowing down is visible work: stride shortens, lean reduces, arms drop. Nobody goes run → stand in one frame.

## 4. Sitting, standing, turning

- **Sitting down** is a controlled fall: hips hinge back, hands often reach for the seat/armrest, knees bend under load, weight lands and the body settles (a small bounce + exhale). Prompt the settle — appearing seated = teleport tell.
- **Standing up:** lean forward first (nose over toes), hands press thighs or armrests (more with age/fatigue), then the legs extend and the spine stacks last.
- **Turning:** the eyes move first, then the head, then shoulders, then hips, feet last (stepping to re-align). A whole-body instant rotation = turret tell. Older bodies turn in smaller, more segmented steps.
- **Looking around:** gaze jumps target-to-target (see facial-expressions.md §1); the head follows only for shifts beyond ~±30°.

## 5. Head movement — coupled to gaze and breath

- Small continuous micro-adjustments: real heads are never statue-still for more than a few seconds — tiny tilts, weight shifts, a swallow.
- Nods are small (a few degrees) and land on emphasis beats, not on a loop. A nod loop with even spacing = NPC tell.
- Prefer: `subtle head tilt, eyes shifting from off-screen to lens, small natural head movements` over any large gesture.
- The head rides the breathing body: at rest it moves almost imperceptibly with each breath cycle.

## 6. Breathing — always on

- **Rate at rest: ~12–20 breaths per minute**; slower asleep/calm, faster after exertion, quick and shallow in fear.
- **Visible where:** rise of the upper chest and shoulders, expansion at the ribs, shirt fabric moving. Prompt: `breathing visible in the shoulders and chest at a resting rate`.
- **Speech breathing:** inhale at clause boundaries, quick and through the mouth; the exhale powers the sentence and the shoulders fall slightly across it.
- **Emotion in breath:** breath catches (grief, surprise), shaky exhale (grief, relief), held breath (fear, concentration), sigh (a long audible exhale that drops the shoulders — resignation, relief).
- A motionless chest in a resting close-up is one of the fastest "AI" reads. Never omit breathing from a face shot longer than ~3 s.

## 7. Secondary lag — cloth and hair follow late

- **Fabric lags the body:** a coat swings after the turn starts, settles after the body stops; loose sleeves trail arm movements. Prompt: `fabric lagging slightly behind body movement, settling after he stops`.
- **Hair lags the head** (see anatomy.md §6): follows late, overshoots, settles.
- Lag scales with mass and looseness: tight clothing ~no lag; scarves, long hair, loose jackets = most lag. One wind direction must drive hair + cloth + vegetation together.
- Chains, bags, straps and jewellery swing with pendulum timing and keep swinging after the body stops — a strong realism cue when present.

## 8. Crowds — background motion stays simple

- Crowd motion is the fastest route to morphing. Keep it **secondary, simple, and out of focus**:
  - One dominant flow direction (a pavement stream, a queue shuffle, a platform drift).
  - Each person does ONE simple thing (walk, stand, check phone). No interacting pairs in the background.
  - Prompt: `background crowd out of focus, flowing in one direction, simple movements only`.
- Individuals inside a crowd still obey gait rules at thumbnail level: bounce + opposite arm swing reads as "walking" even blurred.
- Traffic follows the same rule: one direction per lane, gaps and queues at lights, consistent speed within a lane.

---

## 9. 2026-12-01 additions — anticipation–action–recovery; the material clue; the settle test

*Source: Media.io, "How to Make AI Video Look Real" (read 2026-12-01); Picsart Seedance 2.5 realism guide (read 2026-12-01). These extend §1's physics vocabulary — they do not replace it.*

- **Anticipation–action–recovery: write all three phases, not just the action.** Natural movement contains a lead-in and a landing. Before reaching for a cup, the eyes look toward it and the shoulder shifts; after placing it down, the fingers release and the hand returns. Prompting only "woman picks up cup" skips both cues and the motion reads as a teleport between poses. For any object interaction, write the glance/shift before and the release/return after.
- **One material clue beats "realistic physics".** Do not ask for generic realistic physics — name one material behaviour that proves the weight: a heavy metal door accelerates slowly and affects the carrier's posture; a paper bag deforms where it is gripped; water flows *around* objects rather than passing through them. One concrete material response in the prompt anchors the whole shot's physics.
- **The settle test — viewers judge weight by how things settle after they move.** A coat must swing heavily and then settle; a door bumps back against the wall and settles; hair overshoots and settles. If the motion ends the instant the body stops, with no lagging settle, the object reads weightless. Write the settle explicitly ("the heavy wet wool swings and drips as she hangs it, and the door bumps gently against the wall and settles") — and use it as a QC check: no settle, no weight.

## 10. 2026-12-03 additions — hands restraint in dialogue prompts

*Source: NOLGIA, "How to make realistic AI videos" (read in full 2026-12-03). Extends §1's physics vocabulary and anatomy.md §3's four hand failure conditions — it does not replace them.*

- **Restrain the hands in dialogue prompts — list what is allowed, and when they stay still.** In dialogue, treat the hands as part of the performance: list the small gestures that are allowed, say the hands should sometimes stay **completely still**, and rule out pointing and influencer gestures — otherwise talking turns into waving. NOLGIA's tested formulation: the hands move only for named small gestures, stay still between lines, and never point or perform to camera. This is the dialogue-side companion to the §9 anticipation–action–recovery rule: hands get a written rest state, not just a written action.

---

## 11. 2026-12-04 additions — you can't prompt your way to gravity; slow-camera vocabulary; energy from the edit

*Sources: T2VPhysBench (Guo et al., arXiv:2505.00337, May 2025 — abstract read 2026-12-04); Predis.ai, "How to Make a Realistic AI Video: 5 Tells to Fix First" (read in full 2026-12-04). These extend §9 (anticipation–action–recovery, material clue, settle test) — they do not replace them.*

- **You can't prompt your way to gravity.** T2VPhysBench tested 10 text-to-video models (open-source and commercial) against 12 fundamental physical laws — Newtonian mechanics, conservation principles, phenomenological effects — with human evaluation. **Every model averaged below 0.60 compliance in every law category** (best: Wan 2.1 at 0.42 overall). The prompt-hint ablation is the decisive finding: even detailed, law-specific physics hints failed to remedy violations, and some hints made the result worse. The implication for prompting: do not spend prompt budget on physics descriptions ("realistic gravity", "accurate momentum") — the model cannot execute them. Fix motion by **choosing the kind of motion models already handle well**, and by the §9 mechanisms (one material clue, the settle test) that work *around* the model's physics gap instead of through it.
- **Slow camera words hold; fast ones fall apart.** Camera moves that keep frame-to-frame change small survive generation: **"slow push-in", "static locked shot", "gentle pan left"**. Words like **"fast", "sudden" and "whip pan"** are where clips fall apart — each frame changes too much from the last for the model to hold geometry. A gentle push-in or a locked-off shot holds together far better than a fast pan or an orbit for the same reason. This is the camera-side companion to §3's motion budget: slow the camera and you buy the model time to stay coherent.
- **Get energy from the edit, not from in-shot motion.** If a sequence needs pace, cut quickly between calm shots rather than asking one shot to move fast. Short shots (3–5 s) give errors less time to pile up, and cutting on movement hides the seam better than any transition.
- **Frame people at medium distance; cut before a big head turn.** Close-ups magnify every flaw in skin, teeth and eyes — and Runway's January 2026 perception study (see quality-control.md §10) found people clips are the easiest for viewers to judge correctly (58–65%). When a shot needs a person doing something fiddly (applying serum, opening a box), film that one shot on a phone and generate the rest around it. End the shot before a large head turn completes — the turn is where faces shift and drift most visibly.
- **Let the product and the setting carry some shots.** Animals, buildings, products and environments are the categories models already handle well (AI clips of them fooled viewers more often than real footage in Runway's study). A sequence that alternates person shots with product/setting shots is easier to keep believable than one that asks a person to carry every frame.

## 12. 2026-12-05 additions — consequences, not verbs; the restraint clause

*Source: elabsai, "Three Steps to Realism, and the One That Actually Matters" (Dec 2, 2026, updated Dec 4 — read in full 2026-12-05, with rendered LTX 2.5 proof: 768×1024, 65 frames, 24 fps, 8 steps, seed 39393). These extend §1 (physics vocabulary) and §9 (material clue, settle test) — they do not replace them.*

- **Write physics as a diminishing sequence — consequences, not verbs.** A video model renders consequences, not verbs. Give it the verb and it performs a generic version; give it the chain of consequences and it has something physical to simulate. "The ball rolls along the floor" reads as animation because nothing in it obeys anything. The version that works: *"the ball is thrown underhand, hits the cracked tile, bounces — and every bounce is lower and shorter than the last, losing energy, rolling to a stop against a spilled can."* Gravity, friction and energy loss, written as a list a reader can count — a **sequence of diminishing values**. The same pattern generalises to every action: a car does not "drift", it moves with *"overhead camera, body perpendicular, three concentric tyre rings"* — the consequence chain, not the verb. Write the decay, not the adjective: each bounce lower and shorter, each step heavier, each swing slower.
- **The restraint clause — name what it must *not* become.** Models default to spectacle. When a subject could tip into horror, fantasy or melodrama, cap it in the prompt: *"Realistic, not a monster: no glowing eyes, no fangs, no gore."* Naming what the thing must not become keeps it physical — it is the most useful clause in the elabsai post, and it works because the model's default for an infected dog (milky eyes, matted fur, bald patches, dark veins, torn harness) is a monster, not an animal. Apply the same cap to any charged subject: name the spectacle version explicitly, then forbid it.
- **Restraint reads as real; emphasis reads as performance.** Small, specific, underplayed movement carries a performance: *"her hands trembling, not shaking; her breathing hard through her nose; the tear running through the dirt on her cheek; she lowers the rifle slowly, and does not sob."* A trembling hand is a physical detail; a shaking hand is acting. When directing a performance in a prompt, write the smaller verb and the withheld reaction — the thing the character does *not* do is often the most believable line in the shot. This is the performance-side companion to §10's hands restraint in dialogue.

## 13. 2027-01-02 additions — hands carry meaning: reliability-weighted pose, one-factor counterfactual QC (SignDiT)

*Source: He et al., "SignDiT: Hand-Faithful Pose-Guided Video Generation for Sign Language" (arXiv:2612.47450, submitted Dec 29, 2026; abstract read in full Jan 2, 2027, full paper unread). Extends §10's hands restraint and anatomy.md §3's hand failure conditions — it does not replace them.*

- **Plausible body motion can still corrupt the hands.** Pose-guided generation produced believable overall movement while destroying the small hand articulations that carry meaning. QC consequence for any gesture-critical clip (signing, instrument playing, tool use, counting on fingers): score the hands separately from the body, at full resolution, frame by frame through the fastest articulation — a clip that passes body QC can still fail hand QC, and overall-quality approval hides it (same shape as video-generation §34's assignment audit).
- **2D keypoints alone are ambiguous — name the 3D cues.** SignDiT gives 2D keypoints and projection-ambiguous 3D cues (surface orientation, relative depth, occlusion order) separate conditioning paths, weighted by a reliability field over body parts and time. Prompt/brief translation: when hands matter, state palm orientation, which hand is in front, and finger-vs-thumb occlusion explicitly ("left palm facing camera, right hand behind it, thumb visible over the index finger") instead of naming the gesture alone; where a pose tool is used, distrust its hand keypoints exactly when hands overlap or move fastest — that is where reliability drops.
- **One-factor counterfactual check.** Their Sign-DPO stage edits one phonological factor at a time and applies the preference loss only to the edited region/frames. Creator version for repair: change ONE hand variable per regeneration (orientation only, or occlusion order only) and compare only the hand region/frames — changing the whole prompt re-rolls the body you already approved.
- **Numbers with scope.** Best on 15 of 18 reconstruction/realism/identity measures across How2Sign, CSL-Daily and Phoenix; best on all six independent hand measures on How2Sign; back-translation BLEU-4 +3.22–3.79 over the strongest generated baseline, within 1.83 of real video; eight native ASL signers preferred it in 76–94% of blinded comparisons — authors' benchmarks, abstract-only, sign-language domain; treat as evidence that hand-specific conditioning/QC pays, not as a general hand guarantee.
