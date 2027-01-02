# Changelog

All meaningful changes to Universal Realism Intelligence are recorded here. Format follows Keep a Changelog; versions follow the policy in `updates/update-policy.md`.

> **Entry template (from v1.1.21):** every release groups changes under **Added** (new techniques/modules/pages), **Improved** (existing content made better), **Fixed** (corrections, with source), **Removed** (only exact duplicates or proven-wrong content, per update policy §2) and **Research** (sources read, re-verifications, open questions). Historical entries keep their original wording.

## [1.6.19] — 2027-01-02

### Added
- Mover/response split, trusted-keyframe memory and chunk direction in `creative-domains/video-generation.md` §35: ASTER (arXiv:2612.49319, Dec 30 — closes Jan 1 watch item) prescribes the mover as point-level 3D motion + camera geometry and predicts downstream physical effects; brief mover path and response list separately, process-QC the contact frames (mark must follow tool route; 73% vs 17% contact grounding, authors' evaluation). WorldBind (arXiv:2612.47186) hybrid surfel + historical-keyframe memory: trusted keyframes read-only, consistency-gated write-back, seven-cycle revisit probes, Base 50-step vs Fast 6-step honesty. YiMu v1: one instruction per 17-frame chunk with pauses as explicit beats, inputs-as-locks vs instructions-as-verbs, ~140 GiB/MiniMax-licence honesty.
- Hand-reliability QC in `human-realism/movement.md` §13: SignDiT (arXiv:2612.47450, Dec 29) — plausible body motion still corrupts meaning-carrying hands; score hands separately at full resolution, name palm orientation/relative depth/occlusion order, one-factor counterfactual repair; BLEU/signer-preference figures scoped as authors' benchmarks.
### Research
- Sources read in full: ASTER arXiv abstract, WorldBind project page, YiMu-v1 model card, SignDiT arXiv abstract; logged in `research/references.md` §44 and `research/research-log.md`. Real/Fake Moss skipped (primary unread — watch); Seedream 5.6 leak skipped (unreleased); listicles/roundups skipped.


## [1.6.18] — 2027-01-01

### Added
- Space+time reshoot + attribute-leak QC in `creative-domains/video-generation.md` §34: Spacetimer (arXiv:2612.47338, Dec 29; weights Dec 31) — camera path and time map as separate dials, anchor-video/depth-token correspondence instead of explicit parameters, 81-frame 480p/no-audio limits, no invented in-between frames, revealed-region invention QC, FAIR non-commercial + gated-builder honesty; LiveHuman-Omni (arXiv:2612.42025, Dec 25) — every reference owns one attribute and must not donate others, per-character face/voice/turn assignment audit independent of quality, quality-vs-identity trade-off with preview-select, authors'-benchmark figures scoped.
- Render passes in / EXR passes out in `creative-domains/image-generation.md` §21: byvfx ComfyUI workflows (Dec 20, MIT) — depth/line/RGB-mask passes with per-region surface prompts (depth 0.94 / line 0.89 starting knobs, fixed-seed tuning), still → seven 32-bit EXR passes (SAM 2.1 + colour-keyed garbage-box mattes for thin parts), relative-depth/8-bit-highlight honesty, `OPENCV_IO_ENABLE_OPENEXR=1` pre-launch trap.
### Research
- Sources read in full: Spacetimer arXiv abstract + facebook/spacetimer model card, LiveHuman-Omni arXiv abstract, byvfx README; logged in `research/references.md` §43 and `research/research-log.md`. NVIDIA ASTER skipped (release-date conflict, no benchmarks, primary unread — watch item); leaderboard roundups and listicles skipped.

## [1.6.17] — 2026-12-31

### Added
- MAGI-2.5 reference budget + tested Muse Video 2 performance direction in `creative-domains/video-generation.md` §33: MAGI-2.5 (Dec 30) 70 references with 30 s combined video/audio caps, ¥0.5/output-s + reference/batch arithmetic, agent-caller claim flagged unbenchmarked, open weights still MAGI-2 only; Muse Video 2 20-clip test — emotion as stillness + ordered micro-actions, cause chains with starting state, mood-word amplification vs boring-light/deep-focus fix, "only light" surface list, ~10 s sweet spot, 2–3 words/s, line-once, 0.5 s cut slack.
### Research
- Sources read in full: Poixe AI MAGI-2.5 report, Fliki Muse Video 2 tested guide, VVAVE FLUX 3.1 report (read, not added — conflicts with existing FLUX 3.1 coverage, primary unread); logged in `research/references.md` §42 and `research/research-log.md`.

## [1.6.16] — 2026-12-30
### Added
- MAGI field routing + visible-cue triggers in `creative-domains/video-generation.md` §32: MAGI-2 open weights (Dec 28) + MAGI-2.5 API guide close the §7 arena-only flag — `image_urls` (point in time, only-media) vs `reference_*` (attribute source), one job sentence per file, camera/dialogue triggered on visible cues with two-frame QC, one-timeline timed score for joint audio, quantized-audio speech fragility (0.489→0.981 protected), open≠hosted≠commercial honesty (720p cap, 8×240 GB bf16, non-commercial licence).
- Loop/camera probes in `creative-domains/animation-and-games.md` §A9: GIFGen-Bench (arXiv:2612.44940, 205 cases/16 models) — good frames ≠ controlled motion (fidelity 95.8 vs fixed-camera 25.0; none >68.9 loop continuity), length hurts motion before looks, plan→cut-at-joins→review→one-repair wrapper (+8.1 overall, +11.4 open-weight) bounded by base-model camera drift.
### Research
- Sources read in full: AI Bacon MAGI-2 report, PoYo MAGI-2.5 prompt guide, GIFGen-Bench arXiv abstract + AI Weekly report; logged in `research/references.md` §41 and `research/research-log.md`. SeedDance3/SparkPix/Kling guides skipped as duplicative/covered; detection benchmarks not creator-actionable.

## [1.6.15] — 2026-12-29

### Added
- Model-specific anti-slop benchmarking in `creative-domains/websites-and-ui.md` §8: Slop Bench (1,600 sites, 20 setups × 5 briefs × 5 repeats) — no skill wins everywhere, benchmark against installing nothing on your exact model, one-line layout rule, DESIGN.md only when yours/current (borrowed brand file hurt), tells+cost+invented-claims scored together, mini-bench protocol (checker-only scoring, no human vote — flagged).
- Person-swap preservation in `creative-domains/video-generation.md` §31: Model Jutsu (ComfyUI/MiniMax H3, Dec 28) swaps people from one photo each (≤4) keeping movement/camera/background/sound — mapping sentence, explicit clothes source, 3–4 s test at size 768, verify untouched shots, small-face/build/voice-inheritance limits, consent + licence country check (single practitioner, unrun — flagged).
- Full-duplex avatar QC in `human-realism/speech-and-lipsync.md` §15: Duo 1.2 (Dec 28) listening-while-speaking — interruption/turn-taking/silence/visual-QA tests, dense-sample degradation test instead of four hero stills for "infinite length", 4-step distilled overlay = configuration without benchmarks and requires base bundle, 8-GPU streaming honesty (vendor claims — flagged).
### Research
- Sources read in full: daily.dev Slop Bench README, Model Chief Model Jutsu guide, alfw.ai Duo 1.2 analysis; logged in `research/references.md` §40 and `research/research-log.md`. Generic stills-first guides, Civitai H3 listing, World2Code report and Eleven Lipsync re-coverage skipped as duplicative/covered/no primary read.

## [1.6.14] — 2026-12-28

### Added
- Pygmalion depiction-freeze in `creative-domains/video-generation.md` §30: posters/paintings/statues animate about as often as real subjects (Cosmos 59% vs 57%, Che et al. arXiv:2612.35704, Dec 21); decision settled in earliest denoising steps, so prompt-only freezing is weak — depiction inventory (FREEZE vs ALIVE-BY-DESIGN), freeze routes ranked (early-step anchoring/DRA: 65%→0.6% Wan2.2, 52%→7.8% Cosmos; post composite; surface-naming prompt; shrink/angle/occlude), conjuring-variant QC, mandatory depiction pass (abstract read in full; full paper unread — flagged).
- Identity weight by shot distance in `creative-domains/image-generation.md` §20: PuLID-Flux multi-angle storyboard sheet (SceneHut, Dec 23) — neutral 1024×1024 anchor + verbatim 18–25-word wardrobe phrase, weight/`start_at` table (wide 0.60–0.70/0.10 → close-up 0.88–0.95/0.00), profile rotation trick (pose first, identity delayed to 0.08), contact-sheet QC and colour match before I2V (practitioner source, affiliate links — flagged).
- Checker-argues-back in `creative-domains/animation-and-games.md` §A8: Awesome Video Skills (Dec 26, MIT) decide-before-drawing (one sentence + cliché ban list), voice-first timing, sound from timeline marks (−14 LUFS), measure-then-look gate (28px text floor, 4.5:1 contrast, caption dwell, frozen moments, loudness + contact sheet), determinism render economics (Faceless AI Guide desk discussion checked Dec 28; not run — flagged).
### Research
- Sources read in full: Pygmalion arXiv abstract, SceneHut PuLID guide, Faceless AI Guide Awesome Video Skills discussion; logged in `research/references.md` §39 and `research/research-log.md`. PixRenderer re-coverage, PixVerse V7/H3 listings, MOSS radar items and VideoFX routing skipped as covered/no primary read/not actionable.

## [1.6.13] — 2026-12-27

### Added
- Latent chaining + two-second airlock in `creative-domains/video-generation.md` §29: H3 Motion Context v1.0.0 (Dec 25, GPL-3.0) chains MiniMax H3 clips through the saved latent tail — no VAE pixel round trip, carried audio on the new clip's own timeline; airlock hold with micro-action, contradictions-render-as-unions, carried-head/tail timecode budgeting (dialogue window frames 22–175 / 192-frame example), seam-probe join measurement, audio-first chain decay, 32 kHz trap (primary README read in full; author-tested narrowly — flagged).
- Verify-before-render in `creative-domains/animation-and-games.md` §A7: Bloodshot (Dec 25, MIT, v0.1.0) film-as-deterministic-function-of-time — CPU-verify all frames (clipping/overlaps/pops) before GPU render, approve beat stills, A/B one typed `--set` parameter, picture+sound on one beat grid; pre-1.0 access honesty (primary README + Fervor briefing read in full; not run — flagged).
### Research
- Sources read in full: ComfyUI-H3-Motion-Context README, Camera Not Found + AI Film HQ v1.0.0 reports, anomalyco/bloodshot README, Fervor Creative AI Dec 26 briefing; logged in `research/references.md` §38 and `research/research-log.md`. Kling 4.5 board-#1, Nano Banana 3/Muse Image 2 guides, MiniMaxH3-Studio radar and general-LLM releases skipped as already covered/not actionable.

## [1.6.12] — 2026-12-26

### Added
- Structure-first rendering in `creative-domains/video-generation.md` §28: PixRenderer (NUS Show Lab et al., arXiv Dec 24, 2026; Apache 2.0 weights) renders finished video from grey-box/depth/skeleton structure — geometry from the draft, look from prompt/reference; neutral draft colours as colour-leak control (39.0% vs 44.5% reported), 25.65 fps headline flagged as unreleased two-GPU engine, reuse-based routing and one-afternoon test (Faceless AI Guide desk report, not run — flagged).
- Flat-to-layered decomposition in `creative-domains/image-generation.md` §19: Ideogram 4.6 Layerize (Dec 22) splits a flat image into background + transparent layers + optional editable text — `editable_text=false` default trap, shadow-ownership prompt, back-to-front rebuild, invented-background QC, 1k/2k caps (official Ideogram docs; pricing second-hand, dry_run quote advised).
### Research
- Sources read in full: Faceless AI Guide PixRenderer report (checked Dec 25, 2026), Ideogram official Layerize API docs (updated Dec 23, 2026); logged in `research/references.md` §37 and `research/research-log.md`. Hyperdream model roundup, Nano Banana 3/Muse Image 2 prompt guides and physics-conditioning abstracts skipped as already covered/duplicative/not yet creator-actionable.

## [1.6.11] — 2026-12-25

### Added
- Long single-take beat sheet in `creative-domains/video-generation.md` §27: PixAI Yuzu Video (Dec 24, 45 s single generation, joint dialogue/music/effects; price/resolution/reference limits unpublished) briefed as five ~9 s beats × four fields, 70–90-word dialogue budget, one-sentence sound hierarchy, verbatim identity repetition per beat, one location/one camera idea per beat, 10→10→20→45 s rehearsal ladder with per-rung cost logging (Faceless AI Guide desk masterclass, not generation-tested — flagged).
- Product lettering three-photo lock in `creative-domains/video-generation.md` §27: front + ~30° + lettering close-up photos, two-part prompt (photo mapping, singularity, invariants, letter-by-letter spelling, then scene/timeline/negatives); one vendor-run Seedance 2.6 clip, name correct every frame, timing-drift/occlusion limits stated; §26 exact-parts split stays the exact-small-print route.
- Out-of-sight state evolution in `creative-domains/animation-and-games.md` §B15: StateFlow (HKU + Adobe Research, arXiv:2612.31529) Space-Time Aware Memory + splicing/revisit training; progression test beside §B12's return test — state must advance by elapsed time while unseen, not freeze or reset; research model, data/benchmark pending.
### Research
- Sources read in full: PixAI Yuzu announcement (Dec 24, 2026), Faceless AI Guide beat-sheet masterclass (checked Dec 25, 2026), Louis Chi/RefVid Medium test (Dec 25, 2026), StateFlow project page (Dec 2026); logged in `research/references.md` §36 and `research/research-log.md`. Generic prompt/image guides, Muse Video 2 comparisons, GPT-Ada follow-ups and CEVR re-coverage skipped as duplicative/already covered.

## [1.6.10] — 2026-12-24

### Added
- Code-built editable scenes in `creative-domains/animation-and-games.md` §B14: OpenAI GPT-Ada (Dec 23, Voyager-only) builds characters/environments/camera as independently editable code/3D elements — revise one element, keep the approved shot; brief physics as simulation (forces, material parameters, emergent moment); access honesty, no production critical path.
- Reference-photo omission inheritance in `creative-domains/image-generation.md` §18: unnamed wardrobe/accessories inherited from the start photo 5/5, unnamed products brand-filled — restate replacements, "plain" prefix, three located identity anchors, restart edits from the start photo (VyneCraft test, Dec 24; single-run, vendor-scored).
- Two-pass QC in `core/quality-control.md` §15: prompt compliance vs photo plausibility scored separately, geometric mirror check, stray-print scan, set-level light consistency, finger+contact count (Novoads four-model test, Dec 23; n=1, vendor-run).
### Research
- Sources read in full: OpenAI "Animating worlds" (Dec 23, 2026), VyneCraft side-by-side test (Dec 24, 2026), Novoads four-model test (Dec 23, 2026); logged in `research/references.md` §35 and `research/research-log.md`. Hermes 1.1 routing, Grok Video 1.5 test, generic realism guides, MCP comparison and Pyramid Flow SD3 skipped as routing-only/duplicative/unspecified.

## [1.6.9] — 2026-12-23

### Added
- Upscale mode arithmetic in `core/quality-control.md` §14: FLUX Video Upscaler V2 (BFL, Dec 22) Precise ≤3× faithful vs Creative ≤5× inventive — 480p→4K (4.5×) is Creative-only, faithful 4K needs a ≥720p source; route by what must not change, budget per megapixel-second of output (≈$17/≈$24 per 60 s at 4K), 60 s/50 MB/13.75 MP/fps≤30 limits, BFL docs lagging partner listings flagged.
- Editable worlds in `creative-domains/animation-and-games.md` §B13: Tencent Hy World 3 (Dec 22) object separation (Composer + Hy3D meshes, rearrange in Blender), white-box layout first, vendor scorecard vs its own threshold (3.07/5 overall, geometry 2.66 below the 3.0 usability line = blockout, not ship-ready), separation/contact/panorama-honesty QC; hosted-only, no weights/API.
### Research
- Sources read in full: alfw.ai FLUX Video Upscale V2 analysis (Dec 22, 2026) and Tested Intelligence Hy World 3 report (Dec 22, 2026); logged in `research/references.md` §34 and `research/research-log.md`. PixVerse V7 press release, Seedance 2.6 arena movement, Suno bundling, generic photoreal guides and Boreal-H3 review skipped as already covered/routing-only/duplicative.

## [1.6.8] — 2026-12-22

### Added
- Persistent-world routing in `creative-domains/animation-and-games.md` §B12: explicit-geometry worlds (World Labs Martel, Dec 21 — voxel layout → 10 m blocks → Gaussian splats with baked light or relightable triangle mesh + PBR; map edits rebuild only the changed part; research exploration, no API) vs streamed worlds (ByteDance Seed-World 1.0 Preview, Dec 16 — steerable real-time video+audio, 60 s/720p cap, MP4 + JSONL input-event log; invite-only). Route by what must survive the camera leaving; QC = return, relight, locality and replay tests + demo-dressing check.
### Research
- Sources read in full: World Labs Martel post (Dec 21, 2026) and Senrama Seed-World 1.0 Preview (Dec 16, 2026); logged in `research/references.md` §33 and `research/research-log.md`. Pika listing roundup, Suno MCP catalogue, Grok Imagine Video 1.5 notes and generic photoreal guides skipped as already covered/not new/duplicative.

## [1.6.7] — 2026-12-21

### Research
- Search-visibility recheck (owner-approved 2026-12-18, due today): Bing sitemap VERIFIED Success — 17/17 URLs discovered, 0 errors/warnings (crawled 2026-12-18); Bing clicks/impressions still 0. Google Search Console sitemap still "Couldn't fetch" / "Sitemap could not be read", 0 discovered, no error detail; resubmitted once 2026-12-21, awaiting Google re-read. GSC Page indexing: 1 page indexed (unspecified), 0 not indexed. Diagnosis in `updates/seo-geo-dashboard.md`: live sitemap valid (Bing parsed it), root robots.txt 404 = no disallow, no noindex — no site-side defect; Google-side delay on a new property. Full indexing remains unconfirmed; no success claimed for Google.
### Fixed
- Version consistency: docs footers, homepage schema `softwareVersion` and `llms.txt` were stale (v1.6.3/v1.6.4); synced to v1.6.7 so `tools/qc/seo_check.py` passes.

## [1.6.6] — 2026-12-21

### Added
- Casting audition + relight test in `creative-domains/image-generation.md` §16: identical-prompt 16:9/2K/no-reference audition across models, eyeline-first setup, three repeatable details, three-size face read (phone-size verb, cover-mouth/cover-eyes disagreement, native-size crease taper), own-portrait relight round with light-moved/face-stayed checks and one-repair rule (CinemaDrop test, Dec 20–21; single tester, default-model bias flagged).
- Photographic harness in `creative-domains/image-generation.md` §17: physical world + photographic camera + memoryless critical eye + best-turn selection for code-rendered stills; harness audit before agent/renderer upgrade; CEVR figures reported with confounds and 3.3–8.9× cost (arXiv:2612.27210 + Harness Hub adversarial review, Dec 21).
- Exact-parts split in `creative-domains/video-generation.md` §26: never ask the video model to draw checkable elements — blank-product generation + corner-track shader label projection + per-frame small-print QC (Imprint GLSL), OSM-data city flyover, ComfyUI-Poser3D aligned control exports (Fervor briefing, Dec 20).
- Kimodo motion library in `creative-domains/animation-and-games.md` §B11: mocap-trained text-to-motion with 0.6B Qwen adapter (~2.43 GB VRAM, author-measured), generate-once/bake-many GLB retargeting for crowds/NPCs; humanoid-only and licence catches (Fervor briefing, Dec 20).
### Research
- Sources read in full: CinemaDrop casting test (Dec 21), Harness Hub CEVR review (Dec 21) + arXiv:2612.27210 abstract, Fervor Creative AI briefing (Dec 20); logged in `research/references.md` §32 and `research/research-log.md`. HappyWan/Runway-roundup/comparison/reseller-changelog coverage skipped as already covered.

## [1.6.5] — 2026-12-20

### Added
- Code-rendered animation directing (GPT-6.3 Astra workflow) in `creative-domains/animation-and-games.md` §A6: five-message director loop (ideas first, ugly full cut, show clips not descriptions, notes + deadline, watch own film), movement-as-physics prompting, subagent real-or-fake judge loop with deadline cap, token/render budget split.
- Name + visible traits rule with evidence in `cinematography/lenses.md`: bare focal-length numbers do not steer image models (Yuan et al., CVPR 2025, via Angarum Media); Kodak 500T/250D/50D trait table; halation prompt with edit fallback.
- Muted lip-read QC in `human-realism/speech-and-lipsync.md` §14: held-out muted word-error protocol with retire-after-one-read discipline, blind-critic warning (metric ≠ believability), measured diffusion lip-sync fixes (alignment smoothing, temporal co-denoising, native-rate render).
### Research
- Sources read in full: wluha Astra guide (Dec 13), Angarum Media cinematic prompts (checked Dec 19), Chernev lip-reader paper (arXiv:2612.05183); logged in `research/references.md` §31 and `research/research-log.md`. Generic realism guides, Eleven Lipsync and Seedance 2.6 coverage skipped as already covered; DreamDrive skipped as outdated (Midjourney V8.2 claim).

## [1.6.4] — 2026-12-19

### Added
- Higgsfield Soul 2.0 (showcased Dec 18, 2026) in `creative-domains/image-generation.md` §15: campaign consistency as three separate locks — Soul ID identity (≥20 multi-angle photos, ~3 min, permission-only), 30+ Curated/Personal Moodboards (style), Soul HEX palette transfer (colour); 1.5K/2K, seven aspect ratios; stills → Cinema Studio handoff. Vendor claims, no independent benchmark in release.
- Xmax X2.2 (launched Dec 19, 2026) in `creative-domains/video-generation.md` §25: real-time edit-reality model (~200 ms live-feed latency, mid-session prompt/reference swaps, 1080p ~$6/hr, Flash 720p ~$3/hr); live-vs-generate routing rule + close-up stress test (logo-under-fold, hair/face detail, gaze transfer). Vendor footage only.
### Research
- Sources read in full: Higgsfield corrected PR Newswire release (Dec 18) and Xmax AI PR Newswire release (Dec 19); logged in `research/references.md` §30 and `research/research-log.md`. Seedance 2.6 global-launch coverage skipped as already covered (§23); generic prompt guides skipped as duplicative.

## [1.6.3] — 2026-12-18

### Added
- Directory listings tracker (`updates/directory-listings.md`): submission routes researched for skills.sh, agentskill.sh, SkillMD, LobeHub, Skillget, MCPInstall, TypingMind, Spiral (skipped, paid), awesome-claude-skills lists. skills.sh listing triggered via verified `npx skills add` install; other submissions pending browser steps, honestly marked.


## [1.6.2] — 2026-12-18

### Added
- Keyword search audit (`updates/keyword-search-audit-2026-12-18.md`): 12 target queries checked; URI not yet in top results; directory/exact-match ranking factors documented with adopt/avoid and rank-up plan.
- FAQ answers for character consistency, anti-AI-slop scope, visual quality control and open-source realism skills; exact-phrase sections on comparison and AI video guide.
- Skills CLI install route listed as untested pending confirmation.

## [1.6.1] — 2026-12-18
### Added
- Master-prompt sections 12/17/18/21/24-27 coverage: evidence status definitions in `research/evidence-policy.md` (Implemented/Tested/Partially Tested/Independently Reviewed/Replicated/Untested/Planned/Blocked/Inconclusive; creator testing is not independent validation); off-page/directory opportunities list `research/off-page-opportunities.md` (nothing submitted, sequencing after indexing verified); indexing-validation table + weekly/monthly/quarterly monitoring cadence + status vocabulary in the SEO/GEO dashboard; `tools/qc/seo_check.py` extended with llms.txt, version-consistency and unintended-noindex checks (PASS re-run); performance measurements recorded in the audit (no Lighthouse score claimed; oversized logo queued honestly).

## [1.6.0] — 2026-12-18
### Added
- Ultimate SEO + AEO + GEO audit (`updates/seo-aeo-geo-audit.md`): already-correct / partial / missing / incorrect / unverified separation with page-by-page metadata table; BreadcrumbList schema on all 16 inner pages; 5 grounded FAQ answers added (guarantee, model-agnostic, prompt-library difference, install, limitations — 12 total, FAQPage schema regenerated from visible content); keyword/topic coverage map (`research/keyword-topic-map.md`, intent coverage only, no fabricated volume); AI crawler policy (`updates/crawler-policy.md`) with explicit robots.txt groups for search, AI-search, user-fetch and training crawlers (training allowed as an open-source decision; no indexing/citation guarantee claimed); repeatable validator `tools/qc/seo_check.py` (sitemap/canonical/title/description/schema/links) — run 2026-12-18: 17 pages, 17 sitemap URLs, PASS.
### Fixed
- Entity inconsistency: modules.html said "28 modules" while README/site say 31 — corrected in meta/OG/Twitter/schema. llms.txt gained current-version + limitations block. Image width/height added (CLS); primary-button contrast fixed (#00a88f → #00705e, ~2.9:1 → ~5.9:1); focus-visible and prefers-reduced-motion rules added.
### Research
- Audit first: crawlability, canonicals, unique metadata, schema, direct-answer guides and llms.txt were already correct and preserved. AI visibility baseline recorded as protocol, NOT RUN. Google sitemap "Couldn't fetch" and Bing Processing remain unconfirmed; indexing unknown and not claimed.

## [1.5.1] — 2026-12-18
### Research
- Search Visibility Validation milestone: Google Search Console URL-prefix property for the documentation site verified via HTML tag (owner Google account); sitemap submitted and resubmitted — Search Console reports "Couldn't fetch" with 0 discovered URLs although the sitemap URL itself loads valid XML live, so processing is pending Google fetch and must be rechecked later. Bing Webmaster Tools: signed in with Google, site imported from Search Console successfully, sitemap imported and explicitly submitted successfully — status Processing, 0 errors, 0 warnings, 0 URLs discovered so far. Indexing status unknown/not yet and not claimed. `updates/seo-geo-dashboard.md` updated with this verified status; no fake success claims (indexed = indexed, pending = pending, untested = untested).

## [1.5.0] — 2026-12-18
### Added
- SEO + GEO parallel track (owner-approved): public fair-comparison page `docs/comparison.html` (evidence-based, README-level distinction, no superiority claim, adopted/converted/avoided from `research/competitor-landscape.md`); `docs/llms.txt` machine-readable project summary with honesty notes; `updates/seo-geo-dashboard.md` separate dashboard with checklist status and monthly monitoring plan.
- Structured data completed: SoftwareApplication on homepage, FAQPage on FAQ, WebPage on pages that had none; Twitter title/description/image tags on all pages; evidence-status (tested vs untested) card on homepage; example-gallery status section on examples page; Comparison added to site nav, docs index and sitemap (17 URLs).
### Research
- Full SEO/GEO audit of the actual site first: canonicals, unique titles/descriptions, OG tags, TechArticle guides, alt text, single-H1 hierarchy, internal linking and robots/sitemap were already in place and were not rebuilt. Google Search Console verification (meta tag live, Verify/sitemap unconfirmed) and Bing Webmaster verification remain pending owner login; indexing status unknown and not claimed. No keyword stuffing, no fake claims.

## [1.4.0] — 2026-12-18
### Added
- Validation framework expansion (`research/validation.md`, substantially rewritten): benchmark objectives and falsifiable hypotheses including the null (H0) and overload/medium/model-dependence hypotheses; new 15-task benchmark matrix covering distinct realism challenges (face, hands, full-body movement, food, product, interior, street, animal, vehicle, UI, document/text, night, rain/wet, crowd, video identity) superseding the earlier overlapping task list (prior runs preserved, not re-labelled); with-URI/without-URI comparison rules (same brief/settings, no cherry-picking, prompt-length honesty); separate image and video protocols with a never-merge-scores rule; anchored scoring rubric with Floor/Reflex/Finish mapping; copy-paste blind-review form; model/run reproducibility metadata (exact version, seed, settings, date, verbatim prompts); separate empty image/video results tables; failed-run documentation; limitations and publication policy (wins, losses, ties and inconclusive all published; benchmark designed to expose weaknesses, not prove success).
- Adapter field boundaries: `adapters/TEMPLATE.md` + `adapters/README.md` now require every Realism Specification field group classified supported / approximated / unsupported per model, with translation losses stated.
- Specification boundaries section in `core/realism-specification.md` §5: no target supports every field; `realism-brief.json` is a transport format, not added support; omission is information.
### Fixed
- Phase 1 hygiene: `docs/changelog.html` v1.3.1 entry carried the v1.1.23 description (mislabelled) and v1.3.0/v1.2.0/v1.1.23 entries were missing — corrected and completed. `updates/version-history.md` was missing v1.3.0–v1.3.2 entries — added. Version references verified consistent at 1.3.2 before bump; unsupported-claim scan of README/SKILL.md/website found no superiority/guarantee claims to fix.
### Research
- No new generation, no new benchmark results; results tables remain honestly empty. Multi-model and character-identity runs still NOT RUN pending owner cost approval. Gate 3 + blind review outstanding.

## [1.3.2] — 2026-12-18
### Fixed
- Website UI issues from the 2026-12-18 validation review (`examples/gallery/ui-review-2026-12-18.md`): responsive breakpoints added to `docs/style.css` and the `website/style.css` mirror — nav wraps gracefully at small widths (480px), tables scroll horizontally under 640px, images capped at `max-width:100%`, smaller H1/padding on mobile. Retested with headless Chrome screenshots at 360/768/1024/1440: no horizontal overflow at any width (360px nav wraps to two rows, max link right edge 333px; benchmarks table scrolls internally). Logo same-origin copy and contrast measurement remain open, honestly noted in the review.
### Research
- Fix-from-failure loop closed for the UI finding; evidence dashboard updated (improvements from failures now includes the applied UI fix). No new techniques, no generation.

## [1.3.1] — 2026-12-18
### Added
- Independent Validation & Working Examples milestone: physical scene audit, independent reviewer scoring and Floor/Reflex/Finish gates applied to the chai-stall A/B images (`examples/gallery/chai-stall-ab/scene-audit-and-review.md`); UI browser review of docs site at 360/768/1024/1440 (`examples/gallery/ui-review-2026-12-18.md`); evidence dashboard (`benchmarks/evidence-dashboard.md`); character-identity and multi-model run sheets, NOT RUN pending owner cost approval (`benchmarks/run-sheets.md`).
### Research
- Honest results preserved: B preferred modestly but unblinded/single-run (not proof); reference-first stages mostly not followed (process failure recorded); mobile nav overflow at 360px found, fix queued. No new generation; no fabricated results.

## [1.3.0] — 2026-12-18

### Added
- **Competitor-adoption upgrade (external competitor audit):** `core/physical-scene-audit.md` (geometry/contact/material/lighting audit + scene report template, universal not Blender-bound); `core/independent-reviewer.md` (fresh-context reviewer, evidence-based review, animation quality gates, one-change-at-a-time); `core/reference-first-workflow.md` (reference analysis → camera/layout → white-model review → materials/lighting → multi-view → comparison → stage acceptance → unseen-view validation); three-tier Floor/Reflex/Finish quality gates in `core/quality-control.md` §13 mapping the 12 dimensions; `examples/gallery/` (index, template, chai-stall A/B entry marked pending owner approval — not proof); character identity lock procedure + shot/temporal checklists in `creative-domains/video-generation.md` §24; browser-based UI audit + redesign report template in `creative-domains/websites-and-ui.md` §7; `adapters/` structure + template (core stays model-agnostic); `research/competitor-landscape.md` (adopt/convert/avoid table, README-level vs verified distinction, star figures as reported in audit only).
- Module count 28 → 31; SKILL.md/README module maps linked.

### Research
- Competitor findings are README-level unless stated; no competitor text/code copied, concepts rewritten in URI terms. New protocols are untested as standalone URI procedures; gallery outputs pending approval; no new benchmark results claimed. Gate 3 + blind review still outstanding.

## [1.2.0] — 2026-12-18

### Added
- **Cross-domain framework evolution (external comparative analysis roadmap):** `core/realism-specification.md` — shared Realism Specification schema + translation tables (image prompt / video prompt / Blender / UI tokens) with worked chai-stall example; `research/evidence-policy.md` — confidence/source-type/tested-status tagging schema, applied to the six laws and core modules (11 tags; coverage honestly partial); `tools/qc/` — executable image QC pre-screen (integrity, dimensions, sharpness/oversharpening, clipping, saturation) with report template and sample output on the A/B test images; `benchmarks/multi-model-protocol.md` — blind multi-model validation protocol (protocol only, no runs yet, results table empty).
- Positioning: "a cross-domain realism framework for AI agents" + central loop (understand → translate → evaluate → identify failures → improve) in README/SKILL.md.

### Improved
- Documentation consistency audit: version references verified consistent at 1.1.23 before this bump; all current refs now 1.2.0.

### Research
- Roadmap mapped against actual repo first: breadth, QC framework, validation protocol and benchmark runs already existed; gaps were evidence tagging, executable QC, multi-model protocol and the translation layer. No benchmark results claimed for new components; Blender/UI translation mappings and most principles remain untested/partially-tested per evidence tags. Gate 3 + blind review still outstanding.

## [1.1.23] — 2026-12-18

### Added
- Dedicated HTML guide pages on the documentation website: `what-is-uri.html`, `how-uri-works.html`, `uri-vs-prompting.html`, `ai-image-realism.html`, `ai-video-realism.html`, `human-realism.html`, `website-ui-realism.html` — direct answer first, method, example, failure modes, module links, sources/limitations, related guides. `docs.html` now links the HTML guides instead of GitHub Markdown.
- `docs/about.html` — About/maintainer page (Kashan Ali), linked in site navigation.
- Structured data: WebSite + Organization JSON-LD on the homepage, TechArticle on guide pages, ProfilePage on About.
- Controlled A/B test protocol documented on the Benchmarks and Examples pages (same model/brief/settings, multiple runs, blind evaluation, publish failures) — protocol only, no results claimed yet.
- Issue moderation: spam policy in CONTRIBUTING.md and `.github/ISSUE_TEMPLATE/config.yml` (blank issues disabled).

### Fixed
- Unique meta description and canonical URL on every website page (previously near-duplicate descriptions, no canonicals); descriptive alt text on logo images.
- `sitemap.xml` now lists all 16 pages with accurate `lastmod`; `robots.txt` adds an explicit `OAI-SearchBot` allow rule (wildcard allow unchanged).
- README "Why URI wins" renamed to "What URI adds"; absolute comparison marks replaced with documented-capability wording and an explicit no-superiority-claim note.

### Research
- No new realism techniques; technical-correctness and content-depth fixes from the round-3 external audit. Still pending maintainer/browser steps: upload `assets/logo.png` + `assets/social-preview.png` binaries (snapshot push is text-only, references currently 404), publish the v1.1.23 GitHub Release, close/report the open spam issue, Search Console + Bing verification (maintainer accounts). Gate 3 + blind review still outstanding.

## [1.1.22] — 2026-12-18

### Changed
- Documentation website moved into `docs/` (canonical copy) because GitHub Pages branch deployment only serves the repository root or `/docs` — `website/` could never be published. `docs/index.html` is now the site homepage; `docs/*.md` guides unchanged and still linked from README. `website/` is a frozen mirror (see `website/README.md`); edit the site in `docs/` only.
- `docs/.nojekyll` added so Pages serves the HTML as-is without Jekyll processing (Markdown guides stay readable on GitHub).
- `sitemap.xml` / `robots.txt` now use the absolute Pages base `https://kashanali32.github.io/universal-realism-intelligence/`.

### Research
- No new realism techniques; packaging fix only. GitHub Pages still needs the one-time maintainer setting (Settings → Pages → Deploy from a branch → `main` + `/docs`).

## [1.1.21] — 2026-12-18

### Added
- `docs/faq.md` — FAQ knowledge base (what URI is, how it works, model compatibility, prompt improvement, licensing, prompt-engineering difference), linked from README Guides.
- Community templates: `.github/ISSUE_TEMPLATE/bug_report.md`, `feature_request.md`, `.github/pull_request_template.md`; CONTRIBUTING.md points to them.
- Compatibility matrix in `docs/installation.md` and README (only generic clone-and-load marked Tested; all platform paths Pending until confirmed).
- `updates/growth-tracking.md` — weekly growth tracker seeded 2026-12-18 (0 stars / 0 forks); traffic data requires maintainer Insights access, no numbers invented.
- `website/` — static documentation website source (Home, Docs, Installation, Modules, Examples, Benchmarks, FAQ, Changelog; SEO meta, sitemap.xml, robots.txt). GitHub Pages not yet enabled (maintainer settings step).

### Improved
- Brand identity: one official description + tagline used consistently in README and SKILL.md; README header now uses the real `assets/logo.png` (previous header image file was missing from the repo).
- Changelog format: Added / Improved / Fixed / Removed / Research template from this release forward; history unchanged.

### Research
- Citation audit: modules already flag unverified/vendor/second-hand claims in place (44 flagged mentions across core/domain modules at audit time); major rules trace to `research/references.md` sections. No claim upgraded without a source.
- Before/after media and demo video still pending maintainer approval; Gate 3 + blind review still outstanding.

## [1.1.20] — 2026-12-18

### Changed (packaging, discoverability, trust — full external audit implementation)
- `SKILL.md`: standard Agent Skills YAML frontmatter added (`name`, `description`, `license`, `metadata`).
- README: unsupported "#1" claim replaced with honest positioning ("updated daily"); stale v1.1.1 badge and v1.0.0 footer synced to v1.1.20; simple-words intro and Quick Start added near the top; "See the difference" section with real benchmark scores; benchmark table now shows every trial (loss, win, tie) with equal prominence; Guides section linking new docs.
- New `docs/` pages: what-is-uri, how-uri-works, uri-vs-prompting, ai-image-realism, ai-video-realism, human-realism, website-design-realism, benchmarks, installation (per-environment install, untested paths marked honestly).
- New `SECURITY.md`; new read-only validation workflow `.github/workflows/validate.yml` (frontmatter, version consistency, internal links).
- No research content deleted; corrections recorded here per update policy.

## [1.1.19] — 2026-12-18

### Added
- **Eleven Lipsync techniques** (speech-and-lipsync §13): ElevenLabs' first lip-sync model (Dec 17, 2026) — source video + replacement audio, **only active speakers' mouth/lower face re-rendered, listeners untouched**; ElevenAPI/ElevenCreative/hosted MCP, pairs Dubbing v2.5 (90+ languages); 60 min ≤1080p / 15 min ≤4K, 2 concurrent jobs, failed jobs free, **no per-minute price published**. Techniques: watch the listener first; **script to the original line clock** (mouth redrawn, timing not); hardest-shot-first test; budget the known half only.
- **Hy Image 3.5 model row + §14 techniques** (image-generation §7/§14): Tencent Hunyuan GA Dec 17, 2026 — native **transparent alpha output + cutouts**, **image sets ≤60/task**, visual pointing (box/brush/arrow), ≤5 references, max 2K; **¥0.20/$0.032 per 2K** output-only, transparent +50%. Vendor blind test +30% composite but **image-to-image realism −1.55%** — brief from the worst relevant dimension, not the composite; alpha edge test over light + dark; QC sets as sets.
- **PixVerse-Omni paper** (video-generation §7 refinement + §23): V7's underlying model (arXiv:2612.25958) claims native **90 s at 2K** but states **90 s is not yet available online** — brief to the product's 60 s; paper reference cap 30+5+5 vs product claim 50+5+5 (trust your surface); **V-Pitfalls 15-category physics checklist** adopted as a pre-ship QC sweep; dialogue/lip-sync trails the category leader despite #1 overall Elo.

### Changed
- **Seedance 2.6 availability + Flash price** (video-generation §7 refinement + §23): **Dreamina opened Dec 18** (login-gated, credit rates pending, 4K listed users); CapCut/BytePlus API still "coming soon". **Flash repriced on BytePlus list read Dec 18: 15 s 1080p ≈$2.92** (supersedes v1.1.18's ≈$5.98 calculated from the Dec 17 list); flagship ≈$9.04 unchanged.

### Notes
- ElevenLabs/Tencent vendor pages read via citing reports (DEV Community, Jiazhuang AI), not fetched directly — flagged in-module. PixVerse-Omni benchmarks are vendor-reported.
- Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## [1.1.18] — 2026-12-17

### Added
- **Muse Video 2 model row + §22 techniques** (video-generation §7/§22): Meta, launched Dec 16, 2026 with Muse Image 2 (gap closed) — **4–30 s multi-scene stories stitched in one generation**, 720p API, six aspect ratios, native synchronised audio, references **20 images + 5 videos + 5 audio**, extend-from-final-frame, **keyframe/timestamp edits**, natural-language editing; **$0.08/s on input AND output** via Meta Model API/fal/Higgsfield; launch-week #1 on five of six AA video boards (reported, re-check). Vendor-flagged limits: character drift, voice shift, music across extension joins, 720p ceiling. Techniques: three long-video architectures (single pass vs orchestrated edit vs multi-shot-in-one-generation) routed by structure; lock look in stills first; trim before editing (input+output billing).
- **Muse Image 2 model row + §13 techniques** (image-generation §7/§13): Dec 16, 2026 — **$0.01/image**, up to **10 reference images**, 1:4–4:1, ~4.6 MP; multi-turn identity and agentic search/code refinement are vendor claims. Techniques: one-cent stills as the lock stage for video; one-change-per-turn; fact-check agentic output.
- **Seedance 2.6 specs published** (video-generation §7 refinement + §22): flagship + Flash; **4–30 s, up to 50 references** per ByteDance's own BytePlus/Dreamina pages — **stage-reported 45 s/70 references falsified**; flagship 720p/1080p/4K (480p dropped on BytePlus), Flash gains 1080p; API/trial still "coming soon", prices listed ~6% above 2.5; editing bills input+output. Techniques: brief from the model card, not the keynote; draft-floor rise; regenerate-the-opening economics; hold-one-failing-brief test.

### Notes
- Meta/ByteDance vendor pages read via citing sources (TechToday, AI Gem Scout, Fastlane), not fetched directly — flagged in-module.
- Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## [1.1.17] — 2026-12-16

### Added
- **Seedance 2.6 model row + launch discipline** (video-generation §7/§21): officially launched Dec 16, 2026 at Volcano Engine FORCE, Shanghai — transitional release, **Seedance 3.0 confirmed early 2027**; upgrades in multimodal reference/editing/extension, motion stability/instruction following/consistency, acting/editing/camera choreography/effects, autonomous creativity. **No specs, API date or pricing published at launch**; Dreamina preview claims only longer single-shot, more references, cross-style character consistency. Rumoured "45 s / 70 references" stays unconfirmed — keep briefing 2.5's verified 30 s ceiling, re-check after FORCE ends Dec 18.
- **Google Flow agent model row + orchestrated-edit techniques** (video-generation §7/§21): Dec 15, 2026 (blog.google, read first-hand) — plan/generate/score/edit **multi-shot videos up to 60 s** in one chat thread, an orchestrated edit distinct from PixVerse V7's 60 s single pass (§20). Techniques: approve the shot list before generation; upload exact logo/references (never re-describe brand marks); targeted fixes without redoing the piece. Early access Ultra-only desktop web; wider rollout early 2027. Conflict documented: default continuous Lyria soundtrack vs §14 score separation.
- **Nano Banana 3 model row + §12 techniques** (image-generation §7/§12; Dec 8 launch, gap closed): `gemini-nano-banana-3`, GA Dec 8, 2026 — object isolation/hard-mask editing, 3–6 layer decomposition, transparent RGBA, hex recolour, layered SVG; native 1K/2K (4K/8K are upscales); **no seed/temperature — setting them errors**; thinking minimal/medium/high; $0.0336–$0.3402 per image, layers billed per image. Techniques: lock realism at native 2K, upscale last; four-part prompt without quality boosters; generate in Pro/2.1, edit in 3.

### Notes
- Seedance 2.6 launch rests on a single news-flash source; caps/pricing/API unpublished — flagged in-module, re-check after Dec 18.
- Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## [1.1.16] — 2026-12-15

### Added
- **PixVerse V7 model row + §20 techniques** (video-generation §7/§20): launched Dec 15, 2026 — **up to 60 s continuous video with native audio in a single pass (beta)**, up to 40 shots, up to 2K, **0.1 s timestamp grammar** (`[0.5s]`), references 50 images + 5 video + 5 audio, clean output without subtitles/music/voiceover. **Kung Fu Santa Preview revealed as V7's preview build** (PixVerse, Dec 14) — the Dec 13 stealth row is now historical; preview Elo (#1 T2V / tied #1 I2V) does not automatically transfer to the released build. No per-second price published. Techniques: brief 60 s as a timestamped shot list; bands direct the scene, decimals sync the moment.
- **Kling 4.5 Preview model row + draft-mode technique** (video-generation §7/§20): Dec 14, 2026 — **3–45 s** single generation (was 30 s), T2V + I2V, **Draft Mode 480p → 1080p final**, dialogue/music/SFX together in 18+ languages (Arabic new; Urdu not announced), Precision Mode via API. Token ceiling (16,000) and pricing second-hand, flagged. Technique: judge drafts for motion/performance, never texture.
- **Runway Swap model row + scaffold technique** (video-generation §7/§20): Dec 14, 2026, in Runway Agent (paid plans, + MCP) — replace any character/object/location in existing footage (incl. phone clips), motion/lighting/camera/cuts carry over, up to 29 references. No price/resolution/length limits published. Technique: approve the performance once, vary the subject; QC hands-crossing, shadows, identity.
- **Seedance watch item** (video-generation §20): new Seedance debuts at FORCE Shanghai Dec 16–18; "2.6 / 45 s / 70 references" is unconfirmed teaser reporting — re-check after Dec 18, do not plan around it.

### Notes
- Skipped this pass: December skin-texture/realism prompt guides (duplicative — pores, one light direction, imperfection slot already covered).
- Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## [1.1.15] — 2026-12-14

### Added
- **HappyWan model row + §19 techniques** (video-generation §7/§19): Alibaba, launched Dec 7, 2026 — **2–45 s in a single pass** (the ceiling was 30 s) with dialogue/music/sound together, **up to 70 references** (50 images + 10 videos + 10 audio), $0.05/$0.10/$0.20 per second at 480p/720p/1080p, `happywan-prime` same capability faster at +36–40%. **Billing trap:** reference-to-video bills input reference-video seconds as well as output. Launch discount ended Dec 14 00:00 UTC — budget at list. No tech report or benchmarks; "Black Falcon" arena identity unconfirmed. Techniques: brief 30 s+ takes as **time bands** with identity re-anchored at band boundaries; treat the reference pool as an **allocated budget** (role order, trim billed reference video). Conflict with §17's 3–8 s default documented, resolved by reference lock.
- **SenseNova Realita model row + chunk-direction technique** (video-generation §7/§19, speech-and-lipsync §12): SenseTime — inference code open-sourced Dec 10, 2026, single-RTX-5090 FP8 path Dec 11, official press release + enterprise API (Basic/Agent) Dec 14. MiniMax-H3 base; audio+video in **17-frame chunks (~0.71 s)**, motion prompts swappable every chunk; two-level grammar (one global prompt + short motion prompts); Ref2VA / RefA2V / RefA2VA voice-ownership modes. 24-hour consistency is a vendor claim, flagged unverified. Real-time needs 4× (544p) to 8× (768p) RTX 5090. **License trap:** Apache-2.0 code, but MiniMax-H3 base terms exclude EU/US/UK/South Korea.
- **SANA-Video 2.5 model row + prompt-grammar technique** (video-generation §7/§19, speech-and-lipsync §12): NVIDIA open weights Dec 7, 2026 — 16B audio-video, 5/10/15 s at 1344×768, English/Chinese dialogue, text-only. Exact three-section prompt (`integrated_multimodal_description` / `overall_soundscape` / `non_diegetic_music`), dialogue as `<d>[English] …</d>` tags bound to speaker IDs, no-subtitles clause; **short prompts are out of distribution** (LLM rewriter by default — write the structure yourself); few-step 4/8 steps no CFG for iteration, 30-step base for quality; score separation is now a native field (`non_diegetic_music: N/A`).

### Notes
- Skipped this pass: Google Pomelli promo formats (no transferable realism technique), MAGI-2 pricing reports (consistent with §7, no change), Midjourney V9 prompt guides and skin-texture guides (duplicative).
- Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## [1.1.14] — 2026-12-13

### Added
- **Midjourney V9 model row** (image-generation §7): default since Dec 9, 2026 — prompts up to 4× longer than V8.2, paragraph-length text in images and simple diagrams hold, live preview in the web prompt bar, `--thinking` first-pass mode, new 4K upscaler (4096px, 2.5 GPU min), HD now 2 GPU min (~54% more than V8.2). **The edit-model trap:** V9 has no edit model of its own — edits run through the V8.2 Edit Model and return a V8.2 image. Omni Reference / Niji / Turbo not supported yet; `--tile x` / `--tile y` one-way tiling; fallback `--v 8.2`. Brief V9 for generation (especially text-bearing stills), V8.2 for reference-locked or edit-heavy work. Vendor docs behind Cloudflare — cross-checked against four outlets, flagged.
- **Kung Fu Santa Preview model row** (video-generation §7): stealth model appeared Dec 12, 2026 — #1 I2V with audio (1,172 Elo) and #1 silent I2V (1,162), #4 T2V (1,170). Maker unknown ("Kung Fu Santa" is an invented name), no website, price, API or release date — arena-only, a benchmark not a tool; watch for the reveal.
- **Both AA boards read first-hand** (video-generation §11 addendum): T2V Agnes 1,175 · Utopai X 1,173 · Wan 3.0 1,171 · Kung Fu Santa 1,170 (new) · MiniMax H3 1,162 · Hyperflow 1,155 · Seedance 2.5 1,152 · FLUX 3 Max 1,150 · Gemini Omni Flash 1.2 1,149 · MAGI-2 1,148 · HeyGen 1,147 · Kling 4.0 1,143. I2V: Kung Fu Santa 1,172 · MAGI-2 1,157 (#2) · Seedance 2.5 1,156 · Utopai X 1,148 · Boreal-H3 1,140 · Seedance 2.0 1,139 · Kling 4.0 1,136 · Wan 3.0 1,107. New board entries: HiDream-O1-Video-1.1 (#11), P-Video-2-Pro (#15), Pika H3 Flex (#16, another open-weights H3), Vidu Q4 Preview (#27).

### Corrected
- **Midjourney V8 timeline (image-generation §7 V8 row + V7-row note):** the Dec 12 row said V8 "launched Dec 2026, alpha website only" — wrong. V8.0 alpha launched Mar 17, 2026; V8.1 Apr 14, 2026 (default Jun 10); V8.2 Jul 24, 2026 (default until Dec 8, 2026, when V9 replaced it). Corrected against Midjourney's own Version help article via aiformortals, read in full. **V8.2 Edit Model + parameter corrections:** the Edit Model replaces Omni Reference, Character Reference and Retexture; `--oref`/`--cref` are rejected on V8.2, and the old `--q` parameter and `::` weights do not work; Relax mode was switched on for V8 after the alpha (Standard/Pro/Mega) — the Dec 12 "not yet available" note was alpha-stage only. Nothing deleted — the wrong claims are annotated as corrected in place.
- **MAGI-2 I2V standing (video-generation §7 row, in place):** now #2 I2V (1,157) — Kung Fu Santa Preview took #1 on Dec 12; the Dec 12 "#1" note is now historical. T2V 1,148 (#11).
- **Boreal-H3 / Agnes Elo (video-generation §7 rows, in place):** Boreal-H3 1,140 (was 1,141), Agnes 1,175 (was 1,176) — 1-point moves are vote noise.

### Notes
- December monthly re-verification: both boards now read first-hand; remaining second-hand items: Veo 3.1 Cloud pricing and Lite credit cost (flagged in-module), BytePlus Seedance 2.5 guide content (JS-gated, via ClipNovia), FLUX 3.1 Video vendor docs (via orcarouter), Midjourney V9/V8 vendor docs (Cloudflare-blocked; cross-checked, flagged).
- Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## [1.1.13] — 2026-12-12

### Added
- **Midjourney V8 model row** (image-generation §7): launched Dec 2026, alpha website only — ~5× faster than V7, native 2K via `--hd`, `--q 4` coherence mode, much better short-text rendering (quote the text; long passages still produce gibberish), Relax mode not yet available, style references/mood boards cost 4×, `--hd` is a new image not an upscale (same-seed test), fixed seed + small prompt change holds composition (~94% similar), V7 profiles/`--sref` carry over, personalization now a grid not ranked pairs, Midjourney recommends personalization or `--stylize` 1,000 (default aesthetics unfinished). Brief V7 for production stills until V8 leaves alpha. Alpha-stage — practitioner tests (geeky-gadgets, read in full); Midjourney's own release notes not read directly, flagged.
- **Boreal-H3 model row** (video-generation §7): Creatify Labs, announced Oct 2, 2026 — H3 post-train built for advertising, #4 I2V with audio (1,141 Elo), $2.42/min (cheapest in the I2V top five by ~14× vs Seedance 2.5), reference caps 9 images / 3 videos / 3 audio, 1088p ~3× the 768p rate, I2V-only (not on the T2V board). Arena-only — Creatify's self-reported ad-quality figures NOT added.
- **Vidu S3 vendor verification** (video-generation §7 row + animation-and-games §B10): Hugging Face model card read in full (published Dec 8, 2026) — weights at GensPI/Vidu-S3, code at github.com/shengshu-ai/Vidu-S3, arXiv 2612.05429; four checkpoints confirmed (Avatar Pro 133B/24B W4A8, Avatar Mini 19B INT8, Editing Pro 125B/16B W4A8, Editing Mini 12.8B INT8; shared refiners 13B/6B INT8; LightVAE + T5Gemma + Wan encoder); access gated (HF sign-in + T5Gemma terms); S3-Game still no weights — checkpoint table lists Avatar/Editing only. Closes the Dec 11 open item.
- **I2V board read first-hand** (video-generation §11 addendum — closes the second-hand flag on I2V figures): MAGI-2 1,158 (#1) · Seedance 2.5 1,156 (#2) · Utopai X 1,148 (#3) · Boreal-H3 1,141 (#4) · Seedance 2.0 1,139 (#5) · Kling 4.0 1,137 (#6) · Wan 3.0 1,110 (#16). T2V re-checked same day: top unchanged (Agnes 1,176 · Utopai X 1,173 · Wan 1,170 — 1-point moves are vote noise).

### Corrected
- **Kling 4.0 native 4K + 10-bit HDR are now LIVE (video-generation §11 + §15; closes the Dec 11 open item):** Kling's own API changelog entry dated 11/19/2026 — T2V, I2V and omni-video endpoints accept `settings.resolution: "4k"`; new `settings.dynamic_range: "hdr"` at 1080p or 4K (default `sdr`); HDR fee per second. The Dec 2/Dec 6 "coming soon" notes are now historical (annotated in place). **Technique — output settings are switches, not prompt words** (writing "4K"/"HDR" in the prompt does nothing). Cost: 4K 3.5 units/s, HDR +0.5 units/s at 4K / +0.3 at 1080p (pricing-page figures via Dec 3–4 tracker reads, flagged). Delivery: HDR clips arrive as HEVC/BT.2020/HLG MP4 (Runware docs, second-hand) — check the pipeline can handle HDR before promising it. 720p stays SDR-only; Flash stays 720p. **Honest conflict:** Kling's own pages still disagree (spec table + developer banner say live; feature page still said "coming soon" Nov 20–21) — the API changelog (Nov 19) is the newest vendor record and wins. 2-minute extension still coming soon.
- **MAGI-2 I2V standing (video-generation §7 row, in place):** leads I2V with audio outright at 1,158 (#1) — the Dec 11 "ties #1" note was second-hand via rctv and is now confirmed first-hand as an outright lead.

### Notes
- December monthly re-verification: T2V and I2V board figures now both read first-hand; remaining second-hand items: Veo 3.1 Cloud pricing and Lite credit cost (flagged in-module), BytePlus Seedance 2.5 guide content (JS-gated, via ClipNovia), FLUX 3.1 Video vendor docs (via orcarouter), Midjourney V8 vendor release notes (practitioner tests only).
- Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## [1.1.12] — 2026-12-11

### Added
- **Agnes Video 3.0 Preview model row** (video-generation §7): announced Dec 9, 2026 — MiniMax H3 post-train, #1 on the Artificial Analysis T2V board (1,176 Elo), 1080P fixed, $0.08/s, up to 15 s claimed, T2V only (no I2V yet), Agent Plan credits, async polling; the API reference says nothing about audio or a maximum duration — both are launch-post claims only (vendor docs read in full).
- **Utopai X + Hyperflow H3 model rows** (video-generation §7; closes the Dec 10 open item): Utopai X (Utopai Studios, Sep 30, 2026; H3 post-train; #2 T2V 1,173, #1 silent 1,144; PAI platform only, no public API — a benchmark, not a tool); Hyperflow H3 (Video Rebirth, Sep 2026; open H3 add-on cutting generation steps; #5 T2V 1,156; open weights).
- **MAGI-2 model row** (video-generation §7): Sand.ai, Nov 24, 2026 — T2V 1,150 (#7 tied), silent #2 (1,144); I2V #1 ties second-hand via rctv, flagged; no vendor guide read, arena-only, no technique attached.
- **Vidu S3 model row** (video-generation §7) **+ games §B10**: Shengshu AI, weights + code Dec 7, 2026 — 1080p real-time streaming in ~0.5 s chunks; S3-Avatar (live directable character) + S3-Editing (live-feed restyle); Avatar Pro 132.8B MoE / 23.6B active; **S3-Game is paper-only** (no weights); community license excludes US/EU/UK/KR without written permission, $1M revenue threshold.
- **FLUX 3.1 Video note** (video-generation §7 FLUX 3 Max row; second-hand via orcarouter): shipped Dec 9, 2026 — up to 8 mixed references, 5–20 s, HD–UHD, audio included; promo halves the rate card until Dec 23, repricing Dec 24.
- **New video-generation §18**: the board's top is one H3 family (differentiator is post-train + price + access, not architecture); route by access first; buy handles (never plan a deliverable at a model's duration ceiling); preview discipline (read the API reference, not the launch post); real-time streaming as a new job; price per Elo point as a routing number.
- **New image-generation §11 — deliberate-imperfection kit** (SYNTX, Dec 10, 2026, read in full): spoil the exposure (1–2 faults per scene); optical flaws only with a bright source, never stacked; accidental-observer effect (through a window/doorway, hidden camera, telephoto compression, subject unaware, partly blocked foreground); freeze the motion not the pose; name the genre not the style; 4–7 dosing rule; close/medium shots for fantasy realism; hard flash as a presence device; creature materials named specifically; treat the character like an actor.

### Corrected
- **Wan 3.0 arena standing (video-generation §7 row, in place):** no longer #1 — Agnes Video 3.0 Preview (1,176) and Utopai X (1,173) lead the Dec 11 board; Wan 3.0 is #3 (1,171). Read on Artificial Analysis's own board today — closes the second-hand flag on the T2V board (I2V board figures remain second-hand).

### Notes
- December monthly re-verification: T2V board figures now read first-hand; remaining second-hand items: I2V board figures, Veo 3.1 Cloud pricing and Lite credit cost (flagged in-module), BytePlus Seedance 2.5 guide content (JS-gated, via ClipNovia).
- New open item: Cinemadrop claims Kling 4.0 added native 4K and 10-bit HDR on Nov 19–20, 2026 — conflicts with URI's Dec 2/Dec 6 "coming soon" note; needs a first-hand check against Kling's own release notes before the module is corrected.
- Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## [1.1.11] — 2026-12-10

### Added
- **HappyHorse 1.1 model row** (video-generation §7): Alibaba, released Jun 23, 2026 — 720p/1080p, 24 fps, 3–15 s, joint audio-video in a single pass, phoneme-level lip-sync in seven languages, reference-to-video with 1–9 images named character1…character9, multi-shot in one prompt via timecode ranges (00-05, 05-10), commercial use OK; caps at 1080p, no 4K; I2V lip-sync only when the source image shows a face (Artlist help page, read in full; arena figures second-hand, not in the module).
- **New video-generation §17**: slow motion in post, not in the prompt (AI rarely produces clean slow-motion cadence); export-frame chaining (export the best frame of an approved clip and use it as the next shot's start frame); default generation length 3–8 s; review order identity → hands → motion → flicker (Flova Dec 9, 2026; therankmasters Dec 2026 — both read in full).
- **New quality-control §12**: frame-interpolation ghosting check (if it ghosts, cut around the choppy beat); high-density display rule (a laptop screen is a low-pass filter that hides micro-flicker — review frame by frame at full resolution); texture boiling fixed by context-aware enhancement, never sharpening; background instability fixed by separating the subject onto a stable plate; eye-tracking note (gaze concentrates on motion boundaries — check seams first).
- **New speech-and-lipsync §11**: review lip-sync at slower playback (a half-beat slip hides at full speed); dialogue-in-prompt rule for joint audio-video models (the lines are prompt content, not a dub); face-visible precondition for I2V lip-sync.

### Conflicts documented
- **Default length vs long take (policy §2 — recorded, resolved by context):** §17's 3–8 s default generation length conflicts with §11's 30 s long-take rule. Resolution: long takes only on Kling 4.0 / Seedance 2.5 where keyframes + reference locks hold the shot; everywhere else, 3–8 s per generation and build the sequence in the edit.

### Notes
- December monthly re-verification status unchanged; remaining second-hand items: Wan 3.0 / MiniMax H3 / FLUX 3 Max arena figures, Veo 3.1 Cloud pricing and Lite credit cost (flagged in-module), BytePlus Seedance 2.5 guide content (JS-gated, via ClipNovia).
- Trial 4 (v1.1.2 fixes) and blind review still outstanding.

### Added
- **Midjourney V7 deepening** (image-generation §7 row, dated refinement): `--oref` (Omni Reference) replaces `--cref` in V7 (`--cref` removed, does nothing if copied from V6); `--ow` 0–100 (100 locks character/object, 70 lets expression/lighting shift; product shots at 100); Draft Mode as the stills draft-first loop (test in Draft, pay for the standard render only for the approved take); opening words carry maximum weight — subject first; quality-word spam burns positional weight; photorealism combo `--s 25–100 + --style raw` (product `--s 25–75`); `--chaos` 0–20 for useful variation; personalization (`--p`) on by default; write prompts in English; V8.1 exists separately behind a Global V7/V8 Personalization Profile, not the default.
- **Stills fix ladder** (image-generation §10, new): edit locally → retry one prompt variable → regenerate → reframe, in that order; label each retry by the variable changed; after three controlled retries with the failure unchanged, switch model or editing method. Face-preserving edit formula (name the features/regions that must stay unchanged; shorten the creative description, strengthen the preservation sentence; local mask for one-region defects). Texture-to-framing rule (tight beauty portrait can demand pores; waist-up uses "natural skin texture" without macro detail). Text rule (1–4 words, simple font, flat surface, high contrast; default: generate textless, add text in an editor). Modest apertures (f/4 not f/1.4 for documentary realism; 35mm f/4 ISO 800 handheld block). Do not stack flattering conditions (golden hour + rim + glowing background). Grain does not rescue plastic skin. Imperfect composition, specified ("nothing arranged for the camera"). Negative-set additions: `over-sharpened, excessive bokeh`.

### Conflicts documented
- **Draft Mode cost/speed figures conflict between the two V7 sources** (policy §2 — recorded, not resolved): DigitBin says one-tenth the GPU cost at 5× speed; Opten says 0.5× cost at 10× speed. Both agree Draft is much cheaper/faster and not for finals.

### Notes
- December monthly re-verification is now done for the video/image model tables except remaining second-hand items: Wan 3.0 / MiniMax H3 / FLUX 3 Max arena figures, Veo 3.1 Cloud pricing and Lite credit cost (flagged in-module), BytePlus Seedance 2.5 guide content (JS-gated, via ClipNovia).
- Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## [1.1.9] — 2026-12-07

### Added
- **Production loop** (video-generation §16, new): four-layer diagnosis (optical / material / motion / atmospheric — name the layer before rewriting the prompt); frame-rate rule (24 fps + motion blur reads as cinema, 60 fps with crisp edges reads as a render); aperture + light level as one decision (bright interior f/8 vs candlelit f/1.4); one focal length per scene (24mm / 50mm / 85mm roles); reference set per scene (3–5 images — lighting, palette, wardrobe/material, framing) + still frame before motion; generation-mode decision rule (T2V for ideas, I2V for a specific look, first/last-frame pinning when the ending matters); exclusions capped at five items; shot bible + continuity sheet (track the sun; "descriptions drift, images do not"); engine bake-off (two hours, same three shots — face, hand + object, moving camera through a space — judged at full speed, budget by time per usable second); export wider than final framing; 3–5 attempts per shot, two alternates for the two riskiest.
- **QC §11** (new): ordered QA checklist (full speed, hands → eyes → feet, texture drift, shutter consistency with neighbours, grade across the sequence, sound off then on, first/last frames); 20-attempt rule (past ~20 attempts on a simple shot, rewrite the brief, not the seed; 5–15 attempts per usable shot); five-word failure log; cut on motion; deliver soft, not sharp (slightly soft, grainy export reads as footage; crisp, over-sharpened reads as a render).

### Verified
- **Higgsfield Cinema Studio 4.0 — first-party, closes the Dec 3 open item** (video-generation §7): read on Higgsfield's own blog (updated Nov 5, 2026; features checked against Higgsfield's Help Center Oct 24, 2026) — settings table confirmed (Camera / Lens / Aperture / Lighting / Genre / Era 60s–2020s / Tempo / 50+ palettes / Emotion Wheel 8 emotions × 3 intensities / 30+ camera moves); Soul ID trains from 20–80 photos (3–5 min); up to 50 references per generation; clips capped 30 s / 1080p; Colorgrade panel, Video Relight, speed ramps as generation settings, Edit Video in 4.0; vendor's own stated limits recorded (fast/erratic motion, crowds, complex hands, reflective surfaces, extreme style shifts still artifact; small Soul ID drift at extreme angles).

### Notes
- December monthly re-verification is now done for the video/image model tables except remaining second-hand items: Wan 3.0 / MiniMax H3 / FLUX 3 Max arena figures, Veo 3.1 Cloud pricing and Lite credit cost (flagged in-module), BytePlus Seedance 2.5 guide content (JS-gated, via ClipNovia).
- Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## [1.1.8] — 2026-12-06

### Added
- **Shot Card v2** (video-generation §15): one fixed-field card (MODEL / LENGTH / REFERENCES / SUBJECT / SETTING / LOOK / CAMERA / BEATS / AUDIO / EXCLUDE) — write the shot once, change only the order and time format per model. Per-model reorder rule (Kling 4.0 refs-first, Seedance 2.5 refs + one sentence + whole-second beats, Seedance 2.0 shot numbers only, Veo 3.1 camera-first with [00:00-00:02] segments, Kling 3.0 Custom Multi-Shot); reference-role binding ("@Image1 defines ___; preserve its ___"); negatives rule — Kling first-hand: "Negative prompts can increase the likelihood of errors", only no subtitles + no background music; six words to cut (beautiful, cinematic, epic, stunning, premium, high quality) with Kling's replacement table; beat-density warning; 3-take check; camera-move precision (say which way and how far; pick a move or write one, not both).
- **Kling 4.0 — first-hand confirmation** (video-generation §15): read on Kling's own User Guide today — 10-bit HDR output and 2-minute extension are still "coming soon", not live (Dec 3 correction still holds); Omni Reference up to 15 assets, 10 keyframes, 3–30 s, 8,000-token prompts, targeted edits; Omni Reference and Keyframes entry points cannot be combined in one task.
- **Faceless channels** (documentary-and-vlogging §7): the seams, not the model — 3–5 s clips; one grade/lens/lighting setup; 50–70% AI / 30–50% real mix with real footage for hands/crowds/complex motion; hands out of frame (0.3 s edge gesture invisible vs 2 s typing close-up); post shake <2% of frame; melting pass (scrub at 2× frame by frame); audio numbers (150–400 ms silences, slow last 3 words ~5%, VO −3 to −6 dB peak, room tone −35 dB, music 12–18 dB below narration); avatars sparingly (3–8 s hooks); script rules (kill the generic opener, read aloud, one slightly-off aside, four-question checklist); edit rules (cut every 2–4 s, break the karaoke-caption template); account-level tells (1–3 posts/day, vary times/lengths, skip a day, vary thumbnails).

### Notes
- December monthly re-verification is now done for the video/image model tables except remaining second-hand items: Higgsfield Cinema Studio 4.0, Wan 3.0 / MiniMax H3 / FLUX 3 Max arena figures, Veo 3.1 Cloud pricing and Lite credit cost (flagged in-module). BytePlus Seedance 2.5 guide content is second-hand via ClipNovia (page is JS-gated).
- Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## [1.1.7] — 2026-12-05

### Added
- **Veo 3.1 Flow exit — now in effect, first-hand** (video-generation §7): read on Google Flow's own help page today, Dec 5, 2026 — Veo 3.1 Fast, Veo 3.1 Quality and Omni Flash 1.1 retired from Flow; Flow now offers Veo 3.1 Lite only (720p, 4/6/8 s, no video-to-video editing, no extend) plus Gemini Omni 1.2 Flash (3–10 s without a subscription, 3–15 s with Plus/Pro/Ultra; 360p drafts at one-third the 720p credit cost; Extend/Upscale with a subscription; custom voices). Lite costs 10 Flow credits a clip, 50 free daily credits (second-hand, flagged); full Veo 3.1 after Dec 5 means Google Cloud at $0.40/s with audio (second-hand, flagged), also on Higgsfield/Luma/Hailuo/Dreamina/Firefly. Closes the Dec 4 open item.
- **"Consequences, not verbs"** (movement §12): write physics as a diminishing sequence — "bounces, each lower and shorter, losing energy, stops against a can" — plus the restraint clause ("Realistic, not a monster: no glowing eyes, no fangs, no gore") and restraint-as-real performance ("hands trembling, not shaking; lowers the rifle slowly, and does not sob") — elabsai, read in full with LTX 2.5 rendered proof.
- **Two-state character sheet, real stock start frame, grayboxing, black-video performance transfer** (video-generation §14): one sheet, intact + wounded halves, flashback = damage change not recasting; build the I2V start frame from a real stock still (supplies grade/lens/grain, reduces waxy skin); lock motion with a video reference (character sheet + start frame + stock video); record a real performance and export it as black video with sound baked in so the model transfers the inflection; Nano Banana keyframes → Veo animation; finish with real captured grain; honest limit — supermarket baked-text is a compositing fix, not a prompt fix.
- **Voice-first talking-ad workflow** (speech-and-lipsync §10): lock the voice first and let the face follow it (Aurora 2.0 vendor validation: 99.97% waveform correlation, 0 ms offset); write the script as spoken ("twelve ninety-nine", not "$12.99"); match portrait mood to voice; name the accent per speaker; one portrait for the whole ad; run the script in one take, don't chunk-and-stitch; three-spot export check (hard consonants p/b/m, first-line accent, last second).
- **Nano Banana Pro — Google Cloud guide read first-hand** (image-generation §7): strong-verb open, positive framing ("empty street" not "no cars"), multimodal formula [Reference images] + [Relationship instruction] + [New scenario], semantic masking via text, text-first hack, context windows (131,072 Nano Banana 2 vs 65,536 Pro), knowledge cutoff Jan 2025, C2PA + SynthID on all outputs, Nano Banana 2 Lite (free default) / 2.1 (standard). Closes the Dec 4 known-limitation note.

### Notes
- December monthly re-verification is now done for the video/image model tables except remaining second-hand items: Higgsfield Cinema Studio 4.0, Wan 3.0 / MiniMax H3 / FLUX 3 Max arena figures, Veo 3.1 Cloud pricing and Lite credit cost (flagged in-module).
- Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## [1.1.6] — 2026-12-04

### Added
- **Runway Gen-4.5 / Aleph 2.0 re-verified** (video-generation §7): closes the Dec 1 open item — read on runway.com/pricing directly today (Gen-4.5 12 credits/s confirmed in Runway's own FAQ; Standard 625 credits = 52 s, Pro 2,250 = 187 s, Max 9,500 = 791 s; Free 125 one-time credits, no Gen-4.5; Max rolls credits 1 month and is the only tier with HDR/ProRes/image-sequence output). Aleph 2.0: 28 credits/s, 56-credit minimum per edit; ProRes/PNG +5 credits/s, 10-bit HDR +20/s (40/s above 4 MP). Gen-4.5 help-article details: 2–10 s, 720p, 24/25 fps, 9:16–21:9 for I2V. Legacy Unlimited → Max migration from Dec 1, 2026.
- **FLUX 3.1 Image row** (image-generation §7): launched Dec 3, 2026 (BFL announcement read in full) — ~3 s per 1 MP, up to 16 MP/4K (BFL's own chart: 13.0–20.5 s at 16 MP, so "under 15 s" is the best case); fast $0.015 / quality $0.030 per 1 MP; mask-based editing, hex codes, bounding boxes (1–32), in-image text editing/translation, multi-reference consistency; Artificial Analysis #7 T2I / #8 editing (independent check).
- **Video post pass** (quality-control §10): upscale first (video-tuned upscaler), light gaussian blur, 35mm grain 20–40% opacity, desaturate 10–15%, lift blacks, warm/teal cast — in that order (invideo, read in full). Room-tone bed + diegetic detail under every shot; sound is half the pass.
- **Yield budget** (quality-control §10): ~25% of generated clips editorially usable (41 of 164 in a documented 3-minute episode; ~5 s used per 15 s generation; ~3 generations per usable shot) — the planning number for a whole sequence.
- **10-second test** (quality-control §10): Runway's Jan 2026 study (1,043 people, 57.1% correct; people clips 58–65% correct, animals/buildings fooled viewers more often than real footage) + five-question phone check (faces/hands, weight, shadows, sound, consistency) + disclosure mechanics (YouTube auto-labels, TikTok, Meta AI info, EU Aug 2026).
- **"You can't prompt your way to gravity"** (movement §11): T2VPhysBench (arXiv:2505.00337) — all 10 models below 0.60 compliance in every one of 12 physical-law categories; law-specific prompt hints failed to fix violations and some made them worse. Slow-camera vocabulary that holds (slow push-in, static locked shot, gentle pan left) vs fast/sudden/whip pan; energy from the edit; medium-distance framing for people; cut before a big head turn.
- **Cast the face first** (video-generation §13): generate close-up portraits in a skin-texture image model (Recraft V4 named) before driving video off the reference still.
- **Disclosure mechanics** (anti-ai-slop.md): platform labeling facts added as a dated note.

### Notes
- December monthly re-verification is now done for the video/image model tables except remaining second-hand items: Higgsfield Cinema Studio 4.0, Wan 3.0 / MiniMax H3 / FLUX 3 Max arena figures, Veo 3.1 Flow exit (tracker-verified; exit happens tomorrow, Dec 5, 2026).
- Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## [1.1.5] — 2026-12-03

### Added
- **Wan 3.0, MiniMax H3, FLUX 3 Max model rows** (video-generation §7): Wan 3.0 (2–30 s, 480/720/1080p, $0.05/$0.10/$0.20 per s, document-to-video input, up to 20 references, API-only, no 4K); MiniMax H3 (4–15 s, up to 2K, 24 fps fixed, native stereo audio, omni-reference up to 12 files, instruction-based editing, motion transfer, open weights Aug 3, 2026 with regional exclusions); FLUX 3 Max (5–20 s, 720p native, keyframes-to-video with up to 10 images pinned to exact 24 fps frames, ~11 s render per 10 s clip, $0.17/s 720p). Seedance row extended with verified Seedance 2.5 specs (4–30 s, 50 references, 1080p 10-bit); Higgsfield row extended with Cinema Studio 4.0 (camera/lens/aperture/move/lighting as settings, Genre/Era/Tempo, Emotion Wheel, Soul ID — second-hand, flagged).
- **Gemini Omni 1.2 verified** (§11): pricing/duration confirmed against Google's official pricing page via four independent Nov 2026 checks ($12.00/1M video output tokens, ~$0.07/s at 720p, 3–15 s, first/last frame 3–10 s, extension to 30 s API / 40 s Cloud, Interactions API only, no free tier); Omni 1.1 → 1.2 auto-routing takes effect today, Dec 3, 2026 — treat 1.1 as gone. Dec 1 second-hand flag upgraded to multi-source-verified.
- **Seedance 2.5 timestamp prompting** (§12): whole-second beats (2–3 s per beat, one action + one camera move); reference clips best at 5–10 s (2 s too little, 30 s dilutes); reference/edit/extension are distinct tasks with different locked parameters; 180-second mode is Dreamina-only, not API.
- **New video-generation §14 — era lock, score separation, plan-first pipeline** (NOLGIA, tested, updated Dec 2, 2026): name the era in every prompt, sweep every still/take for anachronisms (their 1990s rooftop kept One World Trade Center, opened 2014); NO background music in shot prompts — dialogue + ambience only, score made separately and ducked under voice; plan-first pipeline (script → plan → sheets → locations → shot list → locked stills → prompts → score → edit).
- **Five-panel character sheet** (anatomy.md): front portrait, full-body front/back with no face, two three-quarter close-ups written as "toward the LEFT/RIGHT edge of the frame" (the "her left/right side" wording failed); mid-grey, no text; Sunburst drew it right first try; "fix the sheet, not the shot".
- **Hands restraint in dialogue prompts** (movement §10): list allowed small gestures, hands sometimes completely still, no pointing/influencer gestures.
- **Phonetic name spelling** (speech-and-lipsync §9): spell brand names the way they sound ("That's the nol-jia workflow"); keep lines short enough for the shot's seconds.
- **Take-budget rule** (quality-control §9): retakes scale with actions per shot (2-action ≈ 3 takes, 6-action ≈ 10 takes in the tested short); change one thing per take; check face/hands/wardrobe/era before judging the rest.
- **GPT Image 2.6 Flare/Sunburst row** (image-generation §7): Nov 4, 2026; complexity parameter (low/medium/high, high default); animated GIF + SVG output; image markup; gpt-image-2 leaves the API Feb 10, 2027; identical token rates ($5/$8/$30 per 1M).

### Notes
- December monthly re-verification is now substantially done for the video/image model tables. Still second-hand: Runway Gen-4.5/Aleph 2.0 (not yet re-verified against runway.com), Higgsfield Cinema Studio 4.0, arena figures for Wan 3.0 / MiniMax H3 / FLUX 3 Max, Veo 3.1 Flow exit (tracker-verified; exit happens Dec 5, 2026 — two days from this pass).
- Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## [1.1.4] — 2026-12-02

### Fixed
- **Kling 4.0 HDR status corrected:** §11's "up to 10-bit HDR" is now recorded as **coming soon, not live** — Kuaishou's press release announces it, but the Nov 17, 2026 product-checked tracker reports it still coming soon, as is video extension to 2 minutes. Both are roadmap until seen in the product. Verified against Kuaishou's Oct 16, 2026 press release (GlobeNewswire/Nasdaq) + fal.ai spec table + saeedai tracker.

### Added
- **Veo 3.1 Flow exit confirmed** (video-generation §7 Veo row + §11): Google Flow retires Veo 3.1 Fast, Veo 3.1 Quality and Omni Flash 1.1 on **Dec 5, 2026**; Veo 3.1 Lite stays in Flow (4/6/8 s, 720p); Veo 3.1 stays GA on Google Cloud until at least May 4, 2027. Closes the Dec 1 open item. Tracker-verified via three sources citing Flow's help page (Cirrela, Filmora, appfor.ai) — not read on Flow's help page directly.
- **Kling 4.0 verified** (§11): launch Oct 15, 2026 confirmed; 3–30 s, up to 10 keyframes, Omni Reference up to 15 assets, stereo audio, 4K/1080p/720p, 21:9 ultrawide, prompts up to 8,000 tokens; developer API live Oct 28, 2026; Kling 4.0 Flash fully live (3–20 s, 720p, no keyframes) as the draft tier; ~15 credits/s at 1080p; reference types include three-view character sheets, grids, storyboards, wireframes.
- **Seedance 1.5 Pro native audio-video** (video-generation §12): joint audio-video in a single pass with millisecond-precision lip-sync across 8 languages + Chinese dialects (ByteDance paper, arXiv Dec 15, 2025); fixed parameters 24 fps, 4–12 s, 480/720/1080p; `camera_fixed` toggle; `flex` offline tier at 50% price; BytePlus Draft Sample Mode as the platform version of the draft-first workflow.
- **In-engine game capture — locked clock** (animation-and-games §B9): Unity `Time.captureFramerate = 30`, frames out as 1920×1080 JPGs; drive `Camera.main` yourself, freeze/script AI, 6 warm-up frames; shot-list-first (2.5–5 s shots, 4–6 shots, hook in first 3 s, 20–30 s total); browser/WebGL virtual-clock equivalent; clips carry SFX only, music/titles in post, −14 LUFS; wall-clock ≠ playback time — key beats off the frame-locked counter. Closes the founding release's open question #1 (games sourcing).
- **Nano Banana Pro re-verified** (image-generation §7): Google's own prompting guide read in full (blog.google, Nov 20, 2025) — up to 14 reference images, role-assignment wording, factual-accuracy constraints for diagrams, brand-look draping onto 3D objects, Google's own limitations list. Closes the Dec 1 open item.

### Notes
- `updates/version-history.md` had no entries for v1.1.0–v1.1.3; a compact v1.1.3 entry was backfilled from the changelog in this pass. v1.1.0–v1.1.2 entries remain missing — backfill from their changelog sections in a later pass.
- December monthly re-verification still part-done: Seedance 2.5, Wan 3.0, MiniMax H3, FLUX 3, GPT Image 2.6 and the image-model rows have not yet been re-checked against current official docs.

## [1.1.3] — 2026-12-01

### Fixed
- **Sora 2 is retired — December monthly re-verification, part 1:** OpenAI discontinued the Sora web/app on April 26, 2026 and the Sora API (sora-2 / sora-2-pro) on September 24, 2026, with no one-to-one replacement (OpenAI Help Center, read 2026-12-01). The §10 Sora 2 guidance added 2026-11-30 is now annotated RETIRED in place (banner + archived §10.1 heading + retired §7 table row) — the prompt-craft rules (beats/counts, Dialogue block, palette anchors, one-change-at-a-time edits, strip-back remedy) transfer to Kling 4.0, Seedance 2.5, Gemini Omni and Runway Gen-4.5; the Sora-only parameters (Characters API, `seconds` parameter, 6× extension to 120 s) have no live equivalent. Nothing deleted, per the additive-only policy.

### Added
- **Runway Gen-4.5 + Aleph 2.0** (video-generation §7 table): Gen-4.5 (Dec 1, 2025) — 2–10 s clips, 720p, silent, 12 credits/s; Aleph 2.0 (May 21, 2026) — in-context editing of existing clips up to 30 s at 1080p, 28 credits/s; Runway's own named Gen-4.5 weak spots (causality errors, object permanence). Second-hand from Runway docs via Nov 2026 comparisons — flagged for re-verification.
- **Gemini Omni 1.2 Flash pricing/duration** (video-generation §11): ~$0.07/s at 720p, 3–15 s clips, 360p drafts upscalable to 1080p/4K; Omni 1.1 API calls auto-route to 1.2 from Dec 3, 2026; Veo 3.1 GA on Google Cloud until at least May 4, 2027.
- **I2V motion-prompt formula** (video-generation §13): [primary action] + [secondary environmental response] + [camera behavior] + [timing and intensity] + [details that remain stable]; frame-logically-complete rule (walking needs feet + floor in frame); long-take timeline (a 30 s take needs a destination or it lingers on its opening beat); sound perspective (distant subjects must not sound mic-close); Seedance Draft Mode (480p draft, 1080p render of the approved take only).
- **Human motion** (movement §9): anticipation–action–recovery (glance/shift → action → release/return); one material clue instead of generic "realistic physics"; the settle test — viewers judge weight by how things settle after they move.
- **Hands** (anatomy §3): four failure conditions to design against — contact with objects, crossing the face, rapid rotation, leaving the frame.
- **Facial expressions** (§4): emotional trajectory within one shot (concentration → joy) reads as performance; a frozen emotion reads as a still.
- **QC** (§8): repair-vs-regenerate decision table by defect; test at intended viewing size AND full resolution; generate 3–5 variations per prompt, pick the best 1–2 and note what worked.
- **Short-form evidence** (documentary-and-vlogging §6): Revid TikTok studies — POV beats selfie ~2× (139.9K vs 67K median); say less (under 40 chars speech 122.7K vs 300+ chars 67.7K median); AI videos win reach, lose approval (1.4M views vs 661.4K; 3.9% vs 7.7% like rate); platform AI-label rules, no distribution penalty. Caveats recorded in-module.

### Notes
- December monthly re-verification is only part-done: the full model table (Kling 4.0, Seedance 2.5, Wan 3.0, MiniMax H3, image models) has not yet been re-checked against current official docs; Gen-4.5/Aleph and Omni 1.2 details are second-hand and flagged. Veo 3.1's reported Dec 5, 2026 Flow exit was not independently confirmed and is not recorded as fact. Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## [1.1.2] — 2026-11-30

### Fixed
- **Video drift, finding 1 — skin colour accents amplify over the clip (Benchmark Run 001, Trial 3):** "one cheek slightly redder" grew frame by frame and the face broadened by 9 s; the low-intensity dose rule from v1.1 (Run 002, stills) does not hold across a clip. New rule in `core/prompt-discipline.md` §5 and `human-realism/facial-expressions.md`: for **video** prompts, drop skin colour accents entirely (preferred) or anchor them as constant across time ("the same faint redness on one cheek in every frame, never growing, never spreading"). Dose words remain the **image** rule only.
- **Video drift, finding 2 — closing expression escalates (Benchmark Run 001, Trial 3):** a specified "small half-smile" became an eyes-closed laugh at the tail. New rule in `core/prompt-discipline.md` §D (Beat contract) and `human-realism/facial-expressions.md` §6: write the tail as a **settled state with eyes open** — "eyes stay open, small closed-lip smile, face relaxed" — a state the clip can hold, not a peak it can overshoot. Both findings also added to the §7 failure-mode library.

### Notes
- Pushed to GitHub 2026-11-30 (commit c2cb4196, remote VERSION verified 1.1.2 — corrected 2026-12-01; the "local only" note below was stale). Next step: Trial 4 re-run of the same vlog brief with v1.1.2 to test whether the two fixes restore URI's margin (Trial 3 was a tie: D 80.7 vs E 80.4). Gate 3 (≥3-trial replication) and blind review still outstanding.

## [1.1.1] — 2026-11-30

### Added
- **Competitor distillation (the six skills ChatGPT recommends for AI realism, read in full):** prompt-discipline v1.1.1 A–H — states-not-negations with the exclusion-channel ruling; verbal-reinforcement asymmetry with the shots-vs-generations unit distinction; word allocation by predictability; the Beat contract (head → turn → tail); per-model token ceilings (Veo ~480-token truncation → 260–340-word working budget; Runway ~1,000 characters — practitioner-reported, flagged for re-verification); Punctum (one signature detail per shot); pick-two motion budget; UGC/documentary imperfection floor; P1–P6 failure taxonomy with a fixed repair order (texture last).
- **Seedance 2.5 production rules** (video-generation §12): reference role mapping with exclusion clauses, audio markup syntax, staged event scripts with written end states and trigger-before-reaction causality — plus the **Reverse-Director** reference-analysis workflow.
- **Three-panel character sheet** specification (anatomy): cool-grey seamless background, eyes get the most words, itemised wardrobe, new sheet per wardrobe change.
- **Cinematography additions:** blocking by stable objects + one-side-of-the-line (composition); geometry coherence check (lenses); key-to-fill ratios in stops + named mid-shot light-change mechanisms (lighting); operator reaction delay + caused-artifact trigger table (cameras).

### Notes
- Skipped as duplicative: soul0710/cinematic (vocabulary whose operational rules URI already has). Nothing extractable: DenisHumen/cinema-skills (AI-generation techniques not yet written). All additions attributed per-source in `research/references.md` and the research log.

## [1.1.0] — 2026-11-30

### Added
- **`core/prompt-discipline.md` (new core module):** the Priority Stack (Tier 1 Core — identity, camera relationship, one primary action — front-loaded in the first 1–2 sentences; Tier 2 Stage; Tier 3 Life; Tier 4 Texture), hard-requirement budgets (≤7 per video shot, ≤10 per image), conflict scan, numbers-to-beats conversion, restraint defaults, T2V/I2V/V2V mode rules, a symptom→cause→fix failure-mode library, the subtract-before-add iteration loop, and a 30-second pre-flight checklist.
- **Decision Engine Q0 — Camera-Relationship Lock** (v1.1 amendment): who/what the camera is, stated before Q1 and placed in the prompt's opening sentences; a wrong camera relationship is an automatic critical failure.
- **Quality Control acceptance gates:** no critical failure, net win vs the unprocessed baseline, ≥3-trial replication, and a regression rule (losses recorded with the same prominence as wins). URI publishes no universal pass-rate claim.
- **Validation §6 — acceptance protocol** for version changes, including logging external tester feedback.
- **Model-landscape refresh (same day, pre-release):** video-generation §11 — the long-take rule (30 s single-pass models: Kling 4.0, Seedance 2.5), keyframe + multi-reference locking as the enforceable consistency lock, targeted one-change edits (Kling 4.0, Gemini Omni), Gemini Omni replacing Veo in Google apps, Artificial Analysis blind-vote leaders (Wan 3.0 T2V, Seedance 2.5 I2V); image-generation §8 — Kling Image 4.0 set generation, Seedream 5.5, MiniMax H3-Image.
- **Anti-AI-Slop v1.1 addendum:** measured tell research (generated footage scores *cleaner* than real film on flicker/stability/quality — the core tell is missing imperfection), the too-clean vs wrong-fact tell families with generation-time fixes, and the temporal-window note behind the short-shots rule.

### Changed
- **Benchmark Run 001, Trial 2 (URI v1.1): 83.3 vs baseline 79.9 vs URI v1.0 74.9** — camera authenticity 45 → 90, no critical failures, with a prompt less than half the length of v1.0's. Gates 1–2 passed; replication (gate 3) and blind review outstanding, stated openly in the scorecard.
- Facial-expressions module: Run 002 calibration note (dose words for skin colour accents; anchor light temperature when the brief fixes it).

### Reason
External testers reported URI v1.0 prompts producing worse output than plain briefs — matching URI's own Run 001 Trial 1 loss. Diagnosis, from Aelia Vision, Pippit (citing CVPR 2025 T2V-CompBench), Creatide and PixVerse: requirement overload without priority; models pattern-match and resolve overload toward the most typical interpretation.

## [1.0.1] — 2026-11-30

### Added
- **Sora 2 (official OpenAI guide):** Characters API identity lock (2–4 s reference clip, max 2 characters per generation), sora-2 720p / sora-2-pro up to 1080p, duration 4–20 s as an API parameter, extension using the full clip as context (up to 6× = 120 s), actions in beats/counts, separate labelled Dialogue block, palette anchors (3–5 named colours), one-change-at-a-time edit discipline, strip-back remedy for misfiring shots, ultra-detailed director's-brief template — in `creative-domains/video-generation.md` §7 and new §10.
- **Input-strength hierarchy:** text-to-video < image-to-video < video-to-video (Runway) — use the lowest rung that can carry the shot (`creative-domains/video-generation.md` §10.3).
- **Sound as half of believability:** ask for the room, not a track; silent video gives AI away as fast as anything visual (`creative-domains/video-generation.md` §10.4).
- **Higgsfield Standard row** in the video model table: identity-locked character shots, same reference every session, never mix Higgsfield faces with Kling clips of the "same" character.
- **AI game trailers (tested practitioner sourcing):** model routing by shot type/genre, concept stills first (4–6), HUD/UI authenticity rule (never generate gameplay UI in-image — composite in post or use real engine captures), the gameplay-to-cinematic gap with on-screen "cinematic trailer" labelling, Kickstarter "accurately represent" rule, Valve/Steam trailer and AI-disclosure guidance — in `creative-domains/animation-and-games.md` §B8. Partly closes the founding release's open question #1 (games sourcing).
- **Gemini 3 Pro Image / Nano Banana Pro row** in the image model table: Google's [Subject]+[Action]+[Location]+[Composition]+[Style] formula, one job per reference image, quoted text for rendering, 1K/2K/4K output, SynthID watermark (`creative-domains/image-generation.md` §7).
- **Six separate video QC checks** (subject/background consistency, temporal flicker, motion smoothness, imaging quality, prompt adherence) with fixed pause points (opening/midpoint/ending/suspicious transition), plus the motion-smoothness >97% vs consistency ~26–28% finding and the CSIS 2024 51.2% human-detection baseline — in `core/quality-control.md` §7.
- **Research apparatus:** 2026-11-30 research-log entry and `research/references.md` §12 (6 new sources).

### Known limitations (carried forward)
- In-engine gameplay *capture* guidance (locked-clock recording) remains synthesis — a future pass should read the game-trailer capture skills and integrate it.
- Nano Banana Pro's Google prompting-guide details were read via a verbatim-quoting summary, not Google's own pages directly — re-verify against ai.google.dev in a later pass.
- Monthly model-parameter re-verification is due December 2026; this pass added new claims without re-checking the v1.0.0 model table.

## [1.0.0] — 2026-11-29

### Added
- Founding release of Universal Realism Intelligence (URI), built from a 40+-source deep-research pass over photography/cinematography practice, human gaze/blink/lip-sync science, environment-realism workflows, anti-slop design systems, and finishing/QC practice.
- `SKILL.md` entry point with module map, the six laws, capability-aware instructions and the honesty rule.
- **core/** — realism principles, the 10-question Realism Decision Engine, the 12-dimension 0–100 Quality Control framework with the critical-failure rule, and the Anti-AI-Slop tell catalogue (cause → fix).
- **environments/** — urban, indoor, natural, aerial, weather & atmosphere modules (layers + contact + cause-and-effect + entropy pass method).
- **human-realism/** — anatomy, facial expressions (gaze/blink numbers, 9-emotion physical-tell table), movement/biomechanics, speech & lip-sync (phoneme→viseme), interaction (listening behaviour, conversation, vlogging, speaking).
- **cinematography/** — cameras & shooting grammars, lenses, motivated lighting, composition, colour science (13 film-stock behaviour recipes).
- **materials/** — surface realism blocks for 18 materials; physical properties (reflection, wear, dirt accumulation, weathering, contact).
- **creative-domains/** — image generation, video generation, websites & UI, slides & presentations, animation & games, documentary & vlogging.
- **examples/** — worked naive→URI examples for images, video, websites, plus two illustrative evaluation scorecards (labelled as illustrative, not benchmark runs).
- **research/** — grouped references database, founding research log (including what could not be verified), and the 15-task validation/benchmark protocol with empty result templates.
- **updates/** — additive-only update policy and version history.

### Known limitations (recorded openly)
- The games/gameplay guidance rests on thinner sourcing than photo/video/web — flagged in the research log for strengthening.
- Film-stock prompt effects are qualitative art-direction shorthand from single tests, not calibrated colour science.
- Model-specific parameters churn monthly and are scheduled for re-verification.
- No benchmark runs have been executed yet; all result tables are intentionally empty.
