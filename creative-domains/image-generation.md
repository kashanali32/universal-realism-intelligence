# Image Generation

Purpose: produce still images that read as photographs of a real moment — one camera, one lens, one light source, one place — instead of statistical-average AI renders.

Depends on: `../core/realism-principles.md` (core law), `../cinematography/lenses.md`, `../cinematography/lighting.md`, `../cinematography/color-science.md`, `../materials/surface-realism.md`, `../environments/` (place construction), `../human-realism/anatomy.md` (faces, skin, hands), `../core/anti-ai-slop.md`, `../core/quality-control.md`.

---

## 1. The photo prompt formula (use this structure, in this order)

```
[1 SUBJECT + ACTION]   specific action/expression, age, distinguishing features
                       — a moment, not a pose: mid-action, mid-sentence, hands occupied
+ [2 ENVIRONMENT]      foreground / midground / background layers + traces of use
                       (see environments/ modules; add 3–5 entropy traces)
+ [3 ONE LIGHT SOURCE] direction + hardness + colour temperature (Kelvin)
                       + what the shadows do — this source must explain EVERY
                       shadow, highlight and catchlight in the frame
+ [4 CAMERA]           camera body + lens mm + aperture
+ [5 CAPTURE BEHAVIOUR] film stock behaviour recipe OR sensor behaviour (see §3)
+ [6 BEHAVIOUR BLOCKS] skin block and/or material block (see §4)
+ [7 ONE IMPERFECTION] exactly one deliberate flaw: cropped limb at frame edge,
                       horizon tilted ~1°, flyaway hair, scuffed shoe, half-open door
+ [8 PARAMETERS]       aspect ratio + model parameters (see §7)
```

Rules that override everything else in the prompt:

- **Ban intensifier adjectives** — `photorealistic, 8k, masterpiece, flawless, ultra-detailed, beautiful, stunning`. They push models toward CGI. Replace every adjective with a named thing: a camera, a lens, a film stock, a light source, a material, an object.
- **Never write "studio / beautiful / cinematic lighting" without a source.** Never combine front fill + rim + bounce — three lights that cannot coexist is the classic AI glow.
- **Specify lens + aperture + light together.** A lens name alone still yields flat AI light.

## 2. Camera and lens quick reference

| Choice | Effect | Use for |
|---|---|---|
| 24–35mm | Wide, environmental, slight edge stretch | Interiors, street, context. 35mm = reportage default |
| 50mm | Closest to human eye, minimal distortion | Honest snapshots, environmental portraits |
| 85mm f/1.4–f/1.8 | Flattering compression, creamy bokeh, isolation | Default for faces/portraits |
| 100mm macro | Extreme detail, very shallow depth | Eyes, textures, products |
| 200mm telephoto | Heavy background compression | Candid-at-a-distance |

Aperture: f/1.4–1.8 razor-thin focus (portraits) · f/2.8 soft background + context · f/5.6–f/8 most of scene sharp (groups) · f/11–f/16 deep focus (landscape, architecture).

Body anchors (name the capture device — it activates a whole behaviour set):

- `Canon EOS R5 / Sony A7R` — clean full-frame digital.
- `Leica M11, 35mm Summilux` — street/reportage.
- `Hasselblad medium format` — rich tonal roll-off, editorial.
- `shot on iPhone` — small-sensor look: deep focus, HDR tone-mapping, oversharpening, shadow noise. Use for UGC/social realism.

## 3. Film stock and sensor behaviour — name + recipe (name alone is weak)

Always write the behaviour, not just the stock name:

| Stock | Behaviour recipe |
|---|---|
| Kodak Portra 400 (portrait default) | Warm natural skin, creamy highlights, soft low contrast, slightly muted greens, fine grain, soft highlight roll-off. Negate: cold blue, high contrast, oversaturated, HDR |
| Portra 160 / 800 | 160: finer grain, bright light. 800: more grain, low-light warmth |
| Kodak Ektar 100 | Very saturated, vivid reds/blues, crisp, very fine grain — poor for close skin (goes ruddy) |
| Kodak Gold 200 | Consumer warm golden tones, muddy shadows, moderate grain — nostalgia/snapshot |
| Fuji Pro 400H | Airy pastel, minty greens, cool soft highlights, low contrast, fine grain |
| Fuji Superia 400 | Slight green cast in shadows, punchy greens, moderate grain |
| Fuji Velvia 50 | Slide film, high saturation/contrast — landscape only |
| CineStill 800T | Tungsten ~3200K, teal night tones, red halation around bright highlights |
| Kodak Tri-X 400 / Ilford HP5 | B&W, visible grain, broad tonal range (Tri-X = grittier documentary) |
| Polaroid / expired film | Warm, faded, soft, lifted shadows — only when the story calls for it |

Name the mechanics too: **rolloff** (highlights fade, don't clip), **grain** (organic, scales with ISO, strongest in midtones), **halation** (glow around bright sources).

If film is wrong for the brief, name sensor behaviour instead: `shot on iPhone, deep focus, HDR tone mapping, noise in shadows, slight oversharpening`.

## 4. Behaviour blocks (paste and adapt)

### Skin block — the strongest anti-plastic lever

```
natural visible pores (visible near nose/mouth, fading in shadow), subtle uneven
skin texture, fine peach fuzz catching the light, slight tonal variation and
redness around nose and cheeks, subsurface scattering in ears/nose when backlit,
unretouched skin, small natural imperfections, a few flyaway hairs, slight facial
asymmetry, [age-appropriate: fine lines / stubble / crow's feet that move with expression]
```

Hard rules: T-zone catches light, cheeks stay comparatively matte. Pores must NOT be uniformly sharp everywhere — etched = artificial. Teeth slightly off-white, individually varied, mouth not over-open. Eyes: ONE catchlight consistent with the key light, iris texture, moist lower lid, gaze directed at something specific.

### Hands rule

Keep hands simple, partially out of frame, or holding an object with a contact shadow. Never hero-frame relaxed open hands with spread fingers.

### Material block pattern

For each hero material, name behaviour, not the material alone: `worn leather with grain and creasing at the fold`, `brushed steel with fingerprint smudges near the handle`, `cotton shirt creased at the elbows, one cuff slightly frayed`. Materials must show memory — see `../materials/surface-realism.md`.

## 5. Composition rules

- Off-centre / rule-of-thirds; negative space in the gaze or movement direction.
- Layered depth: dark foreground anchor → subject → background fading in contrast/saturation.
- Slightly imperfect candid framing is a feature: foreground obstruction (door frame, leaf, passing silhouette) puts the camera inside the scene.
- Centred + smiling + square-to-camera ONLY for actual ID / commercial-headshot briefs.

## 6. Per-genre notes

| Genre | Formula adjustments | Watch out for |
|---|---|---|
| Portraits | 85mm f/1.4–f/1.8; full skin block; one catchlight; gaze at a named target | Uniform pores, beauty-filter smoothness, over-white teeth |
| Landscapes | f/11–f/16 deep focus; atmospheric haze increasing with distance; one sun angle for every shadow; Velvia/Ektar only if saturation is the brief | Perfect gradient skies, repeated identical trees/rocks, HDR look |
| Product | 100mm macro or 50mm; surface behaviour block per material; contact shadow under the object; environment that explains the light (window, workshop) | Floating product, one sheen on every material, melting label text — composite real text in post |
| Street | 35mm; Leica-style anchor; decisive moment (mid-stride, mid-gesture); signage small/distant/blurred or one short word | Empty clean streets, posed "candid" smiles, garbled hero signage |
| Architecture | f/11–f/16; imperfect geometry (slight perspective convergence in wide shots); windows must vary — some lit, curtained, AC units, open; weathering streaks run DOWN from ledges | Uniform tower windows, pristine facades, repeating identical blocks |
| Editorial | Hasselblad/medium-format anchor; Portra 400 or Pro 400H recipe; deliberate art direction (one colour story) | Generic "fashion glow", sourceless rim light |
| Documentary stills | Available/practical light only; Tri-X/HP5 or honest digital; foreground obstruction, imperfect framing; subject unmanaged | Re-enactment gloss, studio light labelled as found reality |
| Commercial / campaign | Clean digital body anchor; light source still motivated and singular; skin block still applies (retouched ≠ plastic) | Airbrushed skin, three-light product glow |
| Lifestyle | Moment over pose; real location with entropy traces; mixed indoor light (cool window + warm lamp) | Showroom interiors, models holding empty mugs at camera |

## 7. Per-model quick table

| Model | How to prompt | Settings that matter |
|---|---|---|
| Midjourney V7 | Natural-language sentences, not keyword lists. Formula §1 + parameters | `--style raw` always for photos; `--s` 0–200 for realism (portraits 50–100; `--s 0 --style raw` = grain/analog feel); `--ar` 4:5 portrait, 3:2 street |
| FLUX (incl. Krea) | Natural-language PROSE; relational staging and camera physics are understood natively. Guidance-distilled FLUX largely ignores negative prompts — write exclusions INTO the positive prompt | CFG ~3.0–3.8, DPM++ 2M Karras, 28–35 steps; photorealism LoRAs help |
| SDXL | Weighting works: `(skin pores:1.1)`, `(shallow depth of field:1.2)`. Negatives name concrete media, not vague quality words | Native ~1024 buckets (off-bucket distorts faces); CFG 4–7 (higher crushes contrast = artificial); 25–35 steps (more = more polish to fight); photographic fine-tunes (Juggernaut XL, RealVisXL) beat base; skin-texture LoRA at 0.3–0.5 weight |
| Amateur / iPhone-look LoRAs (Flux/Qwen/Krea) | Often beat prompting alone for social realism. Start the prompt with who holds the phone and where the light comes from | Triggers like `amateur smartphone photo, shot on iphone, hard flash, candid` at strength ~0.8–1.2 |
| Gemini 3 Pro Image ("Nano Banana Pro") | Google's formula, full sentences: **[Subject] + [Action] + [Location/context] + [Composition] + [Style]**. Give every reference image a job ("use this image for the character's face; use this one for the lighting"). Put any words to render **in quotes**, name the font and say where the text goes — text rendering is the model's standout strength. Camera language (wide-angle, macro, low-angle) controls composition | Native 1K output with built-in upscaling to 2K/4K; strong identity retention across variations from a single reference photo; legible multi-line text survives 4K. All images carry an invisible **SynthID** watermark — keep it intact. (Google AI Studio model page + Google's prompting guides, read 2026-11-30) **2026-12-02 refinement — re-verified against Google's own prompting guide (blog.google, Nov 20, 2025, read in full today; closes the Dec 1 open item):** reference budget is **up to 14 images per composition** (varies by surface; up to 6 objects, 5 characters and 3 style references per the API docs as checked by Prompt Architects, Aug 26, 2026 — second-hand for the split, first-hand for the 14). Google's own role-assignment wording: *"Use Image A for the character's pose, Image B for the art style, and Image C for the background environment"* — one named role per image, never a bare image dump. Two further Google-stated uses: **factual constraints** for diagrams and infographics (*"a scientifically accurate cross-section diagram"*, *"ensure historical accuracy for the Victorian era"* — and the inputs themselves must be factual), and **brand-look application** (drape patterns, logos and artwork onto 3D objects and surfaces while preserving natural lighting and texture). Google's own stated limitations to brief around: small text and fine detail may mis-render, data-driven visuals need factual verification, multilingual text may miss cultural nuance, and character consistency across edits may vary. **2026-12-05 refinement — Google Cloud's "Ultimate prompting guide for Nano Banana" (Mar 6, 2026, read in full today; closes the Dec 4 known-limitation note — the guide is now read on Google's own pages, both the blog.google tips post and the Cloud guide):** five frameworks, and the prompt habits that matter most for realism work. **Start with a strong verb** that names the primary operation (*generate / edit / blend / translate*), so the model knows the job before the description. **Use positive framing** — describe what you want, not what you don't want (*"empty street"* instead of *"no cars"*; the image-side twin of video-generation §4's positive anti-morphing syntax). **Multimodal formula:** [Reference images] + [Relationship instruction] + [New scenario] — e.g. *"using the attached napkin sketch as the structure and the attached fabric sample as the texture, transform this into a high-fidelity 3D armchair render; place it in a sun-drenched, minimalist living room."* **Semantic masking for edits:** define the mask in text and be explicit about what stays exactly the same (*"remove the man from the photo"* — the unchanged parts are named, not assumed). **Text-first hack:** when an image needs rendered text, converse with the model to generate the text concepts first, *then* ask for the image with that text; quote the exact words and name the font (*"GLOW" in a flowing Brush Script font*), and localise by writing the prompt in one language and naming a target language for the text output (10+ languages supported). **Specs, from the same guide:** context windows — Gemini 3.1 Flash Image (Nano Banana 2) 131,072 input tokens vs Gemini 3 Pro Image (Nano Banana Pro) 65,536; both 32,768 output tokens; 1K/2K/4K output (Flash Image adds 512px/0.5K); ten aspect ratios (1:1 through 21:9); up to 14 reference images; PDF/document inputs (50 MB via API, 7 MB console upload); **knowledge cutoff January 2025** with live web-search grounding (Nano Banana 2) for real-time visuals; all outputs carry **C2PA Content Credentials and a SynthID watermark**. **Nano Banana 2 Lite / 2.1 (Google Flow help page, read 2026-12-05):** Lite is the efficient default model available at no charge in Flow; 2.1 is the standard model — route quick drafts to Lite, finished work to Pro or 2.1. |
| GPT Image 2.6 (Flare / Sunburst) | Two variants, same token price — pick by job, not by cost: **Flare** for fast iteration (OpenAI: as little as ~6 s at low quality), **Sunburst** for detailed compositions and consistent edits. New **`complexity`** parameter (low / medium / high, high default) — set low for quick edits, high for detailed work. Animated GIF + SVG output; image markup on the API for targeted edits | Released Nov 4, 2026 (OpenAI); replaces **gpt-image-2, which leaves the API Feb 10, 2027**. Token rates identical for both variants: $5 text input / $8 image input / $30 image output per 1M tokens; no Batch API. Generation ~50% faster than the previous version (vendor claim). NOLGIA drew a five-panel character sheet correctly on the first try with Sunburst (see anatomy.md v1.1.5) — the current best-tested sheet generator in this repo. |
| FLUX 3.1 Image | Successor to FLUX 3 Image — generation + editing in one model. Two modes, same features: **fast** ($0.015/image at 1 MP) for volume, **quality** ($0.030) for typography, fine detail and multi-reference consistency. **Mask-based editing** — brush the region to change, describe the edit, everything outside the mask stays intact: fix one detail of an approved image instead of re-rolling it. **Hex codes** for exact colours, **bounding boxes** (1–32 per request) for placement, **in-image text editing/translation** that keeps the existing lettering. Multi-reference consistency for catalogues and storyboards; style transfer from a second reference image while preserving content and composition | Launched Dec 3, 2026 (BFL announcement, read in full 2026-12-04). ~3 s for 1 MP (fast T2I 2.7 s, edit 4.0 s; quality 3.2/4.5 s); up to 16 MP / 4K — but BFL's own chart puts 16 MP at 13.0–20.5 s, so "under 15 s" is the best case, not the range. Improved skin/fabric/fur texture rendering. Launch promo 50% off Dec 3–17, 25% off Dec 17–31, 2026. Vendor Elo claim (+14 places vs FLUX 3, above Nano Banana 2.1) is BFL's own reading — independent check: Artificial Analysis ranks it **#7 text-to-image / #8 image editing** (dev.to, Dec 2026). Not open-weight; Image Studio + BFL API. |

## 8. Universal negative set (adapt to the model's negative handling in §7)

```
plastic skin, airbrushed, smooth skin, symmetrical face, CGI, 3d render,
illustration, cartoon, anime, painting, oversaturated, HDR, flawless, beauty filter
```

For FLUX: convert this list into positive exclusions inside the prompt prose (e.g. "unretouched skin with visible pores, no beauty filter, no CGI render look").

## 9. Pre-ship check (stills)

Run the photo checklist in `../core/quality-control.md`: one light source explains all shadows/highlights/catchlights · skin texture uneven · hands (count, joints, contact) · signage legible-or-blurred, never almost-readable · frame edges carry grain/softness · passes at thumbnail AND at 100%. Finish grain/CA/vignette as a deterministic post pass, not by re-rolling generations.

---

## §8 (2026-11-30) — Model notes: set generation, group variation, natural skin

- **Kling Image 4.0** (Kling AI, launched Nov 23, 2026 — GlobeNewswire): photographic-realism image model, native 8K, legible text up to ~2,000 characters, and **set generation — up to 10 cohesive images from one prompt** with consistent style and subject identity across varied framing/angles. URI use: this is the stills equivalent of the consistency lock — generate character/scene **sets** from one brief instead of re-prompting per image, then bind video work to the set (see video-generation §11, technique 2). Its group portraits deliberately vary faces, ages, body types and poses — the anti-same-face behaviour URI's crowd guidance asks for; state the variation explicitly in the brief anyway.
- **Seedream 5.5** (ByteDance, Nov 9): release emphasis on **more natural skin** and sharper text — a candidate when the skin block is the critical dimension; validate against the QC skin checks before adopting.
- **MiniMax H3-Image** (Nov 11): open weights, native 4K in ~10 s, up to 16 reference images, ranked #1 among open-weight models on Artificial Analysis for both text-to-image and editing (via vendor/press citation — re-verify in the December pass). The current default recommendation when a local/open pipeline is required.
