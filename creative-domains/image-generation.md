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
| Midjourney V7 | Natural-language sentences, not keyword lists. Formula §1 + parameters | `--style raw` always for photos; `--s` 0–200 for realism (portraits 50–100; `--s 0 --style raw` = grain/analog feel); `--ar` 4:5 portrait, 3:2 street | **2026-12-08 refinement — V7 reference, draft and wording rules (DigitBin + Opten, both read in full today):** **`--oref` (Omni Reference) replaces `--cref` in V7** — `--cref` is removed and does nothing if copied from a V6 prompt; `--oref` carries content + style (use `--sref` for style-only transfer, `--sw` 0–1000 for its strength). **`--ow` (Omni Weight) 0–100:** 100 locks the character/object tightly (use 100 for product shots that must stay identical across scenes); 70 leaves room for the prompt to shift expression or lighting while the face stays recognisable. **Draft Mode is the stills draft-first loop** (video-generation §13's video equivalent): test every new prompt in Draft until composition and lighting look right, then pay for the standard render — **cost/speed figures conflict between the two sources, documented not resolved (policy §2): DigitBin says one-tenth the GPU cost at 5× speed; Opten says 0.5× cost at 10× speed. Both agree Draft is much cheaper and faster and is not for finals (lower quality).** **Opening words carry maximum weight** — V7 processes tokens sequentially, so the subject goes in the first sentence; "Beautiful cinematic photo of a woman" fails because the subject is third and style stole the weight. **Quality-word spam burns positional weight** — "beautiful, stunning, 8k, detailed, masterpiece" at the start of a prompt is useless noise; replace it with concrete photographic anchors (lens, film stock, light source). **Do not fight `--s` against `--style raw`:** high `--s 500` + `raw` pull in opposite directions; photorealism combo is `--s 25–100 + --style raw` (product shots `--s 25–75 + --style raw`). **`--chaos` 0–20** gives useful variation in V7 (in V6 it felt unpredictable) — four outputs read as four takes on the same shot. **Personalization (`--p`) is on by default** in V7. **Write prompts in English** — V7 is optimised for English and other languages perform noticeably worse. **Version status:** V7 is the default as of May 2026; **V8.1 exists separately** and requires a Global V7/V8 Personalization Profile — it is not the default, so brief V7 unless the job needs V8.1. **2026-12-13:** V8.2 was the default Jul 24–Dec 8, 2026; **V9 is the default since Dec 9, 2026** (new row below). The V8.1 profile note above predates both — re-check the V7/V8 profile mechanism before briefing V8.1. |
| Midjourney V8 | Same natural-language formula as V7 (§1) + the parameters below; V7's `--s 25–100 + --style raw` photorealism combo is untested on V8 — re-test it before briefing it | V8.0 alpha **Mar 17, 2026** (alpha.midjourney.com); V8.1 **Apr 14, 2026** (default Jun 10); V8.2 **Jul 24, 2026** (default until Dec 8, 2026, when V9 replaced it — new row below). (Added 2026-12-12 from geeky-gadgets, updated Dec 6, 2026, read in full; **2026-12-13 correction:** the Dec 12 row's "launched Dec 2026, alpha website only" was wrong — the alpha was March 2026 and V8.2 was the default Jul 24–Dec 8, 2026. Corrected against Midjourney's own Version help article via aiformortals, read in full today; Midjourney's own release notes still not read directly, flagged.) **~5× faster** than V7; **native 2K output via `--hd`**; **`--q 4`** coherence mode for complex scenes; **much better short-text rendering** — quote the text (a bandana reading "woof woof for the boys" rendered almost perfectly in most takes) — but longer passages still produce gibberish, so keep on-image text to short phrases and check every word. **Relax mode was unavailable at the alpha launch; a later update switched it on for Standard/Pro/Mega subscribers** (the Dec 12 "not yet available" note was alpha-stage only — see the 2026-12-13 note at the end of this row). **Style references and mood boards cost 4×** (slower and pricier) — run repeated `--sref` variations sparingly. **Treat `--hd` as a new image, not an upscale:** in a same-seed test the HD version looked very different from the standard one — inspect it as its own take. **Fixed seed + small prompt change** holds composition (~94% similar in the dress test) — the cheap consistency trick for variations. V7 personalization profiles and `--sref` carry over; personalization is now a grid of images, not ranked pairs; Midjourney recommends personalization or raising `--stylize` to 1,000 because the default aesthetics are unfinished. **Brief V7 for production stills until V8 leaves alpha** — V8 is the faster, better-text option for drafts and text-bearing images. **2026-12-13 — V8.2 Edit Model + parameter corrections (aiformortals, read in full; Midjourney's own update posts as cited there):** V8.2's **Edit Model replaces Omni Reference, Character Reference and Retexture** — edit by typing instructions, make a new image from up to four reference images at once, inpaint one area or outpaint the canvas, all while keeping personalization, moodboards and srefs. **Do not copy V7 reference flags into a V8.2 prompt: `--oref` and `--cref` are rejected on V8.2**, and the old `--q` parameter and `::` double-colon prompt weights do not work either. V8.1 brought back image prompts and image weights, added a prompt shortener that kicks in when a prompt runs over the length limit, and updated Describe so its prompts match V8's style. |
| Midjourney V9 | Write the full prompt — the 4× length ceiling means subject, setting, light, composition AND on-image copy can all fit in one pass; stop cramming. For a crowded scene, an image with copy, or a fixed layout, add `--thinking` (first-pass, not a rerun). Put real copy in the prompt and quote it — V9 holds paragraph-length text and simple diagrams. Use the web prompt bar's live preview to draft: type and watch the preview shift, don't batch blind. Upscale the keeper with the new 4K upscaler, not a re-roll | **Default since Dec 9, 2026** (announced on Midjourney's official X account at 20:19 UTC the same day; added 2026-12-13 — jiazhuangai read in full, cross-checked against BlockBeats, Techcyy, dev.to and AGI Pulse; Midjourney's own updates page and Version docs sit behind Cloudflare and were not fetched directly, flagged). **Prompts up to 4× longer than V8.2**, closer prompt following, small objects and fine textures less likely to smear. **Text is the visible win:** paragraph-length copy inside images and simple diagrams hold together — posters, covers and titled thumbnails no longer need a Photoshop pass for the headline; test it once with a real paragraph of copy, that is where V8.2 fell apart. **Live preview** in the web prompt bar redraws as you type (web only — no statement about Discord). **`--thinking`** joins the first pass — add it or tick Thinking in the Image menu for crowded scenes, copy-heavy images and fixed layouts; Midjourney publishes no separate GPU cost for Thinking, so do not leave it on by default. **Cost:** a 2048px HD image now costs **2 GPU minutes** (was 1.3 on V8.2, ~54% more); the new **4K upscaler** takes SD images up 4× and HD up 2×, both landing at 4096px, at **2.5 GPU minutes** each — Basic's 200 fast minutes cover ~100 V9 HD images (was ~150 on V8.2). **The edit-model trap (the row most people will miss): V9 has no edit model of its own** — prompt-based editing, outpainting and expand on a V9 image all run through the **V8.2 Edit Model** (refreshed alongside V9, steadier faces/characters) and the result is a **V8.2 image**. Do not hand a client a "V9 edit" — label it V8.2. **Not supported yet on V9: Omni Reference (character lock is broken on V9), Niji, Turbo.** One-way tiling: `--tile x` / `--tile y`. Fallback: `--v 8.2` or the Settings Version dropdown; legacy.midjourney.com still works. **Briefing rule:** V9 for generation — especially text-bearing and detail-dense stills; V8.2 for anything that needs Omni Reference, Niji, Turbo, or editing. Lapsed subscribers get 25 free images on login (per Midjourney's Dec 9 X post). |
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

---

## §10 (2026-12-08) — The stills fix ladder; face-preserving edits; texture-to-framing; text rule; modest apertures

*Sources: QuestStudio, "Make AI Images Look Real: Skin, Hands & Lighting (2026)" (read in full 2026-12-08); Visiora, "Anti-AI-Look Prompting: Realism Techniques" (Chapter 6, published May 18, 2026, updated Aug 18, 2026; read in full 2026-12-08). These extend §4 (skin/hands blocks), §5 (composition), §8 (negatives) and `../core/quality-control.md` §8 (repair-vs-regenerate, video-framed) — they do not replace them.*

- **The stills fix ladder — edit, retry, regenerate, reframe, in that order.** Do not regenerate a strong image because one local detail failed, and do not spend ten edits rescuing a scene whose perspective, anatomy and lighting are all broken:
  1. **Edit locally** when one region is wrong but identity, composition and light already work (mask the region; see the face-preserving formula below).
  2. **Retry one prompt variable** when the same single failure appears across otherwise acceptable variations.
  3. **Regenerate** when subject identity, body structure, object geometry or light direction is broadly inconsistent.
  4. **Reframe the shot** when the brief forces a known weak condition — tiny detailed hands, overlapping jewellery, several faces, readable packaging text. For hands specifically: cropping to shoulders-up solves many failures; if hands must show, use a medium shot with the hands closer to the camera.
  - **Label each retry by the one variable you changed** (skin, light, crop, hand pose, text) and keep the original prompt. **After three controlled retries with the failure unchanged, switch model or editing method instead of adding more adjectives** — the failure is structural, not a wording problem. This is the stills counterpart of QC §9's take-budget rule and QC §11's 20-attempt rule.
- **Face-preserving edit formula.** An editing prompt has two jobs: lock the approved identity and define the limited change. Without that boundary the model may "fix" plastic skin by inventing a different face. State what must remain, what may change, and where the change is allowed — name the features and regions that must stay unchanged:
  > *Edit the uploaded portrait only. Preserve the person's recognizable identity, facial proportions, eye shape, nose, mouth, jawline, skin tone, age, expression, hairline, and camera framing. Change only the skin rendering: restore natural tonal variation, subtle pore detail, fine facial hair, restrained highlights, and believable shadow transitions. Keep existing freckles and distinctive marks. Do not reshape the face, whiten teeth, enlarge eyes, smooth wrinkles away, or apply a beauty-filter finish.*
  - When an edit keeps changing identity, **shorten the creative description and strengthen the preservation sentence**. When only one cheek or forehead region is wrong, use an editor with a **local mask** instead of asking the model to reinterpret the whole portrait. (Model-agnostic version of the FLUX 3.1 mask-based editing in §7.)
- **Texture-to-framing rule — match the texture demand to the shot scale.** A tight beauty portrait can demand pores and fine hairs; a waist-up lifestyle image should ask for "natural skin texture" without demanding macro detail. If every pore is visible from across a room, the image reads as processed, not photographed. This is the framing-side twin of §4's rule that pores fade in shadow and distance.
- **Text rule — generate textless, add text in the editor.** Bad text is one of the most common failures and the cheapest to avoid: if the image does not need text, say `no text, no logos, no watermark, no signature`. If it does need text: keep it to **1–4 words**, simple sans-serif font, on a flat surface with high contrast, correctly spelled — and still expect to fix it in an editor. Default workflow: **generate the image without text, then add the text in Canva or your editor** — real typography beats generated lettering every time. (Extends §9's "signage legible-or-blurred" check with the production workflow.)
- **Modest apertures — f/4, not f/1.4, for documentary realism.** Excessive bokeh is an aesthetic default, not a photographic one: most real photographs keep the background legible. Documentary realism block: `35mm at f/4, ISO 800, handheld, background legible rather than blurred, mild sensor grain, honest colour with no grading`. Reserve f/1.4–f/1.8 for the portrait briefs in §6 that genuinely need subject separation.
- **Do not stack flattering conditions.** Golden hour + rim light + a glowing background is three impossible things at once, and the brain notices even when the viewer cannot articulate why. One motivated light source, stated with "no fill, no rim" where the studio look must go — the "no fill, no rim" clause is doing real work.
- **Grain does not rescue plastic skin — fix the fault first, then finish.** Grain on top of plastic skin still reads as synthetic. The §9 finishing pass (grain/CA/vignette) comes after the skin, light and anatomy are right, never instead of them.
- **Imperfect composition, specified.** Extends §5's "slightly imperfect candid framing": ask for the subject a little low in the frame, one object partly cropped at the right edge, a horizon not quite level, and one untidy background element that does not match (a cable, a mismatched chair, a half-open drawer). The clause that undoes the staged look: *"nothing arranged for the camera."*
- **Negative-set additions (extend §8):** `over-sharpened, excessive bokeh` — over-sharpening is detail applied evenly across the frame; the fix in prose is "soft falloff away from the focal plane". Keep negative lists short and targeted at recurring artefacts; a thirty-term inherited list constrains the model in too many directions and produces flat, cautious images.

---

## §11 (2026-12-11) — The deliberate-imperfection kit: spoil the photo on purpose

*Source: SYNTX.AI, "12 Prompt Details That Remove the AI Plastic Look From Fantasy Images" (Medium, published Dec 10, 2026; read in full 2026-12-11; the four worked prompts were tested by the author on Nano Banana 2). These extend §4 (skin/material blocks), §5 (composition) and §10 (fix ladder, modest apertures, imperfect composition) — they do not replace them. The article is fantasy-framed, but every rule below applies to any still that reads too clean.*

- **Spoil the exposure on purpose — one or two faults per scene, never the whole list.** A model tries to show you everything; a real photo rarely does. Pick one or two from: `blown highlights`, `crushed shadows`, `underexposed frame`, `overexposed areas`. A creature against the sun takes blown highlights + deep shadows; a night scene takes slight underexposure. The fault must match the scene's light — an underexposed frame in bright daylight reads as a mistake, not a photograph.
- **Optical flaws need a bright source — and never stack them.** `lens flare, vignette, chromatic aberration` only earn their place when the scene has a bright light source (sun, spotlight, fire, lightning, backlight). Stacking every optical effect at once produces a Photoshop demo, not a photograph. One flaw, motivated by the light, beats three unmotivated ones. (Pairs with §10's "do not stack flattering conditions" — the same discipline, applied to flaws instead of beauties.)
- **The accidental-observer effect — the photographer was not supposed to be there.** Instead of a composed frame, ask for the viewpoint of someone who caught the moment by accident: `observer's viewpoint, shot through a window, view through a doorway, hidden camera, telephoto perspective compression, the person doesn't notice the photographer, partly blocked foreground, blurred foliage in front of the lens`. This is the strongest single move in the kit for subjects that otherwise turn into posters (creatures, heroes, fantasy scenes): a partly blocked foreground + a subject unaware of the camera + telephoto compression reads as a moment caught, not a scene staged. (Extends §5/§10's imperfect composition — same family, different mechanism: the composition is imperfect because the photographer had no time to compose.)
- **Freeze the motion, not the pose.** A character mid-action who looks posed for the camera is a classic AI symptom. Ask for the motion to be caught, not held: `motion blur, caught mid-movement, rear-curtain sync, panning shot` — or the simpler `a candid shot taken mid-motion, slight blur on hands and clothing`. For battle, sport, dance and animals this beats a razor-sharp character in the middle of chaos. (Stills twin of video-generation §16's frame-rate rule: motion needs blur to read as motion.)
- **Name the genre, not the style.** Naming a shooting genre rebuilds the whole image instead of decorating it: `documentary photography, reportage photography, editorial photography, behind-the-scenes photography, street photography, nature documentary style`. A bare fantasy scene becomes a photo of an unusual event once it reads as reportage: `a female warrior on a battlefield, reportage photography, shot by a war photographer, 35mm lens, harsh daylight, dust in the air, motion, imperfect composition`. Use one genre per image; the genre is the brief, the camera and light are its consequences.
- **The 4–7 dosing rule — never copy a whole list.** Choose a base scene, then add **4 to 7** characteristics from this kit that suit it. Fewer and the image stays plastic; more and the faults fight each other (a blown-highlight + crushed-shadow + flare + vignette + grain + motion-blur frame is a filter demo). The stress test: generate the plain version first, then add grain, a wrong exposure, reportage light and a random angle, and compare the two — the difference is usually easy to see.
- **Close and medium shots hold realism; wide fantasy frames slide back into illustration.** The farther the camera is from the character and the more of the fantasy world fits in the frame, the easier the generation is to read as concept art. For fantasy realism, prefer close and medium shots; use wide shots for the world, not for the character.
- **Hard flash is a presence device.** `hard flash, harsh light, sharp shadows, backlight, light from behind` — hard flash in particular makes a fantastical scene read as if the photographer stood right there and pressed the button. It is the flash equivalent of the accidental-observer effect: the light itself testifies that someone was present.
- **Name the material a creature is made of.** "Realistic dragon" is not a material instruction. Name the surfaces and how they react to light: `bioluminescent scales, glowing wings, translucent membranes, subsurface scattering, backlit fur, iridescent feathers, wet reptile skin, dust on the wings`. Same principle as §4's material block for people and objects — a creature is a material list with a shape, not an adjective. (Cross-reference: `../materials/` — the surface blocks there apply to invented creatures the same way they apply to leather and steel.)
- **Treat the character like an actor on a film set.** The governing image behind the whole kit: someone who has been working in real conditions and shows it — sweat, dirt, wind, an unplanned angle. If the character has just fought, run, swum or ridden for hours, a porcelain face is suspicious; the skin, the clothes and the framing should carry the same story.
