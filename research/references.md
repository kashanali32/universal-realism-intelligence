# Research References — URI Bibliography

Purpose: the organised bibliography of the sources behind URI's founding release, grouped by theme, so any contributor can verify, re-check, or extend any principle in this repository.

All sources below were read via web research on 2026-11-29 for the founding research pass (see `research-log.md`). One line per source: URL + what it establishes. Inclusion means "used as evidence," not "endorsed" — several are practitioner blogs whose claims are treated as tested craft knowledge, not peer-reviewed science; the research log records which claims are verified, qualitative, or unverified.

---

## 1. The AI look — root causes and tell catalogues

- https://www.raydance.ai/blog/the-ai-look-is-a-training-choice — Establishes that the "AI look" (waxy skin, blurry backgrounds, centred smiling subjects, oversaturation) is largely a product of aesthetic filtering and preference/reward optimisation (LAION Aesthetics, Pick-a-Pic, HPSv2), not a hard model limit; quotes Krea's definition for FLUX.1 Krea.
- https://getimg.ai/blog/why-ai-skin-looks-fake-how-to-make-it-real — Catalogues skin-specific tells: uniform smoothness, waxy highlights, uniformly sharp pores, even tone, symmetry; establishes that over-uniform texture is itself a tell.
- https://medium.com/@azhan77168/why-ai-portraits-still-look-fake-and-what-actually-helps-ec44e7168b4b — Establishes the cluster diagnosis (tells appear together, not singly), multi-scale uneven skin behaviour, materials "without memory," and that upscaling adds plausible pixels, not information.
- https://cloudinary.com/guides/image-generation/how-to-make-ai-images-look-real — General tell catalogue (warped objects, almost-readable text, nonsensical background detail) and baseline realism conditions for generated images.

## 2. Photo realism — prompt craft, cameras, lenses

- https://gptprompts.ai/realistic-ai-image-prompts — Establishes the photographer-brief prompt formula (subject, camera/lens, aperture, lighting, texture) and the bolt-on skin fix; warns against `flawless / 8k / masterpiece` filler.
- https://www.promptlibrary.space/blog/why-ai-images-look-generic-7-prompt-fixes-that-work-across-every-model — Establishes the "prompt as constraint set" principle, the lighting specification format (direction + hardness + Kelvin + shadow behaviour), and named-things-over-adjectives.
- https://artpromptsgenerator.org/photorealistic-ai-art-prompts/ — Focal-length and aperture effect reference and Stable Diffusion syntax for photorealistic work.
- https://taazamind.com/articles/midjourney-v6-photorealism-prompts/ — Midjourney optical-parameter formula (lens, aperture, `--style raw --s 75`, Portra behaviour) and the principle that naming gear tells the model what physical tool captured the image.
- https://www.digitbin.com/midjourney-v7-prompts-realistic-photos/ — Midjourney V7 realism formula and parameter ranges (`--style raw`, `--s` 0–200, portraits 50–100, aspect ratios).
- https://www.promptzone.com/shreya_alvarez/photorealistic-portraits-with-stable-diffusion-xl-5blg — SDXL portrait practice: skin surface vocabulary as the strongest anti-plastic cue, concrete-media negative prompts, CFG 4–7, 25–35 steps, skin LoRA at 0.3–0.5 weight.
- https://insiderllm.com/guides/ai-art-styles-workflows-guide/ — Flux/SDXL checkpoints and settings; establishes that guidance-distilled Flux largely ignores negative prompts, CFG ~3.0–3.8, DPM++ 2M Karras.
- https://civitai.com/models/2168120/instapic-ultrareal-the-authentic-social-media-lora-igtiktok-or-realism-flux-or-zit-or-flux-2-klein-or-krea2-or-minimax?modelVersionId=3388055 — Amateur/social-photo LoRA practice (InstaPic): trigger phrases and strength ~0.8–1.2 for candid phone-photo realism.
- https://civitai.com/models/3033566/raw-smartphone-aesthetic-iphone-snapshot-style — Raw Smartphone Aesthetic LoRA (trained on the author's own phone photos, strength ~1.0) — evidence that dedicated amateur-photo LoRAs can beat prompting alone.
- https://civitai.com/models/3045089/realistic-photo-by-amateur-snapshot — Additional amateur-snapshot LoRA reference for social realism workflows.

## 3. Film stocks and colour behaviour

- https://www.localbanana.io/blog/portra-400-vs-fuji-pro-400h-ai-prompts — Controlled comparison establishing that a film-stock NAME alone is a weak separator in AI prompts, while a full behaviour recipe (skin warmth, highlight behaviour, contrast, shadow colour) separates stocks reliably.
- https://www.robertcreative.com/blog/moss-image-film-camera-prompts — Behaviour recipes and matching negatives for Portra, Ektar, Gold, Superia and related stocks.
- https://visualaiclub.com/guides/film-looks-in-ai-images — Defines the film mechanics to name explicitly in prompts: highlight rolloff, ISO-scaled grain strongest in midtones, and halation around bright sources.

## 4. Video realism — shot structure, motion budget, model behaviour

- https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1 — Google's official Veo 3.1 five-part prompt formula (Cinematography + Subject + Action + Context + Style & Ambiance) and native synchronous audio / phoneme-accurate lip-sync capability.
- https://www.dailytoolbox.org/blog/ai-video-prompt-engineering-guide-kling-sora-runway-2026 — Four-layer directorial prompt formula (subject anchor, chronological motion, camera trajectory, lighting/lens) across Kling/Sora/Runway-class models.
- https://www.moteklab.com/blog/ai-video-prompt-frameworks-cine-i2v-shot — Image-to-video (CINE/I2V) framework: lock look and identity in a still first, anchor language for anatomy/wardrobe/camera coordinates, one gentle motion vector.
- https://dev.to/fahhim/why-your-ai-video-prompts-produce-morphing-hands-and-flickering-faces-and-the-syntax-that-fixes-it-2clb — Establishes the motion-budget rule (one primary motion per shot; secondary motion environment-only) and positive anti-morphing constraint syntax; per-engine quirks (Kling negatives, Runway one camera verb, Luma flicker).
- https://bunkros.com/learning/ai-video-generation/ — Establishes that video artifacts grow predictably with clip length × motion complexity, that models learn pixel statistics rather than physics, and the short-shots-edited-together production discipline.
- https://www.versely.studio/blog/veo-3-1-vs-runway-gen-4-comparison-2026 — Veo 3.1 vs Runway Gen-4 capability comparison: native audio/lip-sync vs silent + post, Ingredients-to-Video consistency, extension drift behaviour. (Mid-2026 comparison — re-verify before relying on versions/pricing.)

## 5. Gaze, blinking, micro-expressions, lip-sync

- https://www.screenweaver.ai/blog/emotion-prompts-ai-video — Establishes that video models do not act on emotion words: write 2–3 agreeing physical tells plus one start→trigger→end change, framed close, 4–6 s; includes a 12-emotion physical-tell table.
- https://domer.io/blog/lifelike-gaze-behavior-ai-video-workflow — Gaze realism workflow: fixations (~0.2–1 s) plus saccades rather than smooth drift; blinks coupled to cognitive beats (sentence/thought ends), not metronomes.
- https://abratabia.com/ai-talking-characters/facial-animation.php — Blink and eye-movement numbers: ~15–20 blinks/min, close ~80 ms / open ~150 ms asymmetry, ~1-in-8 double blinks, eye rotation limits (~±30° H) before the head turns, breathing rates.
- https://interactiveprimer.com/concepts/computer-science/computer-animation/facial-and-learning/lip-sync — Phoneme→viseme mapping: ~40 English phonemes collapse to ~10–15 visible mouth shapes; bilabial /p b m/ closures, /f v/ teeth-on-lip, rounding and jaw-drop groups.
- https://www.numberanalytics.com/blog/art-lip-syncing-techniques-best-practices — Rhubarb 9-shape mouth reference, bilabial-closure QC priority, shapes landing slightly ahead of audio, and coarticulation (blending) vs snapping.
- https://theseanclaude.substack.com/p/the-lip-sync-realism-workflow — Production workflow establishing that lip-sync realism is decided upstream: realism/skin pass on the still → speech animation → finishing pass.

## 6. Camera behaviour — handheld, phone, drone grammar

- https://genvidatlas.com/handheld/ — Handheld realism as two frequency bands: slow body sway ~0.3 Hz plus physiological hand tremor 8–12 Hz; interaction with 24 fps / 180° shutter.
- https://hiapi.ai/en/blog/seedance-2-0-authentic-smartphone-look-prompt — Full Seedance 2.0 smartphone-look prompt: naming the device activates its whole artifact bundle (focus hunt, exposure steps, rolling shutter, native mic audio).
- https://www.shoty.ai/community/blog/seedance-realistic-video-prompts-5 — Hardware specification, mixing front/rear camera registers, and explicit exclusion lists for UGC realism.
- https://lzyprompt.com/prompts/handheld-phone-videos/ — Phone-video formula and behaviours: walking bob, late overshooting pans (camera reacts after the action), exposure blow-out toward windows, filmer's voice/laugh louder than the subject.

## 7. Environments — layers, contact, entropy, aerials

- https://www.naviya.chat/en/blog/ai-environment-realism-prompts — Environment method: think in layers + physical contact + cause-and-effect; a believable prompt explains how the space works, not just where it is.
- https://blog.hailuoai.video/knowledge/ai-urban-scenes-spatial-depth-workflow — Urban three-plane depth hierarchy: dark/high-contrast foreground anchor, interacting midground, background with progressive contrast/detail loss; plane separation by contrast and colour.

## 8. Animation and rhythm

- https://www.joinugoki.com/blog/why-ai-video-looks-fake — Rhythm and easing as realism signals: events on a rhythmic grid, ease-out/ease-in motion, designed sound; constant-speed movement and generic whooshes as cheap-video tells.
- https://invideo.io/faq/how-do-you-stop-ai-from-drifting-into-photorealism-when/ — Animation style-lock method: fixed style anchor in concrete texture words + explicit negative block + style-reference frames (20–64) loaded once.
- https://fewertools.com/recipes/create-pixar-style-animation-with-ai/ — What Pixar-grade 3D actually consists of (ray-traced rendering, hand-keyed animation principles, subsurface scattering, cloth sim, per-shot lighting) and the realistic AI approximation: short consistent shots, one hero character with a character sheet, parallel generation and cherry-picking.

## 9. Web, UI and slides — anti-slop

- https://codexdesign.io/guides/ai-ui-design-tells — The web/UI tell→fix table (purple-blue gradients, glassmorphism, uniform radius/shadow, emoji icons, three identical cards, filler copy, vague social proof) plus late-2026 "second-wave" tells (cream/serif/eyebrows).
- https://www.awesomeskills.dev/en/skill/anti-slop-website-design-anti-slop-web-design — Brief-before-code anti-slop process: subject, character, reference tradition, exact hex palette with a source, niche type, one signature detail.
- https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb — "LLM UI smells": unconstrained models converge on the statistical average page; the motivated-move test for every flourish; context-leakage and fake-status decoration tells.
- https://medium.com/@mohammadriyazuddin494/how-to-stop-your-ai-from-designing-the-same-website-as-everyone-else-9276feefe762 — Art-direction-before-implementation playbook: three distinct named directions as text first, pick one, pin it as a non-negotiable design-system block.
- https://plusai.com/blog/how-to-make-ai-slides-that-dont-look-like-ai-slop/ — Slide slop patterns and a reusable blocklist (consistent type treatment, no eyebrow labels/accent bars, one background + ≤2 accents, no dashboard stat tiles); strongest fix: generate into an existing codified template.
- https://perceptis.ai/blog/how-to-make-ai-slides-that-don-t-look-ai-generated-a-consultant-s-guide-2026 — Action titles as the primary slide fix; argument-first decks; evidence that AI slide tools invent unsupported claims (2 of 6 in their test), requiring a human number-check pass.
- https://www.sitepoint.com/how-to-build-conference-talk-slides-with-ai-without-looking-generic/ — Conference-slide workflow: one idea per slide, layout chosen from content, pacing (hold/build/payoff), ≥ ~28 pt type for rooms.

## 10. Finishing and quality control

- https://www.versely.studio/blog/grain-flare-and-vignette-against-the-ai-sheen — Finishing order (de-flicker → step resolution → camera error → compression last) and the principle "the gap is missing error": grain, vignette, chromatic aberration, motivated flare in physical amounts.
- https://comfy.icu/node/PhotoFilmGrain — Concrete post-pass parameter values (ComfyUI PhotoFilmGrain node): gaussian grain ~0.022–0.025, luminance-dependent grain ~0.1–1.0, CA ~0.3–0.8, halation from ~0.2, vignette ~0.15, adaptive grain 0.8–1.5 for portraits.

## 12. Daily update 2026-11-30 — Sora 2, game trailers, Nano Banana Pro, six-check QC

All sources below were read on 2026-11-30 for the v1.0.1 update pass (see `research-log.md`).

- https://developers.openai.com/cookbook/examples/sora/sora2_prompting_guide — OpenAI's official Sora 2 Prompting Guide: sora-2/sora-2-pro resolutions, duration as an API parameter (4–20 s), Characters API (2–4 s reference clip, max 2 characters), extension using the full clip as context (up to 6× = 120 s), actions in beats/counts, separate labelled Dialogue block, palette anchors, one-change-at-a-time editing, strip-back remedy, ultra-detailed director's-brief template.
- https://superdirector.app/how-to/how-do-you-make-an-ai-video-look-real — Realism guide synthesising official vendor guides (Higgsfield, Kling, Runway, Google, Wan, Fairytale) and Revid's QC framework: three tells/three fixes, input-strength hierarchy (text < image < video-to-video), sound as half of believability, six separate QC checks, motion smoothness >97% vs consistency ~26–28%, CSIS 2024 51.2% human detection baseline.
- https://www.8frame.co/blog/how-to-make-gaming-trailer-with-ai — Tested AI game-trailer workflow (real indie Kickstarter trailer, $32.15 costed): model routing by shot type (Higgsfield Standard / Veo 3.1 / Kling v3), concept stills first, HUD/UI authenticity rule, gameplay-to-cinematic gap, cross-model identity warning.
- https://flockbay.com/blog/ai-game-trailer-maker/ — AI game-trailer guidance citing Valve Steamworks: first Steam trailer primarily gameplay from the player's perspective with HUD visible; AI-generated footage ≠ gameplay; Steam AI disclosure; use AI for the edit, keep the footage real.
- https://aistudio.google.com/models/gemini-3-pro-image — Google AI Studio: Gemini 3 Pro Image (Nano Banana Pro) — identity retention, legible text rendering, 1K native with 2K/4K upscaling, SynthID watermark on all images.
- https://aliteq.com/nano-banana-pro-prompts — Summary of Google's four official Nano Banana Pro guides (read 2026-11-08): [Subject]+[Action]+[Location]+[Composition]+[Style] formula, full-sentence prompts, exact words in quotes for text rendering, give every reference image a job, Google's photorealistic/product/text/editing templates quoted verbatim. (Second-hand for Google's own pages — re-verify against ai.google.dev in a later pass.)

## 11. Detectors and provenance — factual reference only

These sources document how detection and provenance work. URI teaches this so creators understand the landscape and keep required disclosure/provenance intact — never as evasion instructions.

- https://afip.org/guides/ai-image-detection/ — GAN frequency fingerprints vs diffusion artifacts (noise residuals, texture regularity, VAE reconstruction blur); metadata/generator signatures.
- https://www.eyesift.com/blog/ai-image-detector/ — Frequency-domain detection, EXIF analysis, and the generalisation limits of detectors across generators.
- https://arxiv.org/pdf/2510.19840 — Fourier-domain GAN detection study (92.8% accuracy / 0.95 AUC on StyleGAN in-distribution) — study-specific figures; contrast with cross-generator collapse reported elsewhere (e.g. FreqNet at 1.6% on unseen generators, per the founding report's synthesis).
- https://scascan.com/tools/media-signal-analyser/how-it-works/ — Pixel-statistic detection layers: 8×8 patch luminance variance, variance-of-variance uniformity, R/G/B channel distribution checks.
- https://openai.com/index/advancing-content-provenance/ — C2PA Content Credentials: cryptographically signed manifests (device, timestamp, edit history, AI model), SHA-256 claim binding, X.509 signing; limits (stripping proves nothing).
- https://www.jsonhouse.com/posts/synthid-c2pa-explained-2026/ — SynthID vs C2PA explained: pixel/waveform watermarking designed to survive screenshots and re-encoding vs metadata manifests; vendor-tooling requirement for detection.
- https://andrew.ooo/answers/claude-watermark-vs-synthid-vs-c2pa-provenance-2026/ — Comparison of watermark/provenance approaches across vendors (Claude/SynthID/C2PA) as of 2026.

---

## Appendix — v1.1 sources (read 2026-11-30)

- https://aeliavision.com/over-detailed-prompts-guide/ — Aelia Vision, "Over-Detailed Prompts: Fix Overloaded AI Film Prompts": overload = too many major problems at once, not raw length; competing priorities; protect subject/action/setting/mood, leave the model room.
- https://www.pippit.ai/blog/why-long-ai-video-prompts-produce-worse-results — Pippit, "Why Long AI Video Prompts Fail": requirement load; one subject action + one camera behaviour + one readable ending; conflict scan before shortening; cites CVPR 2025 T2V-CompBench on compositional generation difficulty.
- https://creatide.ai/blog/why-ai-videos-ignore-prompts-and-how-to-fix-scene-and-camera-control — Creatide AI: models pattern-match for plausible output instead of executing instructions; four failure modes (changed actions, weak motion, reference-over-text priority, conflict resolution toward the typical).
- https://pixverse.blog/en/tutorials/ai-video-prompt-mistakes-and-how-to-fix-them/ — PixVerse Blog: prompt length as false proxy for control; opening carries most weight; single motion path; cross-model pressure points (drift, ambiguous motion, unstable camera, competing instructions).
- https://hiroska.com/blog/why-ai-video-looks-fake — Hiroska (measured study): 37 generated shots vs 11 shots of professionally shot film (Tears of Steel) on VBench — generated footage cleaner/more stable/smoother than real film; tells split into too-clean vs wrong-fact families; disappearing sixth finger scored as "good motion" by pixel metrics.
- https://dopepics.io/knowledge/what_are_the_common_visual_artifacts_and_technical_issues_in_ai-generated_video.php — DopePics technical survey: diffusion video artifact classes; hair and text as high-frequency failure points; temporal latent window (~8–16 frames) as the structural cause of drift.
- https://www.media.io/video-tips/ai-video-looks-real.html — Media.io: realism hierarchy (believable action > stable identity/geometry > coherent camera/light/material > timing/sound/micro-behaviour > resolution/grain); repair-vs-regenerate table; grain applied once, after edit, matched to camera noise.
- https://techcabal.com/2026/03/12/how-to-tell-if-a-video-is-ai-generated/ — TechCabal detection guide (viewer-side tells): blink/saccade patterns, oversmoothed skin and missing Duchenne markers, lip-sync breakdown on plosives (p/b/m).
- https://ai0.sevensoft.net/blog/ai-video-image-news-november-2026 — AI-0 November 2026 release roundup (updated Nov 14): Kling 4.0 (30 s, 4K, 10 keyframes, 15-input Omni Reference, targeted edits), Gemini Omni 1.2 Flash GA, GPT Image 2.6, Seedream 5.5, MiniMax H3-Image, FLUX 3 Max, Pika H3 Flex.
- https://thebriefscript.com/ai-video-generation-news/ — The Brief Script AI video news tracker (updated Nov 22, 2026): Genie 4 (Nov 18–19), HeyGen Avatar 6 (Nov 17), Gemini Omni GA + Veo 3.1 Preview API shutdown (Oct 22), Seedance 2.5 (Jul 31: 30 s, 30 refs, timestamp editing), Sora API shutdown.
- https://aiveed.io/blog/most-realistic-ai-video-generator — AIVeed realism ranking citing Artificial Analysis Video Arena blind human votes (checked Nov 9–13, 2026): Wan 3.0 T2V Elo 1,175 (#1), Seedance 2.5 I2V Elo 1,161 (#1), MiniMax H3 top-4 both boards. (Second-hand for the arena figures.)
- https://www.globenewswire.com/news-release/2026/11/23/3408138/0/en/kling-ai-launches-kling-image-4.0-with-photographic-realism-and-native-8k-generation.html — Kling AI press release (Nov 23, 2026): Kling Image 4.0 — photographic realism, native 8K, up to 10 cohesive images per prompt, group-portrait variation, ~2,000-character text rendering.
- https://github.com/HiAPIAI/realistic-video-prompting — HiAPI, "Realistic Video Prompting" skill: TRACE framework (Take provenance → Real-world evidence → Acquisition physics → Continuity → Environmental sound); camera-aesthetics reference with event-triggered artifact table; mandatory camera-section exclusions (see the channel ruling in prompt-discipline v1.1.1-A).
- https://github.com/jasonmarkppp/realshot-director — RealShot Director: director + realism-supervisor skill for handheld/DV footage; Timeline Builder with scripted operator reaction delay; Mode F failure taxonomy (P1–P6) with a fixed repair order; Mode E Reverse-Director reference analysis.
- https://github.com/olegspiridonovdev-spec/cinematic-video-skill — Cinematic Video Skill: 12-block shot contract; Beat contract (head → turn → tail); Punctum signature detail; key-to-fill ratios in stops; per-model token ceilings (Veo ~480-token truncation, 260–340-word budget; Runway ~1,000 characters) — practitioner-reported, flagged for re-verification; imperfection quota.
- https://github.com/soul0710/cinematic — Cinematic: 700+ term cinematography vocabulary. Read for completeness; its operational rules duplicate URI's budget/front-loading/conflict-scan rules — nothing added.
- https://github.com/nigo-studio/ai-film-skills — AI Film Skills: video-prompt-director (Seedance 2.5 reference-to-video; craft rules R1–R14 distilled from production retakes — states-not-negations, verbal-reinforcement asymmetry, reference role mapping, audio markup, staged event scripts, blocking by stable objects, geometry coherence) and character-consistency (three-panel character sheet specification).
- https://github.com/DenisHumen/cinema-skills — Cinema Skills: full film-pipeline skill library. Read for completeness; its ai-generation folder is a planned-skills checklist with no written techniques yet — nothing extractable.

## 13. Daily update 2026-12-01 — Sora retirement, Runway Gen-4.5/Aleph 2.0, I2V motion formula, short-form evidence

All sources below were read on 2026-12-01 for the v1.1.3 update pass (see `research-log.md`).

- https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation — OpenAI Help Center (official): Sora web/app discontinued April 26, 2026; Sora API discontinued September 24, 2026; export via sora.chatgpt.com/sunset; data deleted after any final export window.
- https://developers.openai.com/api/docs/deprecations — OpenAI deprecations page (official): lifecycle states; Sora no longer listed as an active model; current deprecation table (e.g. gpt-5 family shutting Dec 11, 2026) confirms the page is current.
- https://spectrumailab.com/blog/veo-3-vs-sora-vs-runway-best-ai-video-generator-2026 — Spectrum AI Labs (updated Nov 28, 2026): Sora shutdown dates verified against OpenAI's pages; Gemini Omni 1.2 Flash GA Nov 5, 2026 (~$0.07/s at 720p, 3–15 s clips, 360p drafts upscalable to 1080p/4K, Omni 1.1 → 1.2 auto-routing Dec 3, 2026); Veo 3.1 GA on Google Cloud until at least May 4, 2027; Runway Gen-4.5 (Dec 1, 2025) + Aleph 2.0; Seedance 2.5 / Kling 4.0 / Wan 3.0 status. Second-hand for Google/Runway's own pages — flagged for re-verification.
- https://www.revid.ai/blog/how-to-make-ai-videos — Revid: TikTok studies (2,377,477-TikTok index, snapshot Sep 15, 2026; 176,367 TikToks with 1,000+ likes, Oct 2025–Oct 2026) — POV 139.9K vs selfie 67K median views; under-40-char speech 122.7K vs 300+ chars 67.7K; AI videos 1.4M avg views vs 661.4K real but 3.9% vs 7.7% like rate; platform AI-label rules (TikTok/YouTube/Meta) with no distribution penalty. Note: the page's prose POV figures (107K vs 48K) conflict with its own table — the table is cited.
- https://www.media.io/video-tips/ai-video-looks-real.html — Media.io (updated Nov 2026): I2V motion-prompt formula (action + environmental response + camera + timing + what stays stable); frame-logically-complete rule (feet + floor for walking); anticipation–action–recovery; hands failure conditions (contact, crossing face, rapid rotation, leaving frame); one material clue for weight; continuity ledger + end-frame/start-frame compatibility; repair-vs-regenerate table; viewing-size test; grain applied once after edit.
- https://picsart.com/blog/how-to-make-realistic-ai-videos/ — Picsart Seedance 2.5 realism guide: five-layer prompt (light / physics / faces / camera / sound, one sentence per layer); settle test for weight ("viewers judge weight by how things settle after they move"); 30 s take needs a timeline/destination; Draft Mode (480p preview, 1080p render of the approved take, same prompt/references/seed); up to 50 references.
- https://lumalabs.ai/news/prompt-realistic-ai-videos — Luma: 5-element prompt formula (duplicative — not added); 3–5 variations per prompt, pick best 1–2 and note what worked (production workflow); emotional trajectory within one shot (concentration → joy); raw AI output is 80–90% finished, the final 10–20% is finishing.
- https://artlist.io/ai/models/runway-ai — Artlist: Runway Gen-4.5 (5/8/10 s clips, 720p, 5 aspect ratios, silent) vs Aleph 2.0 (edits existing footage, 1080p output, prompts up to 1,000 chars). Second-hand for Runway's docs.
- https://macmyths.com/runway-gen-4-5-vs-aleph-2-0-choose-by-video-starting-point/ — MacMyths (Nov 2026, citing Runway product/developer/pricing pages read Nov 14, 2026): Aleph 2.0 up to 30 s at 1080p, 28 credits/s, 56-credit API minimum; Gen-4.5 12 credits/s; Aleph launched with Edit Studio May 21, 2026. Second-hand.
- https://www.imaginary.app/compare/veo-3-1-vs-runway — Imaginary (Nov 2026): Veo 3.1 vs Gen-4.5 specs/prices from Runway research post, developer docs and SDK; Runway's own named Gen-4.5 weak spots (causality errors, object permanence). Second-hand.

## 14. Daily update 2026-12-02 — Veo 3.1 Flow exit, Kling 4.0 verification, Seedance 1.5 Pro, locked-clock capture, Nano Banana Pro re-verification

All sources below were read on 2026-12-02 for the v1.1.4 update pass (see `research-log.md`).

- https://blog.google/products-and-platforms/products/gemini/prompting-tips-nano-banana-pro/ — Google (Bea Alessio, Google DeepMind, Nov 20, 2025; page updated Mar 19, 2026), official Nano Banana Pro prompting guide, read in full: [Subject]+[Action]+[Location]+[Composition]+[Style] formula; camera/lighting/format refinement; reference-role assignment ("Use Image A for the character's pose, Image B for the art style, and Image C for the background environment"); up to 14 reference images per composition (varies by surface); factual constraints for diagrams; brand-look application (drape patterns/logos onto 3D objects preserving natural light/texture); Google's own limitations (small text, data-visual factual accuracy, multilingual nuance, character consistency across edits may vary).
- https://prompt-architects.com/blog/172-how-to-prompt-nano-banana-pro — Prompt Architects (checked against Google's docs Aug 26, 2026): `gemini-3-pro-image` model ID; 14-image split (6 objects, 5 characters, 3 style references); 1K/2K/4K output; semantic negative prompts; step-by-step build order (background → foreground → focal). Second-hand for the reference split.
- https://www.nasdaq.com/press-release/kling-ai-officially-launches-next-generation-kling-40-raising-bar-professional-grade — Kuaishou press release via GlobeNewswire (Oct 16, 2026): Kling 4.0 launched Oct 15, 2026; 3–30 s single pass, up to 10 keyframes, Omni Reference up to 15 assets (10 images, 5 videos, 7 subjects), stereo audio, 4K/1080p/720p, 21:9 ultrawide, 10-bit HDR, three-view sheets / grids / storyboards / wireframes as references, video inputs for performance/action/camera/pacing.
- https://fal.ai/learn/tools/what-is-kling-4-0 — fal.ai (spec table from Kling's release notes): 3–30 s, up to 10 keyframes, 15 references, 4K with stereo sound, 10-bit HDR still on its way; Kling 4.0 Flash in limited early access Sep 28, 2026.
- https://saeedai.com/kling-4-0-launch/ — saeedai Kling 4.0 launch tracker (updated Nov 17, 2026): developer API live Oct 28, 2026; 21:9 ultrawide live; Kling 4.0 Flash fully live; 10-bit HDR at 4K/1080p remains coming soon; ~15 credits/s at 1080p; prompts up to 8,000 tokens.
- https://seed.bytedance.com/en/public_papers/seedance-1-5-pro-a-native-audio-visual-joint-generation-foundation-model — ByteDance Seed Team, "Seedance 1.5 pro: A Native Audio-Visual Joint Generation Foundation Model" (arXiv, Dec 15, 2025): dual-branch diffusion transformer, native joint audio-video generation, millisecond-precision lip-sync across English, Mandarin, Japanese, Korean, Spanish, Portuguese, Indonesian and Chinese dialects, dynamic cinematic camera control, character consistency up to 1080p.
- https://developers.cloudflare.com/ai/models/bytedance/seedance-1.5-pro/ — Cloudflare AI docs, Seedance 1.5 Pro model page: 24 fps, 4–12 s, 480/720/1080p, per-second pricing with/without audio.
- https://docs.myrouter.ai/docs/models/reference-seedance-v1.5-pro-t2v — MyRouter Seedance 1.5 Pro API docs: dialogue in double quotes for audio generation; `camera_fixed` toggle; `flex` offline tier at 50% of online price; first/last-frame support; prompt ≤500 chars recommended.
- https://ai.byteplus.com/ark/region:ap-southeast-1/docs/product-update-announcements — BytePlus ModelArk product updates (Oct 2026 release notes): Seedance 1.5 Pro 1080p + Draft Sample Mode; Seedance 2.5 sample generation mode; draft video task IDs valid 14 days.
- https://www.awesomeskills.dev/en/skill/claude-code-gamedev-pipeline-game-trailer — Awesome Skills, "game-trailer" (updated Nov 21, 2026): Unity locked-clock capture (`Time.captureFramerate = 30`, 1920×1080 JPGs per frame); gameplay camera off, drive `Camera.main`; freeze/script AI; highest quality level; 6 warm-up frames; shot list first (2.5–5 s shots, 4–6 shots, hook in first 3 s, one 2–5-word all-caps caption per shot, 20–30 s total); voices must be heard.
- https://clawhub.ai/vargai/skills/code-game-trailer — ClawHub, "code-game-trailer" (v1.0.4): injected virtual clock for browser/WebGL games, director JSON, headless Chrome 1920×1080 capture, ffmpeg cut on the beat, music normalised to −14 LUFS; role-tested shot shapes (establishing/mechanic/detail/escalation/hero/title).
- https://www.skillhub.club/skills/miskibin-warbell-trailer-maker — SkillHub, "trailer-maker" (Bevy): script actors in-engine, frame-sequence harness (one PNG per frame); clips carry SFX only, music/titles/crossfades in post; timing gotcha — wall-clock elapsed ≠ playback time, use the frame-locked counter.
- https://cirrela.com/best/veo-3-1-after-december-5 — Cirrela (updated Nov 26, 2026; Flow help + Google Cloud model versions re-read Nov 26): Flow retires Veo 3.1 Fast/Quality + Omni Flash 1.1 on Dec 5, 2026; Veo 3.1 Lite stays in Flow; Veo 3.1 on Google Cloud until at least May 4, 2027; Gemini API previews shut Oct 22, 2026.
- https://filmora.wondershare.com/video-editing-tools/veo-3-1-alternatives.html — Filmora: Veo 3.1 Fast/Quality + Omni Flash 1.1 leave Flow Dec 5, 2026; Veo 3.1 Lite stays; Veo 3 shut down Jun 30, 2026; Veo Extend retired Nov 5, 2026.
- https://appfor.ai/tools/gemini-omni — AppFor.ai Gemini Omni page: Omni 1.2 Flash 3–15 s clips; Omni 1.1 → 1.2 auto-routing from Dec 3, 2026; Flow retires Veo 3.1 Fast/Quality + Omni Flash 1.1 on Dec 5, 2026.

## 15. Daily update 2026-12-03 — December re-verification part 3; era lock, score separation, five-panel sheet, take budget

All sources below were read on 2026-12-03 for the v1.1.5 update pass (see `research-log.md`).

- https://nolgia.ai/guides/how-to-make-realistic-ai-videos — NOLGIA, "How to make realistic AI videos" (published Sep 27, 2026, updated Dec 2, 2026; read in full): tested end-to-end Seedance 2.5 short (three shots, 4/3/10 takes, GPT Image 2.6 character sheets) — era lock + anachronism sweep (One World Trade Center in a 1990s scene), five-panel character sheet layout + left/right-edge wording trap, score separation (NO background music in clips; score made separately, ducked under voice), hands restraint in dialogue prompts, phonetic name spelling ("nol-jia"), take-budget rule (2-action shot ≈ 3 takes, 6-action shot ≈ 10), plan-first pipeline.
- https://www.alibabacloud.com/blog/603452 — Alibaba Cloud (official): Wan 3.0 — 30 s single pass, document input (PPT/PDF/DOC/XLS), 480/720/1080p, $0.05/$0.10/$0.20 per second, Model Studio availability.
- https://www.cinemadrop.com/blog/wan-3-0 — Cinemadrop (Model Studio guide, updated Oct 11, 2026): Wan 3.0 specs — 2–30 s, smart duration −1, up to 20 reference files, no open weights, no 4K, audio/text caveat.
- https://docs.b.ai/llmservice/video-models/seedance-2.5/ — B.AI docs (provider documentation): Seedance 2.5 — 30 s, 50 references (30 images + 10 video + 10 audio), 1080p 10-bit, editing/extension parameter rules.
- https://a2e.ai/seedance-2-5/ — A2E (ByteDance release notes): Seedance 2.5 four upgrades — 30 s, 50 references, precise editing, multilingual; reference-clip length guidance (5–10 s sweet spot, from ByteDance's own evaluation); task separation (reference vs editing vs extension).
- https://www.cinemadrop.com/blog/seedance-2-5 — Cinemadrop (ByteDance launch materials, checked Oct 4, 2026): Seedance 2.5 whole-second timestamp prompting (2–3 s per beat); 2.0 prompts with rapid 1-second cuts give glitchy results on 2.5.
- https://sceneos.io/kb/seedance-2-5/ — SceneOS (updated Dec 1, 2026): Seedance 2.5 — 4–30 s, 50-file reference cap, 180-second mode lives in Dreamina only, not the API.
- https://www.brianpdean.com/minimax-h3-guide — Brian P. Dean (MiniMax official docs only, checked Nov 2026): MiniMax H3 specs — 4–15 s, 768p/2K, 24 fps, 32 kHz stereo, omni-reference limits.
- https://morphic.com/resources/models/minimax-h3 — Morphic: MiniMax H3 (Hailuo 3.0) — 5–15 s, up to 2K, 24 fps, stereo audio, Highspeed/Lite tiers, reference limits (9 images, 3 video, 3 audio).
- https://rits.shanghai.nyu.edu/ai/minimax-releases-h3-2k-video-with-native-audio-open-weights-promised/ — NYU Shanghai RITS: MiniMax H3 released Jul 30, 2026 — 2K, native stereo audio, omni-reference, instruction-based editing, motion transfer, open weights promised.
- https://sceneos.io/kb/flux-3-max/ — SceneOS (Nov 21, 2026): FLUX 3 Max — 5–20 s, 720p/1080p, keyframes-to-video (up to 10 images pinned to exact frames of a 24 fps timeline), sound switch off by default, temporarily unavailable in SceneOS since Nov 6, 2026.
- https://clipversus.com/compare/flux-3-max-vs-kling-4-0/ — ClipVersus (Nov 23, 2026): FLUX 3 Max vs Kling 4.0 — official specs marked (live Oct 19, 2026, fal API-only, $0.17/s 720p / $0.29 1080p list after promo ended Nov 22, 2026; 1,139 Elo I2V, tied #1, preliminary).
- https://www.layer3labs.io/guides/gpt-image-2-6-explained — Layer3 Labs (OpenAI changelog + model pages, Nov 2026): GPT Image 2.6 Flare vs Sunburst — Nov 4, 2026 release, complexity setting, animated GIF + SVG output, gpt-image-2 shutdown Feb 10, 2027, token rates ($5/$8/$30 per 1M).
- https://aiwiki.ai/wiki/gpt_image_2_6 — AI Wiki (Nov 26, 2026): GPT Image 2.6 — Flare (fast iteration, ~6 s at low quality) vs Sunburst (detail, edit consistency), ChatGPT Images 2.6, 50% faster generation.
- https://dailytech.ai/gpt-image-2-6-sunburst-flare/ — DailyTech (Nov 5, 2026): GPT Image 2.6 — complexity low/medium/high (high default), image markup on the API, GIF output on generation only.
- https://llm-stats.com/blog/research/gemini-omni-1-2-flash-launch — LLM Stats (Google pricing-page check, Nov 5, 2026): Gemini Omni 1.2 Flash GA Nov 5, 2026 — $12.00/1M video output tokens (~$0.07/s at 720p), 3–15 s, Interactions API only.
- https://www.datastudios.org/post/gemini-omni-1-2-flash-vs-gemini-omni-1-1-flash-comparison — DataStudios (official pricing page verified Nov 9, 2026): Omni 1.2 vs 1.1 — token rates, per-resolution prices, 15 s clips, extension caps (30 s API / 40 s Cloud), Dec 3, 2026 auto-routing of 1.1 calls to 1.2.
- https://dev.to/ishank-dev/gemini-omni-12-flash-generates-and-edits-15-second-videos-in-the-gemini-api-for-007-a-second-3p1p — DEV (live API test, Nov 2026): Omni 1.2 Flash — no free tier (0 RPM/RPD, 429 on free tier), Dec 3, 2026 auto-routing date, Interactions API, audio references behind allowlist.
- https://www.datacamp.com/blog/gemini-omni-1-2-flash — DataCamp (Nov 2026): Gemini Omni 1.2 Flash — 3–15 s, first/last frame 3–10 s, 360p/720p/1080p/4K, ~$0.07/s at 720p, no free tier.
- https://medium.com/@info.booststash/most-realistic-ai-video-generator-in-2026-a2db8d9cd860 — Medium (Dec 2026): six-model realism comparison (same wet-street shot) — Higgsfield Cinema Studio 4.0 (Aug 12, 2026): camera body/lens/aperture/move/lighting as settings, Genre/Era/Tempo, 50+ palettes, Emotion Wheel (8 emotions), Soul ID. Second-hand for Higgsfield's own post — flagged for re-verification.
