# Video Generation

Purpose: produce video shots that obey real motion physics, real camera behaviour and real human performance — short, single-cause shots that edit together like a real shoot.

Depends on: `image-generation.md` (lock stills first), `../core/realism-principles.md`, `../human-realism/movement.md`, `../human-realism/facial-expressions.md`, `../human-realism/speech-and-lipsync.md`, `../cinematography/cameras.md`, `../environments/` (place construction and dynamics), `../core/quality-control.md` (finishing order and video QC).

---

## 1. The layered shot formula (direct a SHOT, not a subject)

```
[CINEMATOGRAPHY]  shot size + ONE camera move + lens
+ [SUBJECT]       subject + starting anchor (position, pose, gaze target)
+ [ACTION]        chronological action: start state → action → end state
+ [CONTEXT]       environment + environment dynamics (see §5)
+ [STYLE]         one light source + film/sensor behaviour
+ [DURATION]      shot length in seconds (see motion budget, §3)
+ [AUDIO]         if the model generates it: dialogue, ambience, silence
```

Weak sentence prompts make the model guess the shot structure, and the camera drifts. Every layer filled = fewer guesses = fewer artifacts.

## 2. Image-to-video: lock first, animate second (most controllable path)

1. Generate the still with `image-generation.md` — look, identity, wardrobe, composition and light all locked there.
2. Anchor language in the video prompt: lock anatomy, facial features, wardrobe and initial camera coordinates from the source image.
3. Direct ONE gentle motion vector.
4. Add only secondary atmospheric physics: hair tips, fabric, dust, steam.
5. Finish per §8.

Pro move: generate the same shot on two models in parallel and cherry-pick takes.

## 3. The motion budget — the #1 anti-morphing rule

> ONE primary motion per shot — subject OR camera, never both. Secondary motion = environment only (rain, steam, hair). Everything else frozen.

- Artifact risk grows with clip length × motion complexity. Generate many short shots and edit, like a real shoot.
- **Faces and emotion beats: 4–6 second shots.** Never stretch one long generation to cover a scene.
- Competing motion (subject walks + camera pans + crowd moves) spends the whole budget and nothing stays stable.
- Physics language in every action line: name weight transfer, contact and consequence — feet plant and push (heel-strike → weight shift → toe-off), objects accelerate and decelerate (never constant speed), fabric lags the body, hair lags the head, soles displace water, hands disturb dust.

## 4. Anti-morphing syntax — state constraints POSITIVELY

Several models produce what you describe negatively. Default constraint block:

```
the face remains identical in every frame; hands keep stable anatomy with
five fingers; no merging of limbs; consistent lighting across frames, no
exposure jumps; smooth temporal interpolation, no flicker or frame popping
```

Negative form (only where the model honours negatives — see §7):

```
morphing, identity drift, flicker, frame popping, extra fingers,
merging limbs, exposure jumps, distorted hands
```

Hands protocol (highest-risk element): reduce risk first — hands at rest, holding a prop with visible contact, one hand visible; avoid interlaced fingers, counting and sign language in close-up unless the workflow is proven for it — then add the anatomy guard above.

## 5. Context and environment dynamics

- Background motion stays secondary and simple: one direction of traffic, a crowd flowing one way out of focus, wind in ONE direction moving hair + cloth + trees consistently.
- Cause and effect must hold across time: rain means wet ground and rippled reflections for the whole shot; a lamp lights what is near it, in every frame.
- Contact persists: feet keep meeting the ground with shadow; objects rest on surfaces, never hover between frames.

## 6. Camera grammar — one per shot

| Grammar | Behaviour to specify |
|---|---|
| Handheld | Two bands, not "add shake": slow body sway ~0.3 Hz (breathing-rate, carries weight) + fine hand tremor 8–12 Hz (carries effort). Prompt: `very small continuous sway plus fine hand tremor, driven by breathing, no sudden jerks` |
| Phone / UGC | Name the hardware, get its artifact bundle — full block in `documentary-and-vlogging.md` §2 |
| Gimbal | Smooth translation WITH subtle operator bob and a motivated path — never floating through walls |
| Drone | Inertia: banking into turns, acceleration curves, wind buffeting, parallax by altitude, no instant direction reversals |
| Tripod / locked-off | Genuinely locked; action moves through the frame |

Keep motion blur consistent with stated fps/shutter (24 fps, 180° shutter = 1/48 s). Motion crisper than its speed allows reads uncanny.

Performance (gaze, blinks, emotion tells, lip-sync closures) is specified in `../human-realism/` — apply those numbers inside the ACTION layer; never write emotion words, write 2–3 physical tells plus one change (start → trigger → end).

## 7. Per-model notes

| Model | Prompting rules | Notes |
|---|---|---|
| Veo 3.1 | The 5-part formula in §1 maps directly (cinematography / subject / action / context / style & ambience) | Native synchronous audio + phoneme-accurate lip-sync in one pass — strongest for talking-to-camera. Ingredients-to-Video (face + wardrobe + setting references) for character consistency. First/Last Frame for control. Scene Extension drifts — prefer short shots |
| Runway Gen-4 | ONE camera verb max (two verbs = camera drift); state constraints positively | Silent — build audio/lip-sync in post. Act-Two performance capture; Director Mode camera language; reference/character consistency workflow |
| Kling | Partially ignores negatives → ALL constraints positive in the main prompt | Strong for high-volume iteration; native dialogue/lip-sync |
| Luma | Cap duration; prompt `smooth slow motion` for fast action | Physically plausible motion/HDR, but temporal flicker in fast motion |
| Pika-class | Short, simple actions | Fast effects + lip-sync for social |
| Sora-class | Single-field: all constraints positive (`the face remains identical in every frame`) | "Cinematic" is over-interpreted → replace with explicit lens + light |
| Seedance | Specify the capture hardware and its artifacts explicitly; explicit exclusion lists work (`no tripod, no cinematic camera work, no text overlays`) | Strong for vertical 9:16 phone work, 4–15 s |

## 8. Multimodal consistency rules (sequences and series)

Across every shot, episode and image in a sequence, preserve:

- **Character identity** — same face, age, distinguishing features; lock with reference images / Ingredients / character sheets wherever the model supports them.
- **Wardrobe** — same clothing, same wear state, unless the story changes it on screen.
- **Environment** — same location geometry, props and entropy traces; architecture does not rearrange between shots.
- **Lighting direction** — the key source stays on the same side at the same colour temperature within a scene.
- **Weather** — wet stays wet; wind direction is global, not per-shot.
- **Camera perspective** — lens character and height consistent within a scene's grammar.
- **Spatial relationships** — who is left/right of whom, distances, eyelines that match across cuts.
- **Time continuity** — time of day, shadow length and sky state progress logically, never jump.
- **Movement continuity** — a motion started in shot N completes or is cut on the action; screen direction preserved (crossing the axis only with a neutral shot between).

Failure names to check for: temporal flicker, object morphing, inconsistent faces, disappearing objects, changing architecture, physically impossible transitions.

## 9. Finishing and QC

Finishing order (de-flicker → step resolution → shadow-weighted grain → vignette → chromatic aberration → motivated flare → shutter-consistent blur → delivery-pipeline compression last) and the full video QC checklist live in `../core/quality-control.md` — run them on the edited sequence, not on single generations. Watch at 1× first, then frame-step the worst moments.
