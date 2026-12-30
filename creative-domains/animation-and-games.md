# Animation and Games

Purpose: animation that holds one style with conviction instead of drifting toward photorealism, and game content that behaves like a played, simulated world — weight, collision, imperfect players — instead of a flawless render.

Depends on: `../core/realism-principles.md`, `video-generation.md` (shot formula, motion budget), `../human-realism/movement.md`, `../materials/physical-properties.md`, `../environments/` (world construction), `../core/quality-control.md`.

---

## PART A — ANIMATION

### A1. Chase style consistency, not photorealism

The failure mode is drift: shots sliding between illustration, 3D render and near-live-action. Realism here = the world obeying its own style rules in every frame. Route illustrated work to illustration-sympathetic models, not portrait/skin-realism models.

### A2. The 3-layer style lock (repeat on EVERY prompt, every shot)

1. **Style anchor in concrete texture words** — `hand-painted brushstroke texture, cel-shaded`, `clay stop-motion texture, visible fingerprints in the clay`, `flat vector shapes, grain overlay, limited palette`. Never `Pixar-style` / `anime-style` alone: name textures, shading model and palette behaviour.
2. **Explicit negative block** banning drift — for illustrated work: ban live-action/photorealism (`photorealistic, live action, skin pores, cinematic lens`). For realistic 3D: ban the reverse (`cartoon, cel-shaded, flat colours`).
3. **Style-reference frames loaded once** — 20–30 reference frames for a short (full productions use up to 64). Same reference set for every shot of the project; never re-roll references mid-project.

### A3. Character discipline

- One **hero character** with a **character sheet**: front/side/back views, expression set, palette swatches, signature props. Every generation references the sheet.
- Supporting characters get a one-page mini-sheet (silhouette + palette + one signature item) — silhouette alone must distinguish them.
- Ship **6–10 short consistent shots** rather than fewer long ones; consistency failures scale with shot length, same as live-action video (`video-generation.md` §3).

### A4. Motion: easing is the realism

- **Ease-out entrances, ease-in exits** — nothing starts or stops at full speed.
- **Spring overshoot** for UI elements, objects and squash-and-stretch beats: pass the target, settle back.
- **2–4 frame offsets** between elements (follow-through): body moves, then coat, then hair, then props — never everything on the same frame.
- **Never linear/constant speed** — constant velocity is the single clearest "cheap AI animation" tell.
- Weight still applies in stylised worlds: anticipation before a jump, compression on landing, secondary motion lagging the primary mass (see `../human-realism/movement.md`).

### A5. Animation tells to kill

Style drift between shots · close-ups that are just zoomed wide shots · line/colour variance in 2D · generic "3D look" with no lighting/colour control · procedural 3D of complex real objects where stylised 2D would be cleaner · motion at constant speed · every element moving in sync.

---


### A6. 2026-12-20 additions — Code-rendered animation is directed, not prompted (GPT-6.3 Astra workflow)

*Source: wluha (@cryptowluha), "GPT-6.3 Astra Video: The Full Guide" (Dec 13, 2026, read in full 2026-12-20), synthesising published maker workflows (incl. OpenAI's Dominik Kundel launch-film account) and OpenAI's Astra prompting page as reported there. OpenAI's own page was not fetched directly this pass — flagged. This extends Part A: a new production route, not a replacement for generator prompting.*

- **Route first: code-rendered ≠ generated.** Astra-class agents do not generate video; they write code (Python for 2D, Blender for 3D), render it, and can watch/hear the result. Every object is built, so "move the lamp left" is a real edit, not a re-roll. Choose this route when the shot must stay editable and physically consistent (product, architecture, explainers, exact motion); choose a video generator when photographic performance matters more than editability.
- **The five-message director loop.** (1) Ask for ideas/demos first, comment, then say "go make it" — the launch film started from 14 ideas in 18 minutes; skipping this gets the first, generic idea. (2) Get an ugly full cut fast (theirs: 52 s with sound) before polishing any shot. (3) Show, don't describe movement: give a reference clip and ask it to take the movement apart; a paragraph describing cursor/hand motion still lands wrong. (4) Send notes while it works and give an explicit deadline — the model plans effort around the time budget (minutes = draft behaviour, hours = unprompted detail). (5) Make it watch its own film: frame-perfect stills hid hands animated at 24 fps inside a 60 fps video; only playback review caught it.
- **Describe movement as physics, not destination.** "A robot walks to the lamp" is a picture; "it shifts its weight, steps, and the foot stays where it landed" is animation. Ask for between-frame checks (planted foot stays planted until the next step), real physics and anatomy, and name tools (Blender/WebGL) only as examples so the model picks. This is Part A §A4 easing discipline applied to an agent that can actually enforce it in code.
- **Real-or-fake judge loop (with a deadline).** For photoreal renders: split the film into parts, give each to a subagent judge asked "real footage or fake, and why?", fix the named tells, repeat until judges say real. Always cap it with a deadline — the loop otherwise runs indefinitely. For stylised work change the question to "designed or AI-made?". Judge verdicts are a QC aid, not proof of realism (see validation framework).
- **Budget honestly.** Reported first rough cut: ~30M tokens (~40M with research). Save by choosing the idea in text before rendering, drafting small/short, rendering full quality once, and checking low-quality before a long 4K render (one reported split: ~4 h scene build, >10 h 4K frame rendering). Persistent/long runs warn they consume more plan limits — treat deadline + budget as one decision.

### A7. 2026-12-27 additions — Verify before you render: the film as a deterministic function of time (Bloodshot)

*Added 2026-12-27 (daily update v1.6.13). Sources read in full: anomalyco/bloodshot README (primary; created Dec 25, 2026, MIT, v0.1.0 targeting Blood 0.0.23) and Fervor Creative AI briefing (Dec 26, 2026) with its worked stills-approval workflow. Not run by URI — flagged. Extends §A6's director loop and §B14's element-separated code scenes: A6 says make the agent watch its film; this is the cheap mechanical check that runs before any watching.*

Bloodshot writes the whole film — 3D modelling, path tracing, simulation, 2D motion, compositing, editing, sound mixing — as one codebase compiling to a single ~5 MB native binary. The transferable principle is not the tool, it is the shape: **every frame renders independently and deterministically from its timestamp**, so any frame can be previewed, verified or split across machines in any order and returns the same pixels and audio. That makes three QC moves possible that prompt-first generation cannot offer:

- **Verify all frames on CPU before spending GPU.** `verify` checks every frame in milliseconds for clipping, overlaps and audio pops before rendering. General rule for any code-render route: enumerate the mechanical defects (text clipping, layer overlap, audio pop, off-frame subject) as a pre-render check over *all* frames, not a spot-check of stills — the expensive failure is finding at minute ninety that the logo clipped at frame 40.
- **Approve stills at the beats, A/B one typed parameter at a time.** Pull stills at the frames that matter (contact frame ±1, beat frames), adjust look via typed parameters without recompiling (`--set glaze=0.4`, `--set key_width=4.8`), compare variants against the original by shadow/look, recheck at delivery size, and render the full film only once the stills read. One parameter per comparison — the stills equivalent of §B14's edit-one-element rule.
- **Picture and sound on one beat grid.** The same beat value triggers the lamp fade (64 ms ramp) and the click; sound is keyed to the same clock as picture, not laid against it afterwards. Brief code-rendered work with a single beat/time grid that both tracks read from, and QC sync by construction rather than by ear.
- **Access honesty:** v0.1.0, no backward compatibility promised before 1.0, pinned to one Blood release (0.0.23); hardware path tracing is Apple Silicon (MetalRT), Linux is CPU/WGSL, Windows experimental; shipped example films are 2 s and 2.5 s starters. Treat as a workflow pattern to copy into Blender/code pipelines now, not a production engine yet — same rule as §B14's Voyager-only GPT-Ada.


### A8. 2026-12-28 additions — The checker argues back: measure the export, then look (Awesome Video Skills)

*Added 2026-12-28 (daily update v1.6.14). Source read in full: Faceless AI Guide desk discussion (checked Dec 28, 2026) of awesome-video-skills/awesome-video-skills (created Dec 26, 2026, MIT, one maintainer, 12 stars at check) — desk report, not installed/run by URI, flagged. Extends §A7 verify-before-render (Bloodshot, 3D/code film) to 2D motion-graphics/explainer film: A7 verifies geometry; this verifies legibility.*

- **Decide before drawing:** write the one sentence the video must say, choose the visual world from the subject, and list the clichés banned for this piece (the project's own list names purple gradients) — before any frame exists. The cliché list is a deliverable, not a vibe.
- **Voice sets timing, picture marks sound:** narration first; scene lengths come from measured speech (line starts/ends measured, word times estimated for captions), never from round-number scene durations. Each visual landing leaves a timeline mark; music/effects are built from those marks, ducked under voice, mixed to −14 LUFS.
- **Two-stage gate — measure, then look:** a checker (`check.mjs` in the source project) measures the finished frames before export: text too small (documented failure: 26px vs 28px minimum), colliding words (overlap flagged at a timestamp, e.g. 0:01.0), unreadable contrast (3.0:1 vs 4.5:1 requirement), caption lines that leave before they can be read, frozen moments, bad loudness. Then a human/agent reads a contact sheet of key frames for what numbers cannot see (composition, beat placement). A clean script guarantees nothing — measure the export, not the intention; and a passing number does not replace eyes.
- **Determinism economics:** film = one web page whose picture depends only on time (seekable timeline, headless Chromium photographs frame by frame, FFmpeg assembles). A wrong word is a text edit + identical re-render, not a credit re-roll that drifts three approved scenes. Budget render like credits: maintainer's figure ≈6 min for the 32 s launch film at 60fps + motion blur (~11 s render per finished second) — draft first, final once, log your own minutes-per-second.
- **Route by what the picture is:** words/diagrams/interfaces/timing → code-render with checker; photoreal people/places → video model, then edit those clips in the code timeline. The launch example used an invented app + public-domain photos and took several review rounds — it proves process, not one-prompt fidelity to a real interface.
- **Honesty:** two-day-old, single-maintainer, Windows untested, English-best voices, checker can measure sound but not hear it (listen once, eyes off timeline, every time). Steal the method today; test the tool on one already-published 30 s segment against known ground truth before migrating a series.

---

## PART B — GAMES AND GAMEPLAY

### B1. HUD / UI consistency

- HUD layout, fonts, iconography and colour language are **locked for the whole piece** — a health bar that changes design between shots breaks the world instantly.
- **UI text is rendered by the engine or composited in post — never generated in-image.** Generated HUD text morphs and garbles; it is the fastest gameplay tell.
- HUD state must obey game logic: ammo decreases when firing, minimap position matches the world, damage indicators come from the direction of the threat.

### B2. Camera: controller-plausible, not cinematic

A gameplay camera is driven by a player through a controller/mouse model:

- **Lag** — the camera follows slightly behind the input, it does not anticipate.
- **Overshoot** — fast turns pass the target and correct back.
- **Dead-zone** — small inputs produce no camera movement at all.
- Idle sway and micro-corrections when "standing still"; menu pauses where nothing moves but the world breathes.

Kill: flawless speedrun camera, perfectly centred tracking, cinematic dolly moves in "gameplay" footage.

### B3. Motion and rendering consistency

- **Motion blur consistent with the stated frame rate** — 30/60/120 fps footage each has a characteristic blur and judder; mixing them reads wrong.
- Frame-rate behaviour is part of the look: drops under load in busy scenes are authentic for captured footage; stream/capture compression artifacts apply if the piece is presented as recorded/streamed gameplay.
- Animation cycles obey the game's own rig: foot planting, no sliding, transitions between states (idle → walk → run) with blends, not pops.

### B4. Imperfect player behaviour (the player is a human)

- Missed inputs and corrected aim; overshooting a doorway and turning back.
- Idle moments: looking around, checking the map/menu, adjusting position.
- Suboptimal routes, hesitation before hard jumps, looting pauses.
- A perfect-input playthrough reads as a trailer render, not gameplay.

### B5. NPC behaviour

- NPCs follow routines and affordances: they walk paths, avoid obstacles, react to the player with gaze/head turns at plausible ranges, and idle with small varied actions — never statues that only animate when touched, never synchronised crowds.
- Crowd members vary in speed, spacing and attention; group behaviour emerges from individuals, not from a copied unit moving as one.
- Reactions are proportional and delayed like a person's: notice → orient → respond, with the 2–4 frame (or greater) offsets of Part A.

### B6. Physics: weight and collision consequence

- Objects have mass: falls accelerate, landings compress and displace (dust, water, debris), collisions stop or deflect motion — nothing passes through anything.
- Ragdolls and debris settle; they do not float, jitter forever or freeze mid-pose.
- Environmental storytelling carries the world's history (see `../environments/`): wear where traffic flows, damage where battles happened, clutter where people live — a pristine game world reads as a diorama.

### B7. Game tells to kill

Morphing HUD text · flawless camera · physics without weight or collision consequence · identical repeated NPCs in one frame · environment geometry changing between shots · UI that ignores game state.

---

### B8. 2026-11-30 additions — AI game-trailer routing, HUD authenticity, the gameplay gap

*Source: 8frame, "How to Make a Gaming Trailer with AI" (tested workflow, real indie Kickstarter trailer built for $32.15), and Flockbay, "AI Game Trailer Maker" (citing Valve Steamworks trailer guidance), both read 2026-11-30. These are tested practitioner findings — they strengthen the games module, which the research log flagged as thinly sourced. Note: they concern AI-generated trailers/cinematics, not real engine capture.*

- **Route models by shot type (tested):** Higgsfield Standard for identity-locked character moments and hero shots · Veo 3.1 for cinematic environment sequences, choreographed action and atmospheric wides (best spatial depth and slow camera pushes; Kling adds visible micro-jitter at slow speeds) · Kling v3 for fast motion, combat sequences and high-volume iteration (6–8 variants to find one clean cut; ~55–65 s per clip). By genre: action/hack-and-slash = Higgsfield + Veo + Kling; strategy (no character) = Veo only; RPG = Veo choreography + Kling fast cuts; casual mobile = Kling (speed over depth); horror = Higgsfield face reveals + Veo shadows.
- **Concept stills before any video:** generate 4–6 key-frame stills first (main character front-facing neutral in-world costume; primary environment wide with key lighting; one action moment), plus 2–3 poses of the character from slightly different angles as check images. The stills force a style commitment before credits are spent on clips, and they become the conditioning references for the video models.
- **HUD/UI authenticity — never generate gameplay UI in-image:** AI models do not know your game's UI; prompting for "gameplay footage with health bars and ability icons" produces a generic fantasy UI that is not your game. Either exclude UI entirely (cinematic mode), generate UI elements separately and composite them in post, or build real in-engine screenshots for the gameplay sequences and use AI only for the cinematic cuts.
- **The gameplay-to-cinematic gap is the #1 trailer pitfall:** a gorgeous cinematic that players cannot reproduce in-engine sets up refunds and reviews that say so. If AI-generated footage diverges from actual game graphics, label the sequences as "cinematic trailer" with a clear on-screen card — not a buried disclaimer. Kickstarter's creator guidelines require campaign materials to "accurately represent" what is being built. Valve's Steamworks guidance: the first trailer on a Steam page should be primarily gameplay from the player's perspective, often with the HUD visible; AI-generated content belongs in Steam's AI disclosure.
- **AI cannot generate gameplay footage:** it generates cinematic video that resembles gameplay. Real gameplay comes from the engine and reflects the game's actual visual fidelity. The honest workflow: AI for cinematic sequences and atmospherics; real engine capture for mechanics; cut between both with the cinematic sections labelled. For a hybrid trailer, pair Veo 3.1 atmospherics with screen-captured gameplay for the mechanics reveal and Higgsfield wherever the protagonist's face must read.
- **Audio carries the trailer:** ambient texture under the opening, score swell at the reveal, impact SFX on every cut, one declarative voiceover line (under 10 words) or title card at the end. Tested example: "Every death is a lesson. Not every lesson saves you." (7 words.)

---

### B9. 2026-12-02 additions — In-engine gameplay capture: the locked clock (closes the founding release's open question #1)

*Sources: Awesome Skills, "game-trailer" (Unity capture skill, updated 2026-11-21), read 2026-12-02; ClawHub/skill4agent, "code-game-trailer" (browser/WebGL capture skill, v1.0.4); SkillHub, "trailer-maker" (Bevy frame-sequence harness). These close the games module's remaining synthesis gap — real gameplay capture is now sourced, not synthesised. They extend §B8; the AI-trailer rules there still apply to AI-generated sequences.*

- **Never screen-record a trailer in real time.** Real-time recording makes lights, particles and animation **blink and stutter** because the editor's frame rate wobbles. **Lock the game clock instead:** in Unity, `Time.captureFramerate = 30` advances the game exactly 1/30 s per frame however long rendering takes, and each frame is written out as a 1920×1080 JPG. The same principle in the browser: inject a virtual clock before the page's scripts so every frame is exact at 30 or 60 fps, capture in headless Chrome, and cut with ffmpeg. A locked clock is what makes trailer motion look filmed instead of captured.
- **Drive the camera yourself; freeze what you don't want moving.** Turn the gameplay camera script **off** for close-ups and drive `Camera.main` yourself (an orbit camera fights you); freeze AI you don't want moving and script the ones you do (`SetDestination`, set rotation). Capture at the **highest quality level** — you are not limited by real time. Run **6 warm-up frames before frame 0** so poses settle. In Bevy the same pattern is a frame-sequence harness (one PNG per frame) with scripted actors; the timing gotcha there is general: **wall-clock elapsed time is NOT 1:1 with playback time** (each frame stalls on encode), so key scripted beats off the **frame-locked counter** (recorded-frame count ÷ playback FPS), never off `time.elapsed_secs()`.
- **Shot-list first, then capture.** Write the table before recording: shot number, length (**2.5–5 s**), what the camera does, what moves, the caption (**2–5 words, all caps**), the sound cue. A trailer that works: the threat or hook in the **first 3 seconds**, **4–6 short shots**, one caption per shot, a title card, sound that hits on the cuts. **20–30 seconds is enough.** Role-tested shot shapes (WebGL skill): establishing (crane down, 2.5–3.5 s) · mechanic (the game's own camera + scripted keys, 2.5–3 s, HUD visible so people see it is a game) · detail (low tracking shot, 1.5–2 s) · escalation (1–2.5 s each) · hero (world-fixed camera, 0.5× slow motion, 2.5–3 s) · title (slow drift, HUD hidden, 2–2.5 s).
- **Sound: split the mix by stage.** **Voices must be heard** — the most common trailer mistake is voice lines sitting under the ambience. Per-clip, carry **SFX only**; add music, titles and crossfades in post so each clip stays reusable (GIFs, store page) and the music can breathe across cuts. Normalise the finished music bed to **−14 LUFS**.

---

### B10. 2026-12-11 additions — Vidu S3: real-time streaming avatars and live editing; S3-Game is paper-only

*Sources: Vidu S3 technical report (arXiv:2612.05429, submitted Dec 3, 2026, revised Dec 7, 2026) via explainx.ai and dev.to explainers read via search results 2026-12-11; openaimaster.ai and aibacon.net corroboration (Dec 2026, search results); **vendor model card (Hugging Face ml-resources/Vidu-S3, published Dec 8, 2026) read in full 2026-12-12 — closes the Dec 11 flag.** These extend §B8–B9 — they do not replace them.*

- **Real-time streaming is a new capture problem, not a faster render.** Vidu S3 (weights + code released Dec 7, 2026) streams **1080p video in ~0.5 s chunks** on consumer GPUs: **S3-Avatar** animates a portrait with lip-sync and body movement and follows spoken or typed direction *while it runs*; **S3-Editing** restyles a live camera feed or recorded clip (outfit, background, subject, style, effects) from a text prompt + up to 2 reference images, following the source motion, with source audio passing through untouched. Four checkpoints: Avatar Pro (132.8B MoE, 23.6B active, W4A8) and Avatar Mini (19B, INT8); Editing Pro (125B, 16B active) and Editing Mini (12.8B); vLLM-Omni announced day-0 support (Dec 7). For trailers and gameplay-adjacent work this matters two ways: a directable live character is now an open-weight option (previously a closed-avatar product), and live restyling of a real feed is a new route to "same performance, different look" without re-rendering.
- **S3-Game is paper-only — do not plan a production around it.** The technical report describes a third model in which a coding agent writes and updates playable game code while a video model restyles the engine's low-fidelity RGB output in a chosen art style. The released repository covers Avatar and Editing only; no Game weights exist. **Confirmed Dec 12, 2026 on the vendor model card:** the checkpoint table lists Avatar and Editing only — nothing for Game. Code-driven game worlds rendered by a video model are now a published research direction (arXiv 2612.05429), not a tool. If a brief cites S3-Game as available, correct it: the capability is described, not shipped.
- **License check before any use.** The weights ship under the **Vidu S3 Community Model License Agreement** (dated Dec 6, 2026), not Apache/MIT: it grants no rights in the **US, EU, UK or South Korea** without written permission, adds a **$1M revenue threshold**, bans training rival models on outputs, and requires visible attribution. In excluded territories the hosted Vidu Stream API is the practical route. Record the license in the production notes the same way §B8 records Steam/Kickstarter disclosure rules — a trailer built on weights you cannot legally ship is a wasted trailer.


---

### B11. 2026-12-21 additions — One motion, many characters: text-to-motion as a reusable library (Kimodo + Qwen adapter)

*Added 2026-12-21 (daily update v1.6.6). Source read in full: Fervor Creative AI briefing, Dec 20, 2026. Community adapter created Dec 18, 2026; author measurements, not independently verified. Extends §A4 (easing is the realism) and §B6 (physics weight).*

NVIDIA's **Kimodo** is a text-to-motion model trained on **700 hours of motion capture**, but its prompt reader is an 8B Llama 3 (~16 GB download, ~17.2 GB VRAM with the motion model). The community **kimodo-qwen-adapter** (67 MB add-on; adapter card Apache 2.0, repo itself has no licence file; Kimodo code Apache 2.0, model files under the NVIDIA Open Model License) swaps in a 0.6B Qwen reader: ~1.27 GB download, **~2.43 GB VRAM total, ~0.85 GB at the smallest setting** (author's measurements).

**The workflow that matters is generate-once, bake-many:** `kimodo_glb.py generate --prompt "A person walks forward confidently." --out walk.npz --quant q4` once, then `kimodo_glb.py bake --glb my_character.glb --clip walk.npz --out my_character_walking.glb` per character — the same clip retargeted onto any number of rigged GLBs, **baking needs no GPU**. `--frames 300` = ten seconds; `--anims-only` gives a ~50 KB animation file. Background crowds and NPCs share a motion library you made once, instead of every character being re-prompted (and re-rolled) per shot — motion consistency across a cast becomes a file you own, and a revision is a re-bake, not a regeneration.

**Catches before briefing it:** humanoid skeletons only, odd rigs need a hand-written bone map; the "ties Llama 3" claim is the author's own 64-prompt retrieval test (top-1/top-5) and the same seed gives a noticeably different take than the original reader; setup is command-line Python on an NVIDIA card; NVIDIA's own README already offers a slower sub-3 GB route (reader on CPU), so the adapter's real gains are speed and the under-1 GB setting. Hero animation still gets a reviewed take — this is for crowds, NPCs, previz and blocking, where §B5's "background motion stays simple" now has a mocap-trained source instead of a prompt.


### B12. 2026-12-22 additions — Persistent worlds: route by what must survive the camera leaving (Martel vs Seed-World)

*Sources: World Labs, "Martel: A Persistent 3D World Generator" (Dec 21, 2026 — full post read via AIHOT mirror; research exploration, no API/pricing/weights); Senrama on ByteDance Doubao Seed-World 1.0 Preview (announced Dec 16, 2026 at Volcano Engine FORCE, from Volcano Ark developer docs; invite-only beta, no price). Both vendor-side; no independent test read.*

Two world-model shapes landed within five days, and they fail in opposite places. **Explicit-geometry worlds** (Martel): the model generates the world directly in 3D — coarse voxel layout for the whole area first, then detailed 10-metre blocks refined jointly with neighbours (no seams), then appearance as Gaussian splats (light baked in) or triangle mesh + PBR materials (colour/roughness/metalness/emissive — relightable, opens in standard 3D tools). One image → one 10 m block in ~1 minute (vendor demo figure, hardware unstated); top-down semantic map input also supported, and a map edit rebuilds only the changed part. **Streamed worlds** (Seed-World 1.0 Preview): text and/or one first-frame image → real-time streamed video+audio you steer with WASD/mouse, typed instructions ("make the sky darker") and dragged paths; sessions cap at 60 s, output is a 720p/16:9/24 fps MP4 plus a JSONL log of every input event; the prepared World is reusable across sessions, each session entered once.

**Routing rule — ask what must survive the camera leaving:**
- Must revisit, edit, relight, or hand the set to another tool/engine → explicit geometry. Persistence is structural: every view renders from the same scene, so objects stay put when you look away and return. Choose mesh+PBR the moment lighting might change; splats keep the light they were generated with and cannot be relit.
- Must walk through it *now*, prototype a mechanic, or let a viewer steer → streamed world. You get interactivity and synchronised audio immediately, but no asset: 60 s cap, 720p, and long-term scene consistency is undocumented — treat anything off-camera as unproven.
- Neither replaces §B8–B10 routing for trailers/gameplay capture; a world model is a set, not a performance.

**QC that matches the shape:**
- **Return test (both):** look at a distinctive object, turn/walk away for ~10 s, return. Explicit geometry should pass by construction — if it doesn't, the export/viewer is at fault, not the prompt. Streamed worlds must earn it; drift on return is the tell that kills "explorable" claims.
- **Relight test (mesh path):** move the sun / toggle practicals; shadows and speculars must move with the light, and copied objects must cast their own shadows. If the "relight" only tints the frame, you have splats or a baked texture, not PBR.
- **Locality test (map edits):** edit one labelled region (road→building); only that part should rebuild. Whole-world regeneration on a local edit means your continuity across revisions is luck.
- **Replay test (streamed):** keep the input-event log with the MP4; a session you cannot replay is a demo, not a test. Log + recording together are what make streamed worlds QC-able at all.
- **Demo dressing check:** Martel's own post states skies, weather and distant scenery in its demos were added around the generated world for display. Before briefing any world model, ask what in the demo frame the model actually generated — the same honesty rule as §26's exact-parts split, applied to horizons.

### B13. 2026-12-23 additions — Editable worlds: separate the furniture, white-box first, geometry is the gate (Tencent Hy World 3)

*Source read in full: Tested Intelligence, "Tencent's Hy World 3 Builds 3D Worlds You Can Rearrange" (Dec 22, 2026), reporting Tencent Hunyuan's announcement + technical report. Vendor-side figures, no independent test read; hosted tool behind a Tencent login, no weights/code/licence/API price published. Extends §B12's persistent-world routing — Hy World 3 is a third shape beside Martel's explicit geometry and Seed-World's stream.*

**Hy World 3** (Tencent Hunyuan, Dec 22, 2026) takes text, one or more reference images, or a panorama and builds an explorable 3D Gaussian scene in three stages: a Generator paints an **8K panorama** (8K = panorama resolution, not the finished scene) and synthesises new camera views (camera-indexed RoPE recognises a viewpoint seen hundreds of frames earlier); a Reconstructor predicts poses/depth/point cloud and assembles the Gaussian scene in one forward pass; a **Composer** splits foreground objects from the background, rebuilds each as a textured mesh with Hy3D, and a coding agent adjusts placement across views — so one chair moves in Blender without regenerating the room.

- **The production unit is the separable object, not the scene.** §B12 asked what must survive the camera leaving; the next question is what must survive *rearrangement*. If layout will change dozens of times before final art (game levels, set dressing, product staging), brief for object separation: foreground pieces as individual meshes, background as one plate. A beautiful fused backdrop fails that brief no matter how it scores on looks.
- **White-box before detail.** Hy World 3 accepts a simple primitive layout that fixes positions and scale before the model fills detail. Use it the way §B8 uses concept stills: lock the spatial decisions cheaply, then spend generation on appearance. If a world tool offers no layout input, the model is choosing your floor plan — say so in the plan.
- **Read the vendor's own scorecard against its own threshold.** Tencent's game-art raters scored Hy World 3 **3.07/5 overall** (explorability 3.29, aesthetics 3.27) but **3D geometric quality 2.66 — below the 3.0 usability line on Tencent's own chart**; no sample size published, ranking over Marble 1.1-Plus (2.67) is a vendor claim. Rule: today's output is a **blockout to rearrange, not a finished world to ship**; the number to watch next version is geometry crossing the maker's own line. Apply the same reading to any world model: find the dimension the maker scored below its own threshold before quoting the headline average.
- **QC additions to §B12's tests:** *separation test* — move one foreground object; the background must not tear, smear or regenerate around the hole. *Contact test* — the moved object must sit on the floor plane with a shadow that matches the room's light (the Composer checks placement across views; verify it yourself from a low angle). *Panorama-honesty check* — an "8K world" claim describes the painted panorama; judge the navigable scene at the distance the camera will actually travel.
- **Access honesty:** five playable browser game chapters are vendor demos (the shooter's "under ¥20" is a demo cost figure, not a price); game code + scene integration promised later, no date. Do not put Hy World 3 on a production critical path until weights/API/licence exist — same rule as §B10's paper-only S3-Game.

### B14. 2026-12-24 additions — Code-built scenes: edit one element, keep the approved shot (OpenAI GPT-Ada)

*Added 2026-12-24 (daily update v1.6.10). Source read in full: OpenAI, "Animating worlds" (published Dec 23, 2026) — primary source, vendor studies, no independent test, no price/release date; GPT-Ada is available only to select companies/research organisations through OpenAI Voyager. Extends §B12–B13 (persistent/editable worlds) and §A6 (code-rendered animation is directed, not prompted).*

- **The unit of production is now the separately editable element, not the clip or the world.** GPT-Ada writes code and operates professional 3D tools to build characters, environments and camera movement as independent pieces, so lighting, weather, camera angle, appearance or the timing of a smile can change one at a time while approved details stay untouched; the same 3D world was also turned into a playable game. Routing rule: if a brief will need *revisions to one element* (client notes, series continuity, game reuse), a code/3D scene beats re-rolling a video model even when the first render is slower — re-generation risks everything already approved, an edit risks only the named element. This is §B13's object separation taken one level up: separate *decisions* (light / camera / performance / set), not just furniture.
- **Brief physics as a simulation, not an adjective.** OpenAI's studies choreograph forces and let simulation resolve the response: cloth catching on horns inside one continuous sim, underwater currents across 9M grid cells for bubbles in a lift's wake, light bending/reflecting at both surfaces of glass, gravity + surface tension at 0.14 mm for a detaching droplet (wind bending the leaf included), four fibre types with distinct stiffness/air resistance for nesting material, >12M light paths for lightning in clouds. Actionable form for any code/3D route: name the force, the material parameters (stiffness, air resistance, surface tension) and the interaction that must emerge (catch, tumble, detach) — then QC the emergent moment, not just the endpoints. Numbers are vendor study figures, not benchmarks.
- **Conversation edits + hand takeover is the workflow.** Artists input designs, review, refine individual details by follow-up prompt, or take the scene over and edit by hand; sound is matched to action timing/physics the same way. Plan deliverables accordingly: ask for the scene/project, not only the render, and version the elements you approve.
- **Access honesty:** Voyager-only preview, human art direction still required, compute/turnaround undisclosed. Do not put GPT-Ada on a production critical path; the transferable lesson today is the element-separated brief, usable in Blender/Unreal/code-render pipelines (§A6) now.

### B15. 2026-12-25 additions — Out-of-sight state evolution: the world must keep changing while the camera looks away (StateFlow)

*Added 2026-12-25 (daily update v1.6.11). Source read in full: StateFlow project page (University of Hong Kong + Adobe Research; paper arXiv:2612.31529, Dec 18, 2026; code/weights released Dec 24, 2026). Research model, not a product; dataset and benchmark still "coming soon" on the project page.*

- **The named failure §B12's return test was probing:** most video world models keep a static scene — look away from a filling beaker for part of a 30 s camera path and seven compared models froze the water level, lost the beaker, or returned a different one. Consistency on revisit is not enough; a living world must also **progress** while unseen (level risen, event advanced), with static attributes (which beaker, its markings) unchanged. Add this as the **progression test** beside §B12's return/relight/locality/replay tests: start a visible state change, look away twice, return — the state must have advanced by roughly the elapsed time, neither frozen nor reset nor replaced.
- **How StateFlow does it (the transferable design):** Space-Time Aware Memory stores every generated frame with its camera pose and frame index; before each chunk it selects a fixed number of memory frames maximising coverage jointly over camera position, orientation **and time** (retrieval-by-view-overlap alone keeps near-duplicates and loses the evidence of change), and memory frames keep their original temporal positional encoding so the model knows how much time passed since each observation. Training: video-splicing pretraining (ordinary state-change videos with the middle replaced by an unrelated clip, imitating looking away at scale) then camera-revisit fine-tuning on ~600k look-away-and-return clips.
- **Briefing/QC rule for any world-model or long-take work today:** when a shot looks away and returns, write the expected state at return into the brief ("when the camera comes back, the glass is two-thirds full") and QC against elapsed time, not against the last seen frame. Frozen-on-return and reset-on-return are distinct defects; log which one occurred.
- **Access honesty:** chunk-autoregressive diffusion on HY-WorldPlay/HunyuanVideo-1.5, camera-trajectory + text control; code and base weights public, DMD LoRA/data/benchmark pending; upstream licence terms apply. Treat as a research signal and a QC standard, not a production route yet.

### A9. 2026-12-30 additions — Good frames do not ensure controlled motion: test the loop and the locked camera separately (GIFGen-Bench)

*Added 2026-12-30 (daily update v1.6.16). Sources read in full: Li et al., "Can Image Models Animate on Cue?" arXiv:2612.44940 abstract (submitted Dec 28, 2026; Alibaba RTP + Nanjing University) and AI Weekly's Dec 29 report of its tables. Authors' own benchmark, not independently replicated; full paper unread — flagged. Applies to sprite-sheet/GIF animation from image models, and by extension to any frame-sheet or storyboard-grid route.*

- **Score fidelity, consistency, camera stability and loop continuity as four different numbers.** Across 205 cases / 19 dimensions / 16 image models, nine of 11 proprietary models scored >80 on cross-frame consistency but **none exceeded 68.9 on loop continuity** (eight below 60). The extreme split: Nano Banana 2.1 at 95.8 photorealistic fidelity vs 25.0 fixed-camera stability; Nano Banana 2 Lite 92.7 fidelity vs 9.1 static-camera hold (GPT Image 2.5 Sunburst 90.7 / 60.3). A model chosen on stills quality can be the worst choice for a locked-off loop. Before committing a sprite-sheet route, run three probes on your exact model: (1) locked-camera probe — same background, only the subject moves, check background drift frame to frame; (2) loop probe — last frame must flow into first with no pop in pose, light or position; (3) frame-budget probe — ask for an exact frame count and verify the sheet actually contains it.
- **Length hurts motion before it hurts looks.** Proprietary averages from the full case mix to long-sequence cases: motion continuity 75.9 → 59.2 and loop continuity 48.6 → 33.6, while cross-frame consistency only slipped 87.5 → 79.7. Open-weight models trailed most on planning (frame-budget adaptation −33.8, loop −28.9) and least on consistency (−7.7). Production rule: keep sprite-sheet animations short, and if a longer sequence is needed, split it into short loops/segments with planned joins rather than one long sheet — the failure arrives in the motion first, so a contact-sheet glance at pretty frames will not warn you; play it.
- **The wrapper lift is real but bounded: plan every frame, cut at detected joins, review, one repair.** The authors' GIFGen workflow (no model modification) plans each frame's action, cuts the sheet at detected cell joins instead of uniform cropping, reviews frame-by-frame and allows up to one repair sheet — +8.1 overall across all ten models tested, +11.4 for open-weight (MiniMax H3 Image 50.8 → 71.5, ≈ a proprietary model used directly). Transferable protocol for any agent-driven sheet animation: write the per-frame action list before generating (frame budget included), detect joins rather than assuming a grid, review the *played* loop, cap repairs at one targeted sheet, then re-probe. The authors' own limit stands: what the base model cannot draw — a stable fixed camera above all — the wrapper cannot fix; if the locked-camera probe fails, change model or route (video model / code animation §A6), do not add more repair passes.
