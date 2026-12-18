# Anti-AI-Slop — Tell Catalogue and Fixes

**Purpose:** The diagnostic reference for recognising the "AI look" by domain — each tell with its physical cause and its fix — plus the effects that must never be applied by default.
**Used by:** The Realism Decision Engine (`realism-decision-engine.md`, Q9) to build a scene's risk list; Quality Control (`quality-control.md`) to name the cause behind any dimension scored below 75; every creative-domain module as its exclusion reference.

**Diagnostic rule (read first): fix causes, not resolution.** Upscaling and sharpening add plausible pixels, not information, and amplify smoothness. Tells arrive in *clusters* — diagnose the cluster, name its cause, fix the cause at the prompt/brief level, then finish. Never treat a tell with a filter.

---

> **Evidence (module):** confidence: medium · source: practitioner · status: partially-tested · limits: tells are model-generation dependent and decay as models improve; re-verify monthly.

## 1. Skin / face

| Tell | Cause | Fix |
|---|---|---|
| Uniform smoothness, wax/plastic sheen | Skin specified as one surface (or not at all); beauty-filter bias in training taste | Multi-scale skin block: pores visible near nose/mouth, fading in shadow; T-zone shine vs matte cheeks; peach fuzz catching light; subsurface scattering in backlit ears/nose |
| Painted-on, uniformly sharp pores/freckles | Texture applied evenly as a pattern | Pores must vary and *interrupt each other at random* with tonal shifts; over-sharp everywhere is its own tell (https://getimg.ai/blog/why-ai-skin-looks-fake-how-to-make-it-real) |
| Perfectly even tone, excessive symmetry | Statistical averaging of faces | Slight facial asymmetry, redness around nose/cheeks, age-appropriate lines/stubble that move with expression |
| Dead/flat eyes, wrong or doubled catchlight | Gaze and light not specified | ONE catchlight consistent with the key light; iris texture; moist lower lid; gaze aimed at a specific thing |
| Uniform over-white teeth | "Smile" averaged | Teeth slightly off-white, individually varied; mouth not over-open |

## 2. Light

| Tell | Cause | Fix |
|---|---|---|
| Light with no source; every surface perfectly lit | "Studio/beautiful/cinematic lighting" written with no origin | Name ONE source: direction + hardness + colour temperature + what the shadows do |
| Front fill + rim + warm bounce that cannot coexist | Multiple lighting clichés stacked | Pick one motivated light; any second light must be visible in frame (lamp, screen, neon) and subordinate |
| Shadows too clean, or disagreeing on direction | No single cause (violates Law 2) | Every shadow must agree where the light is; check catchlights against shadow direction |
| "CGI glow" / halation everywhere | Bloom used as a style | Halation/flare only around genuinely bright sources, in physical amounts (QC §5) |

## 3. Materials

| Tell | Cause | Fix |
|---|---|---|
| Fabric that doesn't drape or crease at joints | Material named, behaviour not specified | State drape/crease behaviour: creases at elbows/knees, fabric lags the body in motion |
| Metal/leather/plastic with one sheen everywhere | Single roughness value implied | Vary roughness by zone and wear: brushed vs polished areas, leather grain, scuffs on edges |
| Lettering melting at edges; objects blending into each other | Model inventing fine detail | Keep text small/distant/blurred or composite in post; separate adjacent objects by contrast/colour and contact shadow |
| Warped jewellery, glasses, zips | High-frequency symmetric detail | Simplify, partially occlude, or move out of the focal plane; inspect at 100% |

*Summary phrase for reviews: "materials without memory" — real materials record their use; AI materials are born new every frame.*

## 4. Composition (photo)

| Tell | Cause | Fix |
|---|---|---|
| Centred, square-to-camera, smiling, every time | The training-data average portrait | Off-centre / rule-of-thirds; negative space in the gaze direction; a moment (mid-action, mid-sentence), not a pose |
| Blurred, empty, uncluttered background regardless of brief | Aesthetic-scorer bias toward blur and brightness (https://www.raydance.ai/blog/the-ai-look-is-a-training-choice) | Environmental composition: layered depth with a foreground anchor and a background that tells the story (35mm environmental portrait beats isolated headshot) |
| Perfect framing | No capture moment implied | Slightly imperfect candid framing: cropped limb at edge, horizon off by ~1°, foreground obstruction |

*Exception:* centred + smiling + square-to-camera is correct for actual ID/passport/commercial-headshot briefs — context decides (Decision Engine Q2).

## 5. Video (temporal)

| Tell | Cause | Fix |
|---|---|---|
| Morphing, warping, identity drift | Motion budget overspent; clip too long | One primary motion per shot; faces at 4–6 s; lock the still first (image-to-video), animate motion only; generate short shots and edit (https://bunkros.com/learning/ai-video-generation/) |
| Temporal flicker, exposure jumps, frame popping | No consistency constraints stated | State positively: face identical in every frame, consistent lighting, no exposure jumps, smooth interpolation (https://dev.to/fahhim/why-your-ai-video-prompts-produce-morphing-hands-and-flickering-faces-and-the-syntax-that-fixes-it-2clb) |
| Sliding feet, gelatinous limbs, melting/merging hands | Physics learned as pixel statistics, not physics | Name contact and weight transfer: heel-strike → weight shift → toe-off; hands at rest or holding a prop with visible contact; avoid interlaced fingers/counting in close-up |
| Water, hair, reflections break first | Highest-complexity dynamics | Keep them secondary, simple and one-directional; rain must wet the ground and break reflections with ripples |

## 6. Performance

| Tell | Cause | Fix |
|---|---|---|
| Dead stare or smooth eye drift | Real gaze not understood: eyes move in fixations (~0.2–1 s) and saccadic jumps, not glides | Prompt gaze as a sequence tied to action: looks at X → holds → jumps to Y at the sound (https://domer.io/blog/lifelike-gaze-behavior-ai-video-workflow) |
| No blinking, or metronome blinking | Blink behaviour unspecified | ~15–20 blinks/min, irregular (conversation 2–4 s intervals, idle 4–7 s), lids close ~80 ms / open ~150 ms, ~1 in 8 a double blink; blinks cluster at sentence/thought ends (https://abratabia.com/ai-talking-characters/facial-animation.php) |
| Constant-speed motion, dead starts/stops | No inertia specified | Acceleration/deceleration curves; weight shift before steps; fabric/hair lag behind the body |
| Mouth flapping without closures | Lip-sync treated as generic mouth motion | Hit the bilabial closures: /p/ /b/ /m/ lips fully closed; shapes slightly ahead of audio; shapes blend (coarticulation), never snap |
| Emotion labelled, not performed | Emotion *words* given to the model | Delete the emotion word; write 2–3 agreeing physical tells + one change (start → trigger → end), 4–6 s, framed close (https://www.screenweaver.ai/blog/emotion-prompts-ai-video) |

## 7. Environments

| Tell | Cause | Fix |
|---|---|---|
| Too clean, too new, too empty | Places described by label, not by how they work | Three planes (foreground obstruction / midground interaction / background fade) + entropy pass: 3–5 specific mundane traces per location (https://www.naviya.chat/en/blog/ai-environment-realism-prompts) |
| Things not affecting each other (lamp doesn't light sofa; rain over dry ground) | Cause-and-effect not specified | State the pairs: source → lit surfaces; weather → ground/reflections/clothing, consistently |
| Uniform tower windows; identical repeating blocks | Pattern completion | Windows vary: some lit, curtained, AC units, open; towers get setbacks, mechanical floors, neighbours of different eras (urban depth workflow: https://blog.hailuoai.video/knowledge/ai-urban-scenes-spatial-depth-workflow) |
| Flat spatial hierarchy, background bleeding into midground | Planes not separated | Separate planes by contrast/colour; dark high-contrast foreground anchor; background loses contrast/saturation progressively |
| Almost-readable signage | Text invented at hero size | Signage small, distant or blurred — or one short word; real text composited in post |

## 8. Web / UI

| Tell | Fix |
|---|---|
| Purple-to-blue gradient, gradient text, violet hero glow | ONE brand colour used flat; gradients only where they carry real meaning (data, heat, depth) |
| Glassmorphism + neon glow on dark | Hierarchy from contrast + spacing, not effects |
| Same radius + soft shadow on everything | Vary radius by element type; only raised things cast shadows |
| Emoji/generic icons (✨🚀⚡) in coloured circles | Show the product: screenshots, real UI, real photos |
| Everything centred; three identical feature cards; uniform section rhythm | Left-align text; fewer, specific features each with its own proof; vary section size/layout for pace |
| One font, one weight (Inter-for-everything) | A real type scale with weight/size contrast; tabular numbers for data |
| Filler copy ("Unlock the power of…", "seamless", "Fast. Secure. Simple.") | Say what it does, for whom, with numbers |
| Vague social proof ("Trusted by 10,000+ teams", "Sarah K., CEO") | Real names/logos/quotes — or none |
| Abstract 3D blobs / stock imagery | The product itself |
| Monospace "eyebrow" furniture (`// SYSTEM STATUS`, `01 — MODULE`), pulsing badges, UI explaining its own backend | Delete: decoration that communicates no state change fails the motivated-move test (https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb; full table: https://codexdesign.io/guides/ai-ui-design-tells) |
| **Second-wave defaults (late 2026):** cream + serif + terracotta everywhere, eyebrow labels on everything, 01/02/03 numbering, hairlines, fade-in on every section | These are now averages too — direction must come from the product and audience, not the current trend template |

## 9. Slides

| Tell | Fix |
|---|---|
| Label titles ("Introduction", "Key Challenges") | Action titles: a full sentence stating the slide's point in the speaker's voice (https://perceptis.ai/blog/how-to-make-ai-slides-that-don-t-look-ai-generated-a-consultant-s-guide-2026) |
| Same layout every slide; 3–5 equal bullets; an icon beside every bullet | One idea per slide; layout chosen FROM content (one number → big-number slide; trend → single chart); delete bullet uniformity |
| Dashboard stat tiles; cream background + italic serif flourish; accent bar/eyebrow on every box | Standing blocklist: one type treatment, no eyebrow labels or accent bars, whitespace separates sections, one background colour + at most two accents, no stat tiles (https://plusai.com/blog/how-to-make-ai-slides-that-dont-look-like-ai-slop/) |
| Numbers with no source; invented claims | Supply real data; native editable charts; one claim per data slide with a source line; human pass checks every number |
| Designing from scratch every time | Codify the existing template (fonts, colours, logo placement, layouts) and generate INTO it |

---

## 10. The never-auto-apply list

These are *tools with indications*, not defaults. Applying any of them without a production-style justification is itself a slop tell:

- **Cinematic effects** (anamorphic flares, letterboxing, film emulation) — only when the piece is actually a film-tier production.
- **Dramatic lighting** (hard chiaroscuro, rim-light hero setups) — only when a motivated source in the scene produces it.
- **Excessive saturation / orange-and-teal grading** — only when the stated film stock or brand grade calls for it; real scenes are mostly mixed, muted and unevenly lit.
- **HDR look** — real cameras clip and roll off; HDR tone-mapping is justified mainly when imitating a phone's actual computational output.
- **Shallow depth of field** — justified by lens + subject distance (85mm portrait), never as a blanket "make it premium" move; documentary, UGC and group scenes are deep-focus in reality.
- **Golden hour** — one segment of a travel piece, not every shot; real days are mostly overcast and midday-harsh.
- **Beauty retouching / skin smoothing** — never for realism briefs; it is the single most reliable plastic-skin cause.

**Rule:** before applying anything on this list, write the justification in one sentence naming the physical cause or the production style. If the sentence can't be written, don't apply it.

---

## v1.1 Addendum (2026-11-30) — The two families of tells, measured

A 2026 practitioner study (Hiroska) scored 37 generated shots against professionally shot film on VBench and found the generated footage was *cleaner than the real film on every axis* — less flicker, smoother motion, higher per-frame quality. The real film's lowest scores came from its most physical shots (sparks, fast moves, glitches). **The deepest tell is not bad quality; it is the absence of the small imperfections a real camera records.** The same study splits the give-aways into two families, which organise URI's fixes:

**Family 1 — Too-clean tells (fix: add the *caused* imperfection, at generation time)**
- Poreless, evenly lit "product photograph" skin → multi-scale skin block (founding module); skin must also *move* — wrinkles forming around eyes/mouth when smiling or speaking (Duchenne markers); static skin during expression is itself a tell.
- Light with no source; everything rim-lit; golden hour indoors → one motivated source, stated direction (Decision Engine Q5).
- Saturation/contrast turned up "because finished" → neutral colour discipline; muted phone palette for UGC tiers.
- Sets and wardrobe too coordinated; nothing out of place → entropy pass, 3–5 mundane traces (Tier 3 under prompt discipline).
- The floating camera → name a carried/locked capture device and its artifact bundle; a gliding move with no operator is a tell.

**Family 2 — Wrong-fact tells (fix: reduce the model's chances to be wrong)**
- Counts that change (fingers, teeth, chair legs, people at a table) and objects that quietly fix themselves mid-clip → fewer simultaneous hard elements; hands at rest or on props; short shots (see below).
- A face at 4 s that is not quite the face at 0 s → identity front-loaded; lock the still first (I2V); one action per shot.
- Garbled or morphing text → signage small/distant/blurred, or composite text in post.
- Reflections that don't match the scene → state what the reflective surface must mirror (the facades opposite), not just "realistic reflections".

**Temporal window note:** video diffusion models hold a short temporal latent window (commonly ~8–16 frames of direct conditioning; DopePics technical survey, 2026) — beyond it, identity and geometry drift is structural, not a prompting failure. This is the technical root of URI's standing rule: **short shots edited together beat long single generations**, and per-shot budgets (prompt-discipline §2) apply per shot, not per scene.

**Scope note:** every fix above is a *generation-time realism* fix — it makes the output truer to how real footage behaves. URI does not catalogue or teach detector-evasion, watermark/provenance removal, or metadata manipulation; detection and provenance are covered factually in `research/references.md` §11 so creators understand the landscape and keep required disclosure intact.

**2026-12-04 addition — disclosure mechanics (Predis, "How to Make a Realistic AI Video: 5 Tells to Fix First", Nov 2026, read in full today):** YouTube labels photorealistic AI content automatically when creators don't disclose it; TikTok's policy asks creators to label realistic AI content and can apply a label itself; Meta may require its "AI info" label; EU labeling rules for AI-generated material took effect in August 2026. Keep the label on — it is a distribution fact, not a quality judgement — and check each platform's current rules before publishing, because they change. This is not legal advice.
