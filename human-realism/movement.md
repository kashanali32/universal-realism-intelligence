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
