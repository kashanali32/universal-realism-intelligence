# Facial Expressions — Gaze, Blinks, Micro-Expressions

> Purpose: make faces behave like living faces — eyes that jump and blink on human timing, expressions built from physical muscle tells instead of emotion labels.

## 1. The gaze system — fixations + saccades, never drift

Real eyes do NOT glide. They **fixate, then jump**:

- **Fixations:** gaze holds on a target for **~0.2–1 s** (longer when reading or studying a face, shorter when scanning).
- **Saccades:** between fixations the eye flicks to the next target almost instantaneously. Smooth, slow eye-drift across a scene = robot tell #1.
- **Smooth pursuit** is used ONLY for tracking a slowly moving target (a walking person, a passing car). Never prompt smooth pursuit for a static scene.
- **Eyes lead, head follows:** eyes rotate comfortably ~**±30° horizontal / ±20° vertical**; beyond that, the head turns and the eyes re-centre. Prompt large gaze shifts as: `eyes flick to the door first, then the head turns to follow`.
- Gaze must land on what the scene says the person attends to — a face, an object, a sound source. Prompt gaze as a **sequence tied to action**:
```
looks at the letter → holds → eyes jump to the door at the sound → holds → drops back to the letter
```
- **Micro-saccades** continue even during fixation — a truly frozen gaze is a corpse gaze. In close-up prompts: `tiny involuntary eye movements during fixation, gaze alive`.

## 2. Blink science — the numbers

| Parameter | Real value | Prompt/QC use |
|---|---|---|
| Blink rate at rest | **~15–20 per minute** | Count in QC; far fewer = embalmed |
| Interval | Every **2–6 s, WITH variation** | Conversation: 2–4 s · Idle: 4–7 s |
| Lid close | **~80 ms** | Fast down |
| Lid open | **~150 ms** | Slower up — **asymmetric** |
| Double blinks | **~1 in 8** blinks is a double | Add occasionally for life |
| Blink placement | **Clusters at cognitive closure** — end of a thought, sentence, or decision | Prompt: `blinks once after finishing the sentence` |

**Failure modes:**
- **Dead eye / frozen lids:** no blinks for 10+ seconds outside of a deliberate stare → embalmed look.
- **Metronome blink:** blinks at fixed intervals (every exactly 3.0 s) → malfunction look. Variation is the realism.
- **Symmetric blink:** close and open at equal speed → mechanical. Real lids fall fast, lift slow.
- Blinks also fire on gaze shifts and head turns — pair them: `blinks as her eyes shift to the window`.

## 3. Facial asymmetry — symmetry is the enemy

- No real face is symmetric: one brow sits slightly higher, one eye opens marginally less, the smile pulls stronger on one side, the nose deviates a fraction.
- Prompt it explicitly: `slight facial asymmetry, left brow a fraction higher, smile stronger on the right side`.
- Expressions START asymmetric: a real smile ignites on one side of the mouth first, then spreads. A perfectly simultaneous two-sided smile = emoji.
- Resting faces are not neutral masks: one corner of the mouth rests lower, one eyelid heavier. Give every character a resting asymmetry and keep it consistent across shots.

## 4. The micro-expression method — never write the emotion word

**Video and image models do not act on emotion words.** "Sad", "happy", "angry" produce either nothing or a cartoon mask. The method:

1. **Delete the emotion word** from the prompt entirely.
2. **Write 2–3 agreeing physical tells** — pick from: eyes/gaze · mouth/jaw · hands/body · breath. One cue is ignored; five cues fight and the face twitches.
3. **Write ONE change:** start state → trigger → end state. Emotion is a transition, not a pose.
4. **Frame close enough to read it; hold 4–6 s** for video beats.

Worked syntax:
```
"Her chin tightens; she looks down at the photo and blinks twice; her breath
catches — she ends with a small, wet smile."
```
(start: neutral → trigger: recognises the photo → end: small wet smile)

**2026-12-01 addition — the emotional trajectory within one shot (Luma, read 2026-12-01):** a face whose expression *shifts* inside a single shot reads as a real performance; a single frozen emotion reads as a still. Write the shift as two cue-sets with the turn between them — e.g. "her expression shifts from concentration to joy as her hands release the bike handles" — rather than one static emotion. This is the same start → trigger → end structure as step 3 above, applied inside one continuous take instead of across cuts.

## 5. Emotion cue table — pick 2–3 cues per row, never all

### Grief
- Eyes: gaze drops to a fixed point, slow blinks, eyes glisten
- Mouth/jaw: chin tightens and trembles slightly, lips pressed together
- Body/hands: shoulders drop, hands go still in the lap
- Breath: catches, then one shaky exhale

### Joy
- Eyes: eyes narrow, crow's feet appear
- Mouth/jaw: smile starts on ONE side, then opens
- Body/hands: shoulders lift, hands open
- Breath/voice: short laugh through the nose

### Fear
- Eyes: eyes widen, gaze darts toward the sound source
- Mouth/jaw: lips part, jaw goes slack
- Body/hands: freezes or steps back, hand flies to chest or wall
- Breath: quick, shallow breaths

### Anger
- Eyes: hard stare, does NOT blink
- Mouth/jaw: jaw clenches (masseter visible), nostrils flare
- Body/hands: fists close, leans forward, unnatural stillness
- Breath/voice: breathing through the nose, low even voice

### Surprise
- Eyes: eyes widen, brows shoot up, one long blink after the peak
- Mouth/jaw: mouth opens slightly, jaw drops a fraction — no scream face
- Body/hands: head pulls back a few centimetres, hands lift partway then stop
- Breath: one sharp inhale through the mouth, then a held beat before any reaction

### Disgust
- Eyes: eyes narrow, gaze turns away from the source
- Mouth/jaw: nose wrinkles, upper lip raises on one side, mouth corners pull down and back
- Body/hands: head tilts back and away, one hand rises as if to push the air away
- Breath: breath held, then exhaled through the mouth away from the source

### Contempt
- Eyes: gaze slides sideways, eyelids lower to half-mast, one brow drops
- Mouth/jaw: ONE mouth corner tightens and pulls back (the most asymmetric expression — never both sides)
- Body/hands: chin lifts slightly, head tilts, body weight shifts away
- Breath/voice: a single short exhale through the nose — the scoff

### Concentration
- Eyes: gaze locked on the task, blink rate DROPS while working, blinks return in a cluster at each pause
- Mouth/jaw: lips pressed lightly, tongue tip may touch the upper lip on the hardest part
- Body/hands: head tilts a few degrees, shoulders rise slightly toward the ears, hands slow down and become precise
- Breath: breathing shallows; one deep exhale when the difficult step lands

### Embarrassment
- Eyes: gaze drops down and to the side, then flicks back up to check if anyone noticed
- Mouth/jaw: lips pressed into a suppressed, lopsided smile; cheeks flush (colour rises on cheeks and neck)
- Body/hands: shoulders hunch briefly, one hand touches the neck, face, or hair
- Breath/voice: a short nervous laugh-exhale, voice drops in volume mid-sentence

## 6. Standing failure modes to QC against

- **Dead-eye:** unbroken lens stare + no blinks + no micro-saccades. Fix: gaze target sequence (§1) + beat-tied blinks (§2).
- **Metronome blink:** fixed-interval blinking. Fix: vary 2–6 s, cluster at sentence ends.
- **Mask face:** expression appears full-strength in one frame and vanishes the same way. Fix: build in (ignite one side → spread) and decay out over ~0.5–1 s.
- **Label acting:** prompt said "very happy" and the face grins statically for 8 s. Fix: §4 method — tells + transition, 4–6 s max.
- **Symmetry snap:** both brows, both mouth corners moving identically. Fix: §3 asymmetry prompts.
- **Escalating tail (v1.1.2):** a small closing expression grows into a bigger one by the final frame (half-smile → eyes-closed laugh). Fix: write the tail as a settled, eyes-open state — "eyes stay open, small closed-lip smile, face relaxed" (see v1.1.2 note above).

---

## v1.1 Calibration note (2026-11-30, from Benchmark Run 002)

- **Skin colour accents need dose words.** In Run 002 the brief's "cold-reddened cheeks" rendered at sunburn intensity and cost the URI image its colour dimension. Specify accents at low intensity ("a hint of redness on the cheekbones and nose") and re-check at QC. Full rule: `core/prompt-discipline.md` §5.
- **Anchor the light.** When a brief fixes lighting (overcast, dawn, tungsten), restate temperature and direction in the prompt's stage block; unanchored light drifts warmer and more directional than the brief.

## v1.1.2 Calibration note (2026-11-30, from Benchmark Run 001, Trial 3 — video drift)

- **Video amplifies skin colour accents over time.** "One cheek slightly redder" grew frame by frame and the face broadened by 9 s — dose words, which work for stills, do not hold across a clip. For video prompts, drop the accent or anchor it as constant across time. Full rule: `core/prompt-discipline.md` §5.
- **Closing expressions escalate.** A specified "small half-smile" became an eyes-closed laugh at the tail. Write every closing expression as a settled, eyes-open state: "eyes stay open, small closed-lip smile, face relaxed." Full rule: `core/prompt-discipline.md` §D (Beat contract tail).
