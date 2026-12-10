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
| Veo 3.1 | The 5-part formula in §1 maps directly (cinematography / subject / action / context / style & ambience) | Native synchronous audio + phoneme-accurate lip-sync in one pass — strongest for talking-to-camera. Ingredients-to-Video (face + wardrobe + setting references) for character consistency. First/Last Frame for control. Scene Extension drifts — prefer short shots. **2026-12-02 (December re-verification, part 2):** Google Flow retires **Veo 3.1 Fast, Veo 3.1 Quality and Omni Flash 1.1 on Dec 5, 2026** — confirmed against Flow's help page via trackers that read it Nov 26–30, 2026 (Cirrela, Filmora, appfor.ai); this closes the Dec 1 open item. After Dec 5, Flow keeps **Veo 3.1 Lite only** (4/6/8 s, 720p, 10 Flow credits a clip). Veo 3.1 stays GA on Google Cloud (Gemini Enterprise Agent Platform, `veo-3.1-generate-001` / `veo-3.1-fast-generate-001`) until **at least May 4, 2027**; the Gemini API Veo 3.1 previews already shut down Oct 22, 2026. If a workflow still names Veo 3.1 in Flow or the Gemini API, re-point it to **Gemini Omni 1.2 Flash** (or Veo 3.1 Lite inside Flow). **2026-12-05 — first-hand confirmation, retirement now in effect:** read on Google Flow's own help page today — Veo 3.1 Fast, Veo 3.1 Quality and Omni Flash 1.1 are retired from Flow as of today, Dec 5, 2026; Flow now offers **Veo 3.1 Lite only** (720p, 4/6/8 s, no video-to-video editing, no extend) plus **Gemini Omni 1.2 Flash** (3–10 s without a Google AI subscription, 3–15 s with Plus/Pro/Ultra; 360p drafts at one-third the 720p credit cost; Extend and Upscale to 1080p — 4K on Ultra — with a subscription; custom voices). Veo 3.1 Lite costs 10 Flow credits per clip and Flow still gives 50 free credits a day (five Lite clips), per the Dec 3 read of Google's credits page. Full-quality Veo 3.1 after Dec 5 means Google Cloud at $0.40/s with audio ($3.20 an 8 s clip; retirement no earlier than May 4, 2027) — second-hand via Aliteq's Nov 18 read of Google's pricing pages. Veo 3.1 also stays available outside Flow on Higgsfield, Luma, Hailuo, Dreamina and Adobe Firefly (Higgsfield's Nov 23 post, via Aliteq — second-hand). This closes the Dec 4 open item: the exit is no longer tracker-verified, it is read on Google's own page on the day it took effect. |
| Runway Gen-4.5 / Aleph 2.0 | ONE camera verb max (two verbs = camera drift); state constraints positively | Silent — build audio/lip-sync in post. **Gen-4.5** (Dec 1, 2025): 2–10 s clips, 720p output, 5 aspect ratios, 12 credits/s ($0.12/s API), first frame only for I2V. **Aleph 2.0** (in-context editor, launched May 21, 2026): edits existing clips up to 30 s at 1080p, 28 credits/s, prompts up to 1,000 chars — use Aleph to change one thing in a real take instead of regenerating it (targeted-edit workflow, §11). Runway's own named weak spots for Gen-4.5: causality errors and object permanence. Act-Two performance capture; Director Mode camera language; reference/character consistency workflow. **2026-12-04 re-verification — closes the Dec 1 open item:** read on runway.com/pricing directly today — Gen-4.5 at **12 credits/s** confirmed in Runway's own FAQ; Standard 625 credits/mo = 52 s of Gen-4.5, Pro 2,250 = 187 s, Max 9,500 = 791 s; Free plan is 125 one-time credits on a limited model selection (no Gen-4.5); Max rolls unused credits 1 month and is the only tier with HDR / ProRes / image-sequence output; Standard and Pro credits reset each cycle. **Aleph 2.0** 28 credits/s with a **56-credit minimum** per edit; ProRes or PNG-sequence output adds 5 credits/s, 10-bit HDR adds 20/s (40/s above 4 MP) — HoneyVid, read of Runway's API pricing page Dec 3, 2026. Gen-4.5 help article: 2–10 s, 720p, 24/25 fps, aspect ratios 9:16–21:9 for image-to-video. Legacy Unlimited subscribers move to Max from Dec 1, 2026. Runway also hosts third-party models on the same credits (Kling 4.0, Seedance 2.5, Nano Banana Pro, Topaz AI Upscale). |
| Kling | Partially ignores negatives → ALL constraints positive in the main prompt | Strong for high-volume iteration; native dialogue/lip-sync |
| Luma | Cap duration; prompt `smooth slow motion` for fast action | Physically plausible motion/HDR, but temporal flicker in fast motion |
| Pika-class | Short, simple actions | Fast effects + lip-sync for social |
| Sora 2 — RETIRED 2026-12-01 (see §10) | Single-field: all constraints positive (`the face remains identical in every frame`); "cinematic" is over-interpreted → replace with explicit lens + light | **Full Sora 2 guidance in §10 (2026-11-30, official OpenAI guide):** `sora-2` 720p, `sora-2-pro` up to 1080p; duration 4–20 s (API parameter, not prose); Characters API — reusable character from a 2–4 s reference clip, max 2 per generation; extension uses the full clip as context, up to 6× = 120 s total; two 4 s clips stitched beat one 8 s clip; actions in beats/counts; dialogue in a separate labelled block (4 s = 1–2 short exchanges); palette anchors = 3–5 named colours; edit one thing at a time | **RETIRED 2026-12-01:** OpenAI discontinued the Sora web/app on Apr 26, 2026 and the Sora API on Sep 24, 2026, with no one-to-one replacement — do not start new Sora work. The §10 craft rules transfer to other models; the Sora-only parameters (Characters API, `seconds` parameter, 6× extension) do not. |
| Higgsfield Standard | Identity-locked character shots: upload one front-facing reference still; same reference every time, re-upload it when returning to a session; 3–4 variants per character beat | Strongest current option for multi-cut character work — face, skin tone and proportions hold across cuts within a session. Prompt structure: `[character] in [setting and lighting]. [action/expression]. [camera angle]. [mood]. Cinematic. [aspect ratio]` (8frame, tested workflow, 2026-11-30). **Do not mix** Higgsfield face shots with Kling clips of the "same" character — Kling has no such locking, so the face will differ; cut to over-shoulder, silhouette or action-blur angles instead. **Cinema Studio 4.0 (Aug 12, 2026):** camera body (35mm Film / 8mm Film / DV Camcorder / Modern), lens (incl. Anamorphic, Vintage Anamorphic), aperture (f/1.4 / f/4 / f/11), camera move and lighting are **settings, not prompt words** — select them instead of describing them; Genre, Era and Tempo settings shape look and pacing before generation; 50+ colour palettes; Emotion Wheel tags one of eight emotions (Hope, Anger, Joy, Trust, Fear, Surprise, Sadness, Disgust); Soul ID trains a reusable character from photos. **2026-12-07 — verified against Higgsfield's own blog (geo.higgsfield.ai, updated Nov 5, 2026; features checked against Higgsfield's Help Center Oct 24, 2026) — closes the Dec 3 second-hand flag:** the settings above are confirmed — Camera (Modern / 35mm Film / 8mm Film / DV Camcorder), Lens (Clean Sharp / Anamorphic / Vintage Anamorphic / Warm Vintage / Halation Vintage), Aperture (f/1.4 Wide Open / f/4 Moderate / f/11 Deep Focus), Lighting (Soft Cross / Overhead Fall / Contre-jour / Window / Practicals / Silhouette, or a manual build), Genre (Drama / Action / Epic / Comedy / Horror / Noir / General), Era (60s / 80s / 90s / 2000s / 2020s), Tempo (Single Shot / Calm / Dynamic / Chaotic / Auto), 50+ colour palettes, Emotion Wheel (eight emotions at three intensity levels on the @-character), 30+ camera-movement presets. **Soul ID** trains one identity from **20–80 photos** (3–5 minutes) and attaches with an @ mention; Soul Cast builds invented actors; Elements hold locations and props; Cinema Studio 4.0 accepts up to **50 references** per generation and caps clips at **30 s / 1080p**. Post-generation: Colorgrade panel (temperature, contrast, saturation, sharpness, Film Grain, highlights, exposure), Video Relight (change light direction, colour and intensity after the fact), speed ramps (Slow-mo, Bullet Time, Impact, Ramp Up) as generation settings, Edit Video for regional fixes in 4.0. Vendor's own stated limits: fast or erratic motion, crowds, complex hands, reflective surfaces and extreme style shifts still produce artifacts; Soul ID holds the face but small drift at extreme angles remains; the move still comes from the prompt, so vague wording still varies between runs. Vendor's own setup order: fix the look first (Genre → Era → Tempo → camera/lens/aperture → lighting → palette), then write only the scene and the move into the prompt, then attach Soul ID / Elements references. |
| Seedance | Specify the capture hardware and its artifacts explicitly; explicit exclusion lists work (`no tripod, no cinematic camera work, no text overlays`) | Strong for vertical 9:16 phone work, 4–15 s. **Seedance 2.5 (Jul 31, 2026) — verified 2026-12-03:** 4–30 s single pass with multi-shot storytelling inside one take, up to **50 references (30 images + 10 video + 10 audio)**, 1080p 10-bit, native synchronised audio at no extra cost; prompt in whole-second timestamp beats (see §12 + §14). Reference clips work best at 5–10 s. |
| Wan 3.0 | Document-to-video: feed the deck/PDF as the reference (one file, ≤100 MB, ≤50 pages, doc/xls/ppt/pdf/txt/key/pages/numbers/md); native audio on by default; smart duration (`-1`) lets the model pick the length from the prompt and media | 2–30 s single pass (default 5 s), 480/720/1080p at 30 fps, $0.05/$0.10/$0.20 per second; up to 20 reference files; first/last-frame control. Closed, API-only (Alibaba Cloud Model Studio, `wan3.0-video` / faster `wan3.0-video-prime`) — no open weights, no 4K. Alibaba's own caveat: audio texture and on-screen text accuracy are still improving. Text-to-video arena #1 (Artificial Analysis, Nov 2026 — second-hand). |
| MiniMax H3 (Hailuo 3.0) | 24 fps fixed — write motion for a 24 fps cadence. Omni-reference up to 12 files (9 images, 3 video, 3 audio) in one request; instruction-based editing (describe the change, don't regenerate); video-to-video motion transfer maps one clip's movement onto new subjects | Released Jul 31, 2026; 4–15 s in whole-second steps, up to 2K (1440p short edge), native stereo audio always on; Extend Video pushes a sequence to ~30 s. Open weights released Aug 3, 2026 (FL2VA/Ref2VA, community license — excludes US/EU/UK/SK unless separately approved). Image-to-video #1 on Artificial Analysis (Oct 2026, 768p). Lighter tiers: H3 Highspeed (768p), H3 Lite (480p/768p) for drafts and batches. |
| FLUX 3 Max | Keyframes-to-video: pin up to 10 images to **exact frames of a 24 fps timeline** — the keyframe-lock technique; audio is a switch, **off by default** — turn it on explicitly when the shot needs sound. No multi-asset reference pool: I2V takes one still image max | fal Research × Black Forest Labs, Oct 19, 2026; 5–20 s in 1 s steps, 720p native (upscale to 1080p), API-only via fal. Speed is the pitch: ~11 s render for a 10 s clip (vendor claim, "22× Seedance 2.5" — unmeasured). $0.17/s at 720p, $0.29 at 1080p (list; 50% launch promo ended Nov 22, 2026). Arena I2V Elo 1,139, tied #1 (preliminary, ~4,900 votes). **Not** FLUX 3 the image foundation — this is the separate video model. |
| HappyHorse 1.1 | Joint audio-video in a single pass — write the spoken lines **in the prompt** and the lip-sync is generated to match them; reference-to-video names subjects **character1…character9 in upload order** (1–9 images); multi-shot in one prompt by leading each segment with a timecode range (`00-05`, then `05-10`), each with its own action and framing | Alibaba, released Jun 23, 2026 (added 2026-12-10 — Artlist's model help page, read in full; arena standing via invideo, second-hand). 720p/1080p, **24 fps**, **3–15 s** per clip; dialogue, ambient sound, music and Foley produced natively alongside the visuals, phoneme-level lip-sync in **seven languages** (English, Mandarin, Cantonese, Japanese, Korean, German, French); T2V / I2V / R2V in one model; cleared for commercial use, served on fal.ai. Limits: **caps at 1080p, no native 4K**; clips top out at 15 s, longer sequences must be stitched; in I2V, lip-sync only activates when the source image shows a face; camera and lighting control is prompt-driven, less granular than tools with explicit camera controls. Route talking-head and dialogue shots here when Veo 3.1 / Seedance 2.5 are not available — it is the strongest joint-audio option outside those two. |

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

### 2026-12-03 additions — Gemini Omni 1.2 verified; Wan 3.0 / MiniMax H3 / FLUX 3 Max enter the table (December re-verification, part 3)

*Sources: llm-stats.com (Google pricing-page check, Nov 5, 2026); datastudios.org (official pricing page verified Nov 9, 2026); dev.to live API test (Nov 2026); DataCamp (Nov 2026); Alibaba Cloud Wan 3.0 blog + Model Studio guide via cinemadrop (Oct 11, 2026); MiniMax H3 model card/docs via brianpdean.com + morphic.com (Nov 2026); fal/Black Forest Labs via sceneos.io + clipversus.com (Oct–Nov 2026). These extend §11 — they do not replace it.*

- **Gemini Omni 1.2 Flash — the Dec 1 second-hand flag is now multi-source-verified.** Google's official pricing page, checked independently by four sources Nov 5–9, 2026, confirms: video output **$12.00 per 1M tokens** (down from $17.50 on 1.1), i.e. **~$0.07/s at 720p** (360p $0.023, 1080p $0.104, 4K $0.209 — all upscaled from 360p/720p); clips **3–15 s in 1 s steps**; first/last-frame generations 3–10 s; extension 3–10 s per turn, **30 s total on the Gemini API / 40 s on Google Cloud**; runs on the **Interactions API only**; **no free tier** — 0 RPM/RPD, so even a 3 s 360p draft (~$0.07) needs Paid Tier 1 billing (dev.to's live test hit 429 on the free tier); uploaded-audio references need Google Cloud allowlist approval and are unavailable in the public Gemini API; multi-speaker conditioning is new in 1.2. **Today, Dec 3, 2026, Gemini API calls to Omni 1.1 Flash auto-route to 1.2** — treat 1.1 as gone; the §11 bullet's "from Dec 3" is now live, not upcoming. The verification is multi-source, not first-hand (Google's own pages were not opened directly this pass) — the flag is upgraded, not removed.
- **Wan 3.0, MiniMax H3 and FLUX 3 Max join the §7 table** (rows added 2026-12-03): Wan 3.0's document-to-video input is the new input modality of the month — a deck or PDF is a legitimate reference, not just a prompt; MiniMax H3's instruction-based editing and motion transfer make it the edit-without-regeneration option at 2K; FLUX 3 Max's keyframes-to-video (10 images pinned to exact frames) is the keyframe-lock technique in its purest form, and its ~11 s render for a 10 s clip makes it the iteration-speed option — but it has no multi-asset reference pool, so it cannot carry a character lock the way Kling 4.0's Omni Reference or Seedance 2.5's 50-asset batch can. Route by the lock the shot needs, not by the headline spec.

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

### 2026-12-03 additions — Seedance 2.5 timestamp prompting; reference-clip length rule

*Sources: ByteDance's official Seedance 2.5 prompt guide via cinemadrop.com (checked Oct 4, 2026) and a2e.ai (ByteDance release notes); B.AI Seedance 2.5 docs (provider documentation); sceneos.io Seedance 2.5 guide (Dec 1, 2026). These extend §12 — they do not replace it.*

- **Timestamp prompting — pace in whole-second beats, not adverbs.** Split the clip into contiguous ranges (`0–4s: …`, `4–8s: …`, `8–12s: …`), roughly **2–3 seconds per beat**, one action and one camera move per beat. ByteDance's official guide accepts either "Shot N" or whole-second timestamps; the timestamp form is the one its launch examples use. Warning: prompts tuned for Seedance 2.0 — especially ones built on rapid one-second cuts — gave glitchy results on 2.5 in platform testing, and the two versions have noticeably different aesthetic preferences. Do not reuse a 2.0 prompt verbatim; re-time it into whole-second beats.
- **Reference clips: 5–10 seconds is the sweet spot.** ByteDance's own large-scale evaluation puts it plainly: a 2-second reference clip carries too little to identify a subject or motion, and a 30-second clip dilutes the features and adds noise. Keep video and audio reference clips at **5–10 s** each (hard limits: 2–30 s per clip, 30 s total across clips, ≤200 MB video / ≤15 MB audio). This is the reference-side version of the §3 motion budget: the reference must be long enough to identify, short enough to stay specific.
- **Task separation — reference, edit and extension are different jobs with different locked parameters.** ByteDance gives this its own section because mixing them up misplaces the prompt and costs control: *reference generation* builds from zero with `@image N` / `@video N` / `@audio N` cited in the prompt and no locked parameters; *editing* rewrites an existing cut (requires adaptive aspect ratio + automatic duration, reference videos 4–30 s); *extension* continues a story across generations. Name the task first, then write the prompt for that task — the staged-event format (§12) is for reference generation; an edit prompt describes only the change.
- **The 180-second mode is not an API feature.** ByteDance's launch headlines mention a 180-second mode, but it lives in the Dreamina app, not on the API route — API generations top out at 30 s. Do not brief 180 s for API work.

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

### Cast the face first — generate the portrait in a skin-texture image model, then drive the video off it
*2026-12-04 addition (invideo, "Make AI-Generated Video Look More Realistic", read in full 2026-12-04).* For close-ups, do not ask the video model to invent the face: generate the portrait first in an image model that holds skin texture — invideo's creative director names **Recraft V4** for pores, lines and stubble that read as a real face — then drive the video off that reference still. This is the face-side application of §2's lock-first rule: the still carries the texture, the video model only has to move it. It also answers the plastic-skin default named by invideo (Seedance 2.0 produces ultra-sharp, waxy skin unless the reference already holds the imperfections).

---

## §14 (2026-12-03) — Era lock + anachronism sweep; score separation; plan-first pipeline

*Source: NOLGIA, "How to make realistic AI videos" (read in full 2026-12-03; guide published Sep 27, 2026, updated Dec 2, 2026) — a tested end-to-end short (three Seedance 2.5 shots, 4/3/10 takes, GPT Image 2.6 character sheets). These extend §§2, 10.4 and 13 — they do not replace them.*

### The era lock — name the era in every prompt, then sweep every still and take for anachronisms
The model draws the present day unless told otherwise — and sometimes even when told. A period piece fails on one wrong object, not on the whole scene. The rule:
1. **Name the era in every prompt** — characters, locations, stills and video prompts alike ("late 1990s" in each, not just the first).
2. **Sweep every still and every take for things that did not exist yet** — phones, cars, signs, skylines. NOLGIA's own example: a late-1990s New York rooftop still kept **One World Trade Center (opened 2014)** on the skyline despite the prompt saying 1990s, and the generated rooftop shot inherited it — the anachronism survived into the final cut at 8 seconds in.
3. **Fix by naming what should be there instead, or keep the background soft and out of focus.** A named replacement ("1990s Twin Towers skyline" / "no modern towers") beats a negative ("no modern buildings"); a soft background beats an unchecked one. Check the era on the *character sheet* too — a modern haircut or logo on the sheet poisons every shot (see anatomy.md).
This generalises the archive-era line in `documentary-and-vlogging.md` ("era consistency is total") to all period work: the sweep is a QC step, not a prompt line — the prompt alone does not hold it.

### Score separation — dialogue + ambience only in the clip; the score is made separately
A generated clip's sound is **one track**: dialogue, ambience and any music baked together. A score baked into the clip cannot be turned down under the dialogue or cut on the beat later. So:
- Every shot prompt ends with **NO background music** and names the only sounds allowed: the ambience of the place and the dialogue.
- Make the score separately, written from the script and the look: genre + era (e.g. 1990s jazz-blues for a 1990s story), tempo and energy (fast, but never loud enough to compete with dialogue), named instruments (brushed drums, upright bass, electric piano, muted trumpet), mood, and what it must not be (no romance, no epic build-up, no solos; no vocals under dialogue).
- Lay it under the shots on its own timeline track, **duck under voice** so dialogue sits on top, fade out at the end. If the video needs no score at all, decide that explicitly — dialogue, ambience or performance carrying the scene is a valid choice.
This extends §10.4 ("ask for the room"): the room is the clip's sound; the score is a separate instrument, mixed in post.

### Plan-first pipeline — settle each stage before the next one can spend anything
Instead of asking a video model to invent the people, the place, the camera and the performance all at once, settle each first so the model only has to do the last part — make it move. The order: **script and vision → plan (ask for a plan, not a prompt) → character sheets → location stills → shot list → locked stills → video prompts → score → timeline edit**. Every stage feeds the next, and every later prompt gets shorter and more certain. The shot list answers the same questions per shot: what happens, where each character is, what each is doing/looking at/saying, what the audience should see, where the camera is, what faces and hands are doing, what happens just before and just after. When a shot keeps missing its framing or its place, add a locked still first — it is cheaper to fix a picture than a video (see quality-control.md §9 for the take-budget rule that prices this).

---

## §14 (2026-12-05) — Consequences, not verbs; real references; real performances

*Sources: elabsai, "Three Steps to Realism, and the One That Actually Matters" (Dec 2, 2026, updated Dec 4 — read in full 2026-12-05, with rendered LTX 2.5 proof); Curious Refuge / Artlist Academy five techniques via Bottlerocket Content (Dec 3, 2026 — read in full 2026-12-05); Google Cloud Blog, "Ultimate prompting guide for Nano Banana" (Mar 6, 2026 — read in full 2026-12-05). These extend §2 (lock first), §13 (I2V formula, frame-complete rule, cast the face first) and movement §11 (physics hints fail) — they do not replace them.*

### Two-state character sheet — one sheet, two conditions
A flashback (or any before/after) needs the same person in two conditions on **one sheet**: left half intact (clean face, unmarked skin, ordinary clothes), right half wounded (scrape and dried blood on the cheek, split lip, soot, torn sleeve). Same face, same bone structure, same hair — **only the damage changes**. The past is then shot in the same place before the damage (same aisle, same tiles, unpolluted light, the dog intact, the ball new), so the cut between present and past is a **costume and damage change, not a recasting**. This is the before/after variant of the five-panel character sheet (image-generation §7, GPT Image 2.6 row): fix the sheet, not the shot.

### Start the video from a real stock still
A text-only prompt produces footage that looks overly perfect or staged. Build the starting frame from a **still of real stock footage** instead: the real frame supplies the colour grading, lens behaviour and grain, while character and composition are handled separately — and it measurably reduces the waxy, over-contrasted skin the model defaults to. Save the reference still and its palette as a reusable style kit so the look holds across generations. This is §2's lock-first rule with a real-world lock: the reality in the frame is photographed, not prompted.

### Grayboxing with a video reference — lock the motion, not just the frame
When a text prompt cannot orient the subject or reveal what the camera should reveal (an orbiting camera around a character facing a distant creature, for example), lock the motion with a **video reference**: combine three references — a character sheet from several angles, a starting-frame screenshot, and a stock reference video — and call each by role (Artlist's `@` tags). Draft at lower resolution in 10-second clips to save credits, then render the approved take at 1080p. Motion reference is the moving equivalent of the §2 still lock: the model copies a real movement instead of inventing one.

### Borrow a real performance — black-video audio transfer
Text-prompted dialogue sounds flat and misses emotions like excitement. Record a **real performance** — your own voice, or a live actor — and use it as the reference: for audio, export the recording as **black video with the sound baked in**, and the model transfers the vocal inflection and acting onto the generated character. The voice carries the performance; the model only has to wear it. (For talking ads, the voice-first workflow in speech-and-lipsync.md §10 is the same principle, formalised.)

### Nano Banana → Veo keyframes — the cross-model pipeline
Google's own recommended pairing: create the **keyframes with Nano Banana** (image model — precise control, reference images, text rendering), then use **Veo to generate the video between them**. The still carries the composition, character lock and grade; the video model only has to interpolate the motion. Use this whenever a shot's framing matters more than its motion — it is §2's lock-first rule executed across two models.

### Finish with real captured grain, not synthetic grain
Quality-control §10 already prescribes 35mm grain at 20–40% opacity in the post pass. Prefer **real captured film grain** (from a stock library or an editing plugin) over a generated grain overlay: the last few percent of realism in the finish shows on larger displays, and captured grain has the irregular clumping synthetic grain lacks. Apply it as an overlay across the project at adjusted opacity, after the light grade.

### Honest limit — the baked-text rule is hardest on supermarket sets
elabsai's rendered proof (LTX 2.5, 768×1024, 65 frames, 24 fps, 8 steps, seed 39393) carries an honest regression: the tins in the supermarket aisle kept insisting on labels. A supermarket is the hardest set for the no-baked-text rule; plain unlabelled cans reduced it but did not remove it — and that is a **compositing fix, not a prompt fix**. When a set is full of labelled products, plan to composite or relabel in post; do not burn generations on a prompt the model cannot obey.

---

## §15 (2026-12-06) — The Shot Card v2: one card, reordered per model; reference-role binding; six words to cut

*Sources: Kling, "Kling 4.0 User Guide" (Nov 4, 2026 — read directly 2026-12-06); ClipNovia, "AI Video Prompt Template 2026: Timestamped Shot Card" (updated Nov 20, 2026 — read in full 2026-12-06), which maps the official guides for Kling 4.0, Seedance 2.5 (BytePlus, updated Nov 19, 2026 — the BytePlus page itself is JavaScript-gated, so its content is via ClipNovia's reading and is flagged second-hand below), Veo 3.1 (Google Cloud guide, Oct 15, 2025) and Seedance 2.0; NOLGIA, "How to make realistic AI videos" (read in full 2026-12-03, re-checked 2026-12-06) for the camera-move precision rule. These extend §§1, 6, 12 and 13 (five-part formula, one camera move per shot, timestamp beats, I2V formula) — they do not replace them.*

The newest models (Kling 4.0, Seedance 2.5) converged on the same prompt skeleton: **references first, scene set once, action as timed beats, audio last**. Write the shot once as a fixed-field card, then change only the order and the time format when you switch models — not the idea.

```
SHOT CARD v2
MODEL: [Veo 3.1 / Kling 3.0 / Kling 4.0 / Seedance 2.0 / Seedance 2.5]
LENGTH: [seconds; start with the shortest length the model allows]
REFERENCES: [@Image1 = the barista; keep face, hair, green apron]
  [@Video1 = camera move only; do not use its background]
  (leave empty for text-only prompts)
SUBJECT: [one fixed label, e.g. "the barista, 30s, green apron"]
SETTING: [place, time of day, light source, surfaces you can see]
LOOK: [palette, lens, texture; no mood words]
CAMERA: [shot size + one named move + height or speed + what it ends on]
BEATS: 0-3 s: [one visible action]
  3-6 s: [next action or camera change]
  6-8 s: [closing shot]
AUDIO: [dialogue in "double quotes", sounds tied to actions, ambience]
EXCLUDE: [only what the model adds unasked: no subtitles, no background music]
```

- **Two filling rules.** Every field must hold something a camera or microphone could capture; a field that only holds a mood is empty. Every beat gets **one action that fits its slot** — BytePlus warns (via ClipNovia) that if a time range holds too little, "the model may improvise more freely," and if it holds too much, the result "may contain excessive cuts or omit parts of the plot."
- **The reorder rule, per model.** Keep the card; change only the order of the lines and the time format:
  | Model | Order to paste | Time format |
  |---|---|---|
  | Kling 4.0 | REFERENCES → SETTING + LOOK + CAMERA as one "Overall settings" line → BEATS → AUDIO → EXCLUDE | Second ranges: "0–X s", "X–Y s", "Y s–end"; 3–30 s |
  | Seedance 2.5 | REFERENCES by upload order → one sentence of SUBJECT + SETTING + event + LOOK + CAMERA → BEATS → constants (camera position, light, sound) → EXCLUDE | Whole seconds, no gaps; up to 30 s |
  | Seedance 2.0 | SUBJECT and ACTION first | **No timestamps** — "only responds to shot numbers": "Shot 1 … cut to Shot 2 …" |
  | Veo 3.1 | CAMERA first (Google calls cinematography "the most powerful tool for conveying tone and emotion"), then SUBJECT, ACTION, SETTING, LOOK, then AUDIO with "SFX:" and quoted dialogue | `[00:00-00:02]` segments; 8 s max per clip, one card per clip |
  | Kling 3.0 | SUBJECT and SETTING first, then Custom Multi-Shot "Shot 1", "Shot 2" labels, each beat with its own framing and motion | Time points ("At the 4th second") |
  ClipNovia is explicit that **no controlled test of prompt order has been published** — this is what each maker's guide recommends, not a measured ranking. Re-check the current guide for the model you use.
- **Reference-role binding — the load-bearing line.** Kling's guide, read directly: give every asset its role in the prompt text — *"@Image1 defines the scene. Preserve its spatial layout, furnishings, and lighting"* / *"@Image2 defines the female protagonist. Preserve her facial features, hairstyle, and clothing."* If you provide only asset IDs without roles, "the model will infer their intended use, making the results less predictable." When several assets supply different information, state each asset's scope and explicitly exclude what must **not** carry over. Two traps: do not rely on a name written inside a reference image — bind each image to its role in the prompt text (BytePlus, via ClipNovia); and bind image and voice in one line when a character speaks — *"Image 1 depicts the protagonist John and uses the voice timbre from Audio 1."* To keep one face across a whole Short, store those bindings once in an identity block and paste it into REFERENCES on every card.
- **Negatives — Kling's rule, first-hand.** *"Use descriptive language and minimize abstract terms and negative instructions… Negative prompts can increase the likelihood of errors."* Only two negatives are truly necessary: **no subtitles** and **no background music** — the model may add both by default. For Veo, Google's guide recommends the positive form instead: describe the empty street rather than writing "no cars."
- **Six words to cut from every card:** beautiful, cinematic, epic, stunning, premium, high quality. Kling's own replacement table: *"Premium look"* → *"Side backlighting outlines the object's edges, the background is blurred, and fine matte grain is visible on the surface."* Replace each word with something visible: a light source and its direction, a surface, a lens, a named camera move. (This is the card-level application of prompt-discipline's restraint and numbers-to-beats rules.)
- **The 3-take check (before committing a whole video).** Pick the cheapest model that suits the shot. Run the same card twice at the shortest length: once with BEATS as timestamps, once as plain sentences in order — three takes each. Count how many takes put each action where you asked. If both land equally, keep the simpler version and spend the effort on the fields. Skip the test on Seedance 2.0 (timestamps are ignored there).
- **Camera-move precision — say which way, and how far (NOLGIA).** §6 already says one move per shot; the precision rule is: describe the move from start to end with direction *and* distance — the rooftop pan in NOLGIA's short is written as the shortest turn toward him, at the same height, with no tilt, orbit or push-in. The more exactly you describe the move, the less the model invents. And: pick a standard move **or** write one — not both.
- **Kling 4.0 — first-hand confirmation (read on Kling's own guide, 2026-12-06).** The guide confirms the Dec 3 correction still holds: **10-bit HDR output and video extension to 2 minutes are both still marked "coming soon," not live** — do not brief HDR delivery or 2-minute extensions on Kling 4.0 yet. Confirmed live: Omni Reference up to **15 assets** (10 images, 5 videos totalling ≤30 s, 7 elements incl. 3 video elements, 3 voice profiles), up to **10 keyframes**, **3–30 s** in 1-second steps, 720p/1080p/4K, 21:9, stereo audio, prompts up to **8,000 tokens**, targeted edits (expression, body movement, camera position/move, background, style) that keep the rest of the shot stable. The two entry points (Omni Reference vs Keyframes) **cannot be combined in one generation task** — pick one per shot.

## §16 (2026-12-07) — The production loop: diagnose the layer, lock the look, bake off the engine, debug by the numbers

*Sources: Orelon, "Photorealistic AI Video: A Practical Workflow Guide" and "Photorealistic AI Video: A Cinematic Workflow Guide" (both published Dec 3, 2026, read in full 2026-12-07). These extend §§1, 6, 12–14 and quality-control §§8–10 — they do not replace them.*

- **Diagnose the layer before you rewrite the prompt.** Realism fails in four layers, each with its own fix: **optical** (lens behaviour — depth-of-field falloff, edge softness, chromatic fringing, flare shape, vignetting, highlight bloom; generated clips are sharp everywhere, which no real lens is at a wide aperture); **material** (surface response — light scattering under skin, a specular streak on brushed aluminium, cotton absorbing rather than reflecting; plastic skin and uniformly glossy surfaces are the commonest giveaways); **motion** (physics and timing — mass, contact, secondary motion in fabric and hair, the micro-pause before a heavy object settles; most uncanny clips fail here, not in texture); **atmospheric** (the space between subject and lens — haze, dust, humidity, the faint tint of a room, small sensor imperfections; a perfectly clean frame reads as computer-generated even when every object is correct). When a clip feels off, name the layer first — changing words when the problem is shutter timing wastes an afternoon. Two myths to drop: higher resolution does not buy realism (a 4K clip with plastic skin looks worse than a 1080p clip with believable pores), and frame rate is not a realism dial.
- **The frame-rate rule — 24 fps with motion blur reads as cinema; 60 fps with crisp edges reads as a render.** Real footage at 24 fps is normally shot with a 180° shutter (~1/48 s), which smears a waving hand a specific amount. Generated clips frequently render motion too crisply, which the eye reads as video-game smoothness. If motion looks too crisp, do not rewrite the prompt — add a hint of blur and grain in post (see quality-control §10/§11). §6's shutter-consistency rule is the prompt-side half of this; the frame-rate rule is the diagnosis.
- **Aperture and light level are one decision, not two.** A bright interior at f/8 keeps everything sharp; a candlelit room at f/1.4 blurs the background heavily. Generators often produce a uniform mid-focus that matches neither — specify both together (aperture + light level) rather than either alone.
- **One focal length per scene.** 24mm wide feels documentary and shows environment; 50mm reads neutral and human; 85mm compresses faces and isolates subjects. Mixing focal lengths inside one scene without motivation is one of the fastest ways to look artificial — viewers read consistent perspective as a real camera package. (Pairs with §11's keyframe/reference lock: the lens family is part of the lock.)
- **Reference set per scene — 3–5 images, one job each, then a still before any motion.** Collect one reference for lighting, one for colour palette, one for wardrobe or material, one for framing. Generate a still frame before committing to motion: stills are fast, easy to iterate, and reveal whether the lighting logic actually works. Almost every "the video looks fake" problem is visible in a single still — you just skipped the step that would have shown it. (Extends §13's cast-the-face-first and §14's lock-stills-first: the reference set is the scene-level version.)
- **Choose the generation mode by what the shot must not change.** Text-to-video when the shot is about an idea (establishing landscape, abstract texture, stylised transition where exact continuity does not matter). Image-to-video when the shot is about a specific look (a character already designed, a product with a fixed label, a set built in stills). First-frame + last-frame pinning when the shot's ending matters — a door opening, a product rotating to a label, a hand placing an object: the model interpolates between two known states instead of inventing a path, which sharply reduces warping and identity drift. The rule: if you would be annoyed by a small change to the subject, drive the shot with a reference image rather than a description. (Extends §11's keyframe locking and the prompt-discipline input-strength hierarchy.)
- **Exclusions: five items maximum.** State what you do not want (no lens flare, no slow motion, no skin smoothing, no floating camera, no text overlays) — but keep the list short and concrete. Past five, the exclusion list starts fighting the positive description and the frame goes generic. (Pairs with §15's Kling negatives rule: on Kling, keep it to the two the model adds unasked.)
- **The shot bible and the continuity sheet.** A shot bible holds the character sheet (front, three-quarter, profile, neutral light), wardrobe and prop lists, a fixed lens family, and a single grade. Generate each new shot from the closest existing reference frame rather than from text alone, and lock seeds where the tool allows. Descriptions drift; images do not. A continuity sheet lists time of day, light direction, colour temperature, weather, and lens for every shot — five minutes to write, hours of regeneration saved. Track the sun: if shot one has light from the left, shot two cannot have it from the right without a visible reason. Accept small differences: real films have them too, and a slightly different jawline is less distracting than a different jacket.
- **The engine bake-off — two hours, three shots, judged at full speed.** Before committing to an engine, run the same three shots in each candidate: a face (close-up, dialogue-free expression first — if the eyes drift, the engine is wrong for that shot regardless of how good its landscapes looked), a hand interacting with an object, and a moving camera through a space. Judge at full speed, not on stills. Budget by time per usable second, not peak quality: an engine that produces a usable take in three attempts beats one that needs fifteen. A sensible setup is one primary engine for hero shots and one fast secondary for coverage and tests. Duration and motion complexity multiply: a single subject turning slowly is workable at six seconds; two subjects, a camera move and a costume change in the same six seconds is not — shorten the shot, give the action a physical cause, simplify the camera. Static framing plus one moving element is the most reliable combination.
- **Export wider than the final framing.** Export slightly wider than your delivery frame so you have room to stabilise, reframe, or punch in when a corner of the frame misbehaves. A load-bearing shot gets alternates: plan 3–5 attempts per shot and keep two alternates for the two riskiest ones; cut on motion to hide the weakest half-second behind a cutaway (see quality-control §11).

---

## §17 (2026-12-10) — Slow motion in post; export-frame chaining; the default generation length

*Sources: Flova, "How to Create Realistic AI Videos: The Complete 2026 Workflow" (published Dec 9, 2026, read in full 2026-12-10); therankmasters, "How to Create Realistic AI Videos? (2026)" (updated Dec 2026, read in full 2026-12-10). These extend §§13, 16 and quality-control §§8–11 — they do not replace them.*

- **Slow motion goes in post, not in the prompt.** AI models rarely produce the clean cadence true slow motion needs — the frame spacing goes irregular and the motion blur is wrong. Generate the action at normal speed from a clean base, then slow it in the edit. Do not spend prompt words asking for slow motion; ask for the action, and retime it yourself. (therankmasters. Pairs with §16's frame-rate rule: the 24 fps / 180°-shutter cadence is what you conform to in post, not something the model invents mid-generation.)
- **Chain shots with exported frames — the approved clip is the next shot's start frame.** When a clip lands, export its best frame and use it as the start frame (or regeneration reference) for the next shot. The exported frame carries the approved face, wardrobe, grade and lighting forward exactly, which is stronger than re-describing them in text — and when a face reads well in an opening frame, reusing that frame as the regeneration reference gives the model a fixed identity to defend across the take. (Flova's Export Frame workflow; therankmasters' regenerate-and-select loop. Extends §16's "generate from the closest existing reference frame" — the closest frame is now the one your own approved clip just produced, not a generated still.)
- **The default generation length is 3–8 seconds — the long take is the exception, not the default.** On models without a keyframe/reference lock, keep each generation to 3–8 s: inside that window the model holds identity, texture and geometry; past it, drift compounds. **Conflict, resolved by context (policy §2):** §11's long-take rule says a continuous scene should be one 30 s take on Kling 4.0 / Seedance 2.5 — that rule applies only on those models, where keyframes + reference locks hold the shot together. On every other model, and on any shot without a lock, the 3–8 s window is the rule and the sequence is built in the edit. A 12 s shot that needs to be one take is four 3 s generations cut between framings (wide, medium, close, detail), not one 12 s generation. (therankmasters; Flova's "stability is hardest in longer clips".)
- **Review in this order: identity first, then hands, then motion, then flicker.** A shot-review order that matches where the eye goes: compare face, hair and clothing against the source picture first; then hands in motion (especially touching an object); then whether the movement has weight; then flicker and texture shimmer on flat areas (walls, skies, skin). A clip that fails identity is a failed clip whatever else it got right — do not spend review time on its motion. (Flova's artifact table. Pairs with quality-control §11's ordered checklist, which runs the same order inside a single clip.)
