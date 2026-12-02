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
| Veo 3.1 | The 5-part formula in §1 maps directly (cinematography / subject / action / context / style & ambience) | Native synchronous audio + phoneme-accurate lip-sync in one pass — strongest for talking-to-camera. Ingredients-to-Video (face + wardrobe + setting references) for character consistency. First/Last Frame for control. Scene Extension drifts — prefer short shots. **2026-12-02 (December re-verification, part 2):** Google Flow retires **Veo 3.1 Fast, Veo 3.1 Quality and Omni Flash 1.1 on Dec 5, 2026** — confirmed against Flow's help page via trackers that read it Nov 26–30, 2026 (Cirrela, Filmora, appfor.ai); this closes the Dec 1 open item. After Dec 5, Flow keeps **Veo 3.1 Lite only** (4/6/8 s, 720p, 10 Flow credits a clip). Veo 3.1 stays GA on Google Cloud (Gemini Enterprise Agent Platform, `veo-3.1-generate-001` / `veo-3.1-fast-generate-001`) until **at least May 4, 2027**; the Gemini API Veo 3.1 previews already shut down Oct 22, 2026. If a workflow still names Veo 3.1 in Flow or the Gemini API, re-point it to **Gemini Omni 1.2 Flash** (or Veo 3.1 Lite inside Flow). |
| Runway Gen-4.5 / Aleph 2.0 | ONE camera verb max (two verbs = camera drift); state constraints positively | Silent — build audio/lip-sync in post. **Gen-4.5** (Dec 1, 2025): 2–10 s clips, 720p output, 5 aspect ratios, 12 credits/s ($0.12/s API), first frame only for I2V. **Aleph 2.0** (in-context editor, launched May 21, 2026): edits existing clips up to 30 s at 1080p, 28 credits/s, prompts up to 1,000 chars — use Aleph to change one thing in a real take instead of regenerating it (targeted-edit workflow, §11). Runway's own named weak spots for Gen-4.5: causality errors and object permanence. Act-Two performance capture; Director Mode camera language; reference/character consistency workflow. (Second-hand, from Runway docs via Nov 2026 comparisons — re-verify against runway.com in the December cycle.) |
| Kling | Partially ignores negatives → ALL constraints positive in the main prompt | Strong for high-volume iteration; native dialogue/lip-sync |
| Luma | Cap duration; prompt `smooth slow motion` for fast action | Physically plausible motion/HDR, but temporal flicker in fast motion |
| Pika-class | Short, simple actions | Fast effects + lip-sync for social |
| Sora 2 — RETIRED 2026-12-01 (see §10) | Single-field: all constraints positive (`the face remains identical in every frame`); "cinematic" is over-interpreted → replace with explicit lens + light | **Full Sora 2 guidance in §10 (2026-11-30, official OpenAI guide):** `sora-2` 720p, `sora-2-pro` up to 1080p; duration 4–20 s (API parameter, not prose); Characters API — reusable character from a 2–4 s reference clip, max 2 per generation; extension uses the full clip as context, up to 6× = 120 s total; two 4 s clips stitched beat one 8 s clip; actions in beats/counts; dialogue in a separate labelled block (4 s = 1–2 short exchanges); palette anchors = 3–5 named colours; edit one thing at a time | **RETIRED 2026-12-01:** OpenAI discontinued the Sora web/app on Apr 26, 2026 and the Sora API on Sep 24, 2026, with no one-to-one replacement — do not start new Sora work. The §10 craft rules transfer to other models; the Sora-only parameters (Characters API, `seconds` parameter, 6× extension) do not. |
| Higgsfield Standard | Identity-locked character shots: upload one front-facing reference still; same reference every time, re-upload it when returning to a session; 3–4 variants per character beat | Strongest current option for multi-cut character work — face, skin tone and proportions hold across cuts within a session. Prompt structure: `[character] in [setting and lighting]. [action/expression]. [camera angle]. [mood]. Cinematic. [aspect ratio]` (8frame, tested workflow, 2026-11-30). **Do not mix** Higgsfield face shots with Kling clips of the "same" character — Kling has no such locking, so the face will differ; cut to over-shoulder, silhouette or action-blur angles instead |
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

---

## 10. 2026-11-30 additions — Sora 2 (official guide), input hierarchy, sound — ⚠ SORA RETIRED 2026-12-01, see note below

*Source: OpenAI Sora 2 Prompting Guide (developers.openai.com), read 2026-11-30; Runway/Higgsfield/Kling/Google guides via Superdirector's realism guide, read 2026-11-30. These extend — never replace — the rules above.*

> **⚠ RETIRED — 2026-12-01 correction (December monthly re-verification, part 1):** OpenAI discontinued the Sora web and app experiences on **April 26, 2026** and the Sora API (`sora-2` / `sora-2-pro`, Videos API) on **September 24, 2026**, listing no one-to-one replacement (OpenAI Help Center, "What to know about the Sora discontinuation", read 2026-12-01; OpenAI deprecations page). The §10.1 capabilities and §10.2 craft rules below are **kept as archival technique knowledge, not as a live model guide** (per the additive-only policy, §2 — annotate, never silently delete): the prompt-craft rules (beats/counts, Dialogue block, palette anchors, one-change-at-a-time edits, strip-back remedy, director's-brief template) transfer directly to Kling 4.0, Seedance 2.5, Gemini Omni and Runway Gen-4.5; the Sora-specific parameters (Characters API, the 4–20 s `seconds` parameter, 6× extension to 120 s) have no live equivalent to map to. Do not start new Sora work; if a tutorial tells you to use Sora, switch to a current model (Seedance 2.5, Wan 3.0, Gemini Omni, Veo 3.1 on Google Cloud). Existing Sora exports can still be requested at sora.chatgpt.com/sunset, per OpenAI.

### 10.1 Sora 2 — capabilities and parameters (ARCHIVED — model retired; see the note above)

- **Models:** `sora-2` (720p: 720×1280 / 1280×720) and `sora-2-pro` (up to 1080p: 1920×1080 / 1080×1920, plus 1024×1792 / 1792×1024). Duration is an API parameter, not prose: `seconds` = 4, 8, 12, 16 or 20 (default 4). Writing "make it longer" in the prompt does nothing — set the parameter.
- **Characters API (identity lock, new in Sora 2):** upload a short reference clip (MP4, 2–4 s, 720p–1080p, 16:9 or 9:16) to create a reusable character, then refer to it by name with its character ID in later generations. Up to **two characters per generation**; works for animals and objects, not only people. This is the strongest Sora-native answer to the identity-drift problem in §8 — use it instead of re-describing the character in prose every shot.
- **Video extension:** extend an existing video with the **full original clip as context** (not just the last frame). Individual extensions up to 20 s; a video can be extended up to **6 times, for a total of 120 s**. Prefer extension over one long generation when continuity matters.
- **Instruction-following degrades with length:** OpenAI's own advice is that two 4-second clips stitched in editing beat a single 8-second clip. This is the official confirmation of the §3 motion budget — short shots are not a workaround, they are the intended workflow.

### 10.2 Sora 2 — prompt craft that is new or newly confirmed

- **Actions in beats and counts, not verbs alone:** "Actor walks across the room" is weak; "Actor takes four steps to the window, pauses, and pulls the curtain in the final second" is strong. Describe actions as timed beats so they land inside the clip's seconds.
- **Dialogue block:** put dialogue in a separate labelled block below the prose description, speakers labelled consistently, alternating turns. A 4-second shot holds **one or two short exchanges**; an 8-second clip a few more. Long, complex speeches will not sync and will break pacing — write the line to fit the seconds.
- **Palette anchors:** name **3–5 colours** (e.g. "amber, cream, walnut brown") alongside the lighting description — this is what keeps the palette stable when several clips are cut together.
- **Light quality, stated as a rule:** diffuse light across the frame reads calm and neutral; a single strong source creates sharp contrast and tension. Pick one and write it as a physical fact.
- **Edit discipline (one change at a time):** when editing a video, change exactly one thing per pass ("same shot, switch to 85 mm" / "same lighting, new palette: teal, sand, rust") and pin the result as a reference before the next tweak. If a shot keeps misfiring, **strip it back — freeze the camera, simplify the action, clear the background — then layer complexity back step by step.** Do not re-roll the same failing prompt.
- **Ultra-detailed director's brief (for shots that must match real cinematography):** structure the prompt as labelled sections — Format & Look (duration, shutter, capture emulation, grain, halation) · Lenses & Filtration (primes, diffusion filter, CPL) · Grade/Palette (highlights/mids/blacks) · Lighting & Atmosphere (source direction, bounce, negative fill, practicals, atmos) · Location & Framing (foreground/midground/background) · Wardrobe/Props/Extras · Sound (diegetic only, with levels) · Timed shot list (e.g. 0.00–2.40 "Arrival Drift", 2.40–4.00 "Turn and Pause") · Camera Notes (why it reads) · Finishing. This is the format to use when the brief is "match a 35mm handheld documentary" rather than "make a nice clip."

### 10.3 Input-strength hierarchy — start from the strongest input the shot allows

Ranked by Runway's realistic-video guide: **text-to-video** invents everything (least consistent) < **image-to-video** (composition, lighting and subject locked in the still) < **video-to-video** (motion based on real motion — usually the most realistic motion). Use the **lowest rung that can carry the shot**: shoot or source a reference clip when the motion must be right; start from a still when identity and framing must hold; use text only to explore. For ads, reference-to-video with separate images of the person, the product and the place — the model composes the shot while holding each element to its reference — is usually the best fit. This extends §2: image-to-video is the default, video-to-video is the upgrade when motion is the risk.

### 10.4 Sound is half of believability

A silent video, or a voice with no room around it, gives AI away as fast as anything visual. Ask for **the room, not a track**: traffic outside a car, a kitchen hum, a chair creak — stated in separate sentences from the visual description. Keep music under speech or leave it out. In the edit, generate multiple ~5-second clips and cut them together, then grade for cohesion so separate renders sit in the same world; keep lighting logic consistent across the cut. (Runway, Google and Fairytale guides via Superdirector, 2026-11-30.)

---

## §11 (2026-11-30) — Model landscape refresh: long takes, keyframe locks, targeted edits

The model table earlier in this module predates the October–November 2026 releases and now steers readers wrong in three places. This dated refresh corrects the steering (per the update policy's refinement rule; full monthly re-verification remains due December 2026):

**What changed in the market (Oct–Nov 2026):**
- **Kling 4.0** (Kuaishou, Oct 15): single clips of 3–30 s up to 4K, up to **10 keyframes** per clip, **Omni Reference with up to 15 inputs** (10 images + 5 videos), stereo audio, improved lip-sync, and **targeted edits** — change an expression or a camera move while the rest of the shot stays put.
- **Seedance 2.5** (ByteDance, Jul 31): 30 s single pass, up to 30 image + 10 video + 10 audio references, timestamp-level editing.
- **Gemini Omni 1.2 Flash** (Google, GA Nov 5) has **replaced Veo in the Gemini app**, and the Veo 3.1 Preview was shut down in the Gemini API (Oct 22) — Google-app workflows should now be written against Gemini Omni (15 s clips, multi-turn conversational editing). Veo survives on Google's enterprise platform.
- **Gemini Omni 1.2 Flash — pricing and duration (added 2026-12-01):** GA Nov 5, 2026 at **~$0.07/s at 720p** in the Gemini API (30% below Omni 1.1 Flash's ~$0.10/s); clips **3–15 s**; drafts at 360p/720p upscalable to 1080p/4K; better lip sync; multi-turn conversational editing. From **Dec 3, 2026**, Gemini API calls to Omni 1.1 Flash route to 1.2 automatically — treat 1.1 as gone. **Veo 3.1** stays GA on Google Cloud (`veo-3.1-generate-001` / `veo-3.1-fast-generate-001`) until **at least May 4, 2027**; Veo 3.1 clips are 4/6/8 s with +7 s extensions. (Google blog + Gemini API pricing/docs, as verified by Spectrum AI Labs' Nov 28, 2026 pass — second-hand; re-verify against Google's own pages in the December cycle.)
- **Blind-vote realism leaders** (Artificial Analysis Video Arena, human votes, checked Nov 9–13, 2026, via AIVeed's citation): text-to-video #1 **Wan 3.0** (Elo 1,175), image-to-video #1 **Seedance 2.5** (Elo 1,161), MiniMax H3 top-4 on both boards. Prefer arena evidence over vendor claims when choosing a model for realism work. (Second-hand citation — flagged for the December re-verification pass.)

**The three techniques this unlocks (apply immediately):**
1. **The long-take rule.** URI has always said identity drifts at cuts and across temporal windows. With 30 s single-pass models (Kling 4.0, Seedance 2.5), a continuous scene should now be generated as **one long take instead of stitched 10 s clips** whenever the action fits one shot — every avoided cut removes a face-change opportunity. The per-shot requirement budget (prompt-discipline §2) still applies; a long take is one shot, not an excuse to stack scenes.
2. **Keyframe + reference locking is the new consistency lock.** The Decision Engine Q8 lock-list is no longer just prompt text: on Kling 4.0, pin it with first/last frames + up to 10 keyframes and the Omni Reference set; on Seedance 2.5, with the reference batch. Same face/wardrobe/set across a sequence = generate the lock stills first, then bind every clip to them.
3. **Targeted edits industrialise subtract-before-add.** Kling 4.0's expression/camera-only edits and Gemini Omni's multi-turn editing let you change **one variable per iteration** (prompt-discipline §8) without re-rolling the whole shot — the previous workflow (regenerate everything, hope the good parts survive) is obsolete on these models.

*Sources: AI-0 November 2026 release roundup (ai0.sevensoft.net); The Brief Script AI video news tracker (updated Nov 22, 2026); AIVeed realism ranking citing Artificial Analysis Video Arena (Nov 2026); Kuaishou/Kling release notes as summarised therein. Vendor capability claims are as-reported; arena rankings are the load-bearing evidence.*

### 2026-12-02 additions — Kling 4.0 verified against the vendor release; Veo 3.1 Flow exit confirmed (December re-verification, part 2)

*Sources: Kuaishou press release via GlobeNewswire/Nasdaq (Oct 16, 2026), read 2026-12-02; fal.ai "What is Kling 4.0?" (spec table from Kling's release notes); saeedai Kling 4.0 launch tracker (updated Nov 17, 2026); Cirrela / Filmora / appfor.ai Veo 3.1 trackers citing Google Flow's help page (read Nov 26–30, 2026). These extend §11 — they do not replace it.*

- **Kling 4.0 — vendor-verified, with one correction.** The Oct 15, 2026 launch is confirmed (Kuaishou press release): 3–30 s single-pass clips, up to 10 keyframes, Omni Reference up to 15 assets (10 images + 5 videos + up to 7 subjects), stereo audio, 4K/1080p/720p, 21:9 ultrawide, prompts up to 8,000 tokens. **Correction to §11:** the release notes list **10-bit HDR output as "coming soon", not live** — the press release's "supports up to 10-bit HDR" wording and the Nov 17 tracker disagree, and the tracker (later, product-checked) wins until HDR is seen in the product; do not brief HDR delivery on Kling 4.0 yet. Likewise **video extension to 2 minutes is coming soon**, not live. What *is* live since Oct 28, 2026: the developer API; **Kling 4.0 Flash** is fully live (faster tier: 3–20 s, 720p, no keyframes — the draft tier for the §13 draft-first workflow). Pricing signal: ~15 credits/s at 1080p. **Reference types that matter for realism work:** Kling 4.0 accepts three-view character sheets, image grids, storyboards and wireframes as references, plus video inputs for character performance, action, camera movement and narrative pacing — feed it a three-view sheet (anatomy.md) and a storyboard, not just a hero still.
- **Veo 3.1 — Flow exit confirmed, closes the Dec 1 open item.** Flow retires Veo 3.1 Fast, Veo 3.1 Quality and Omni Flash 1.1 on **Dec 5, 2026** (three days from this update); Veo 3.1 Lite stays in Flow; Veo 3.1 stays GA on Google Cloud until at least May 4, 2027. Full routing in the §7 Veo row above.

---

## §12 (2026-11-30) — Seedance 2.5 production rules (nigo-studio, distilled from production retakes) + the Reverse-Director workflow

### Reference role mapping with exclusion clauses (Seedance reference-to-video)
One line per reference, naming what it defines AND what to ignore: *"@Image 1 defines the man's facial features, hairstyle, and clothing. Do not use the image background."* Hard rules:
- A single-person reference must never define two characters who appear together.
- An environment reference is design material, not a viewpoint. When the camera must not copy it, add the explicit sentence: *"@Image 2 is a style reference only, not a fixed keyframe; the model extends the world and the subject moves through real space."*
- Number roles in the user's upload order, and tell the user to attach files in that order.

### Seedance audio markup
When audio types must be distinguished in a Seedance prompt: `()` = music, `<>` = sound effects, `{}` = dialogue, `【】` = subtitles. Dialogue discipline: only the user's exact words are speakable — never invent a line from a described intention. Give each speaker a one-line voice description and close with an exclusivity line: *"The man says in a low, worn voice, {Stay down.} Only the man speaks."*

### Staged event script format
Structure multi-event prompts as **stages**: each stage carries exactly ONE primary change and ends in a written, observable **end state** ("End state: the first pursuer lies slumped against the wall"); the next stage opens by continuing from that state. Inside a stage, a reaction's visible **trigger is written BEFORE the reaction** ("seeing the first man fall, the second reaches for his holster") — a reaction without a trigger is where causality breaks. Never invent numeric time ranges to fill a duration; if events get dense, merge stages instead of subdividing. The final stage ends on a short **held state** (settled pose, released hands) to protect the cut point and stop the model inventing one more event.

### The Reverse-Director workflow (adapted from RealShot Director, Mode E)
To learn from a real reference video: extract its "Director DNA" across six systems — subject, scene, camera, temporal pattern, realism signature, AI-risk points — then rebuild it as a reusable prompt with replaceable `[variables]`. When fidelity conflicts, the priority order is: **camera behaviour > pacing > human behaviour > lighting response > framing imperfections**. This is URI's analysis protocol for reference footage (distinct from generation): analyse first, generate second.

### 2026-12-02 additions — Seedance 1.5 Pro native audio-video (paper + API docs)

*Sources: ByteDance Seed Team, "Seedance 1.5 pro: A Native Audio-Visual Joint Generation Foundation Model" (arXiv, Dec 15, 2025), read 2026-12-02; BytePlus ModelArk video-generation API docs via MyRouter/Cloudflare model pages (read 2026-12-02); BytePlus ModelArk product-update release notes (Oct 2026). These extend §12 — they do not replace it.*

- **Native joint audio-video is the model's design, not a post-process.** Seedance 1.5 Pro is a dual-branch diffusion transformer that generates synchronised audio and video in a single pass, with **millisecond-precision lip-sync across English, Mandarin, Japanese, Korean, Spanish, Portuguese, Indonesian and Chinese dialects** (paper, Dec 15, 2025). Practical consequence: on this model, dialogue and lip-sync are a *prompt* problem, not a dubbing problem — write the line, the speaker and the room in the same prompt and let the joint pass sync them, instead of generating silent video and adding a voice later. Fixed parameters: **24 fps only; duration 4–12 s; 480p/720p/1080p**.
- **Dialogue convention — a documented conflict, resolved by surface (policy §2).** The Seedance API/Dreamina documentation says: *place spoken content in **double quotes** for better audio generation*. The nigo-studio production workflow in §12 above uses `{}` to mark dialogue. Both are real conventions for different surfaces — **use double quotes on the Seedance API / Dreamina surface, `{}` in the nigo-studio production workflow, and never mix the two in one prompt** (mixed markup is untested and risks the model treating one of them as literal text).
- **Fixed-camera toggle.** The API exposes a `camera_fixed` flag: when true, the platform appends a fixed-camera instruction to the prompt (results not guaranteed). Use it for the locked-off shots in §13's draft-first workflow instead of writing "static camera" in prose and hoping.
- **Cost discipline: draft on the cheap tier.** The API's `flex` (offline) tier runs at **50% of the online-mode price** for latency-insensitive jobs, and BytePlus's Oct 2026 release notes add a **Draft Sample Mode** for Seedance 1.5 Pro — the platform-level version of §13's draft-first workflow. Draft in flex/sample mode, pay full price only for the approved take.

---

## §13 (2026-12-01) — I2V motion-prompt formula; frame-logically-complete rule; long-take timeline; sound perspective; draft-first workflow

*Sources: Media.io, "How to Make AI Video Look Real" (read 2026-12-01); Picsart, "Realistic AI video: how to make clips that look filmed" (Seedance 2.5 guide, read 2026-12-01). These extend §§2–3 (motion budget, one action per shot) and §11 (long-take rule) — they do not replace them.*

### The I2V motion-prompt formula — five slots, in this order
In image-to-video the frame already contains subject, wardrobe, composition and style, so the motion prompt describes only **what changes over time**: `[primary subject action] + [secondary environmental response] + [camera behavior] + [timing and intensity] + [details that remain stable]`. Example (Media.io's lifestyle portrait, paraphrased): she pauses by the window, looks down at the mug and smiles — steam rises irregularly and catches the light (environmental response) — locked eye-level camera with subtle handheld breathing, no zoom (camera) — preserve face, hands, clothing and kitchen geometry (what stays stable). The last slot is the load-bearing one: naming what must *not* change is what stops drift. Use timing language as phases, not adverbs: "she pauses, looks toward the window, then exhales as her shoulders relax" — not "she slowly relaxes".

### Frame-logically-complete rule — motion must be compatible with the visible information
Before animating a still, check the frame contains everything the motion needs: **if the character will walk, show feet and floor; if a hand will pick up a product, make both hand and product readable; if the camera will orbit, the model must invent the subject's hidden sides.** Begin with motion the visible information can support; do not ask for an orbit from a frame that hides the back of the subject. For a recurring person, define profile and full-body details in a character turnaround sheet *before* video generation (see anatomy.md's three-panel character sheet) — identity consistency is cheaper to lock in the still than to repair in motion.

### Long-take timeline — give a 30-second take a destination
§11's long-take rule says generate a continuous scene as one take. The failure mode of a long take is the opposite of a short clip's: **without a destination, a long take spends too much time on its opening beat.** Describe what happens first, what develops in the middle, and how the scene lands — a beginning, middle and end with a written end state (§12's staged-event format scales to this). A 30 s take with one beat is a 30 s still.

### Sound perspective — the mic hears what the camera sees
A distant subject must not sound recorded inches from a studio microphone. Match audio distance to shot scale: footsteps, cloth and room tone sit at the subject's distance from the camera, not at the viewer's. This extends §10.4 ("ask for the room"): the room is not enough — the *distance* inside the room must agree with the frame.

### Draft-first workflow (Seedance 2.5 on Picsart) — pay full resolution only for the take you keep
Preview the take in Draft Mode at 480p; when the result is close, change only one variable per attempt (light, camera move, or timing); send the approved draft to a 1080p render from the same prompt, references and seed, so the approved composition, motion and light carry over instead of being re-rolled. This is the platform-level version of prompt-discipline §8 (subtract-before-add) and quality-control §8 (3–5 variations, pick the best): draft cheap, decide, then pay for resolution once.
