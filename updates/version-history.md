# Version History — URI

Purpose: the dated record of every URI release — what each version contains and what changed — following the rules in `update-policy.md`.

Versions are preserved, never rewritten. New entries are appended at the top.

## v1.6.19 — 2027-01-02 — Daily update: ASTER mover/response split; WorldBind trusted-keyframe memory; YiMu chunk direction; SignDiT hand reliability
- **Type:** technique additions (PATCH per update policy §4).
- **Added:** video-generation §35 (mover path vs downstream-response brief + contact process QC; trusted keyframes never overwritten, gated write-back, revisit probes; 17-frame chunk direction with pauses as beats); human-realism/movement §13 (hands scored separately, orientation/depth/occlusion named, one-factor repair). References §44; research-log 2027-01-02.
- **Research basis:** Li et al. arXiv:2612.49319 abstract, Wu et al. WorldBind project page (arXiv:2612.47186), YiMu-VidGen/YiMu-v1 model card, He et al. arXiv:2612.47450 abstract — all read in full; abstract/project-page/author-benchmark caveats flagged in-module.
- **Re-verification:** January cycle due this month (monthly model-parameter re-check per update-policy §5) — not done this run.


## v1.6.18 — 2027-01-01 — Daily update: Spacetimer space+time reshoot; LiveHuman-Omni attribute-leak QC; byvfx render/EXR passes
- **Type:** technique additions (PATCH per update policy §4).
- **Added:** video-generation §34 (camera-path/time-map separation, correspondence-carried instruction, revealed-region QC, licence/hardware honesty; attribute ownership + per-character assignment audit, preview-select); image-generation §21 (pass-driven per-region surface prompts, still-to-EXR comp handles, matte fallbacks, float-container honesty). References §43; research-log 2027-01-01.
- **Research basis:** Rozumny et al. arXiv:2612.47338 abstract + facebook/spacetimer model card, Li et al. arXiv:2612.42025 abstract, byvfx/comfyui-workflows README — all read in full; abstract-only/author-run caveats flagged in-module.
- **Re-verification:** January cycle due this month (monthly model-parameter re-check per update-policy §5) — not done this run.

## v1.6.17 — 2026-12-31 — Daily update: MAGI-2.5 70-reference budget; tested Muse Video 2 performance direction
- **Type:** technique additions (PATCH per update policy §4).
- **Added:** video-generation §33 (MAGI-2.5 capacity/pricing/agent-claim audit; Muse Video 2 emotion-as-body-sequence, cause chains, boring-light fix, only-light surface list, length/dialogue budgets). References §42; research-log 2026-12-31.
- **Research basis:** Poixe AI MAGI-2.5 report (Dec 30, 2026) and Fliki Muse Video 2 tested guide (updated Dec 30, 2026, 20 clips) — both read in full; press-synthesis/vendor-platform caveats flagged in-module. VVAVE FLUX 3.1 Dec 30 report read but not added (conflicts with existing coverage, primary unread).
- **Re-verification:** not due (December cycle done).

## v1.6.16 — 2026-12-30 — Daily update: MAGI field routing + visible-cue triggers; GIFGen-Bench loop/camera probes
- **Type:** technique additions (PATCH per update policy §4).
- **Added:** video-generation §32 (MAGI reference field routing, visible-cue camera/dialogue triggers, one-timeline joint-audio score, quantized-audio fragility test, open/hosted/commercial routing); animation-and-games §A9 (fidelity/consistency/camera/loop scored separately, three probes, short-sheet rule, plan-cut-review-one-repair wrapper). References §41; research-log 2026-12-30.
- **Research basis:** AI Bacon MAGI-2 report (Dec 30, 2026), PoYo MAGI-2.5 prompt guide (Dec 29, 2026), Li et al. arXiv:2612.44940 abstract (Dec 28, 2026) + AI Weekly report (Dec 29, 2026) — all read in full; second-hand/vendor/authors'-benchmark caveats flagged in-module.
- **Re-verification:** not due (December cycle done).

## v1.6.15 — 2026-12-29 — Daily update: Slop Bench model-specific anti-slop; Model Jutsu person-swap preservation; Duo 1.2 full-duplex claim audit
- **Type:** technique additions (PATCH per update policy §4).
- **Added:** websites-and-ui §8 (benchmark anti-slop setups against nothing-installed per model; one-line layout rule; DESIGN.md ownership; tells+cost+invention scoring), video-generation §31 (person-swap preservation: mapping sentence, clothes source, untouched-shot verification, limits/licence), speech-and-lipsync §15 (full-duplex turn-taking QC, long-session degradation test, distilled-overlay honesty). References §40; research-log 2026-12-29.
- **Research basis:** daily.dev Slop Bench repo (read Dec 29, 2026), Model Chief Model Jutsu guide (Dec 28, 2026), alfw.ai Duo 1.2 analysis (Dec 28, 2026) — all read in full; checker-only/single-tester/vendor-claim caveats flagged in-module.
- **Re-verification:** not due (December cycle done).

## v1.6.14 — 2026-12-28 — Daily update: Pygmalion depiction-freeze; PuLID weight-by-distance; checker-argues-back
- **Type:** technique additions (PATCH per update policy §4).
- **Added:** video-generation §30 (depiction inventory, freeze routes ranked, conjuring QC, depiction pass); image-generation §20 (PuLID weight/`start_at` by shot distance, profile rotation trick, contact-sheet QC); animation-and-games §A8 (decide-before-drawing, voice-first timing, measure-then-look checker gate). References §39; research-log 2026-12-28.
- **Research basis:** Che et al. arXiv:2612.35704 abstract (Dec 21, 2026); SceneHut PuLID guide (Dec 23, 2026); Faceless AI Guide Awesome Video Skills discussion (checked Dec 28, 2026). None run by URI — flagged in-module.
- **Re-verification:** not due (December cycle done).

## v1.6.13 — 2026-12-27 — Daily update: latent chaining + airlock (H3 Motion Context); verify-before-render (Bloodshot)
- **Type:** technique additions (PATCH per update policy §4).
- **Added:** video-generation §29 (latent-space chaining vs pixel round trip, two-second airlock, union-contradiction trap, timecode budgeting, seam probe, chain decay); animation-and-games §A7 (deterministic frame function, CPU verify-all-frames, beat-still approval, typed-parameter A/B, one beat grid). References §38; research-log 2026-12-27.
- **Research basis:** ComfyUI-H3-Motion-Context README (primary, v1.0.0 Dec 25, 2026) + Camera Not Found/AI Film HQ reports; anomalyco/bloodshot README (primary, Dec 25, 2026) + Fervor briefing Dec 26. Neither tool run by URI — flagged in-module.
- **Re-verification:** not due (December cycle done).

## v1.6.12 — 2026-12-26 — Daily update: PixRenderer structure-first rendering; Ideogram 4.6 Layerize
- **Type:** technique additions (PATCH per update policy §4).
- **Added:** video-generation §28 (grey-box structure-first rendering, leak control, unreleased-engine headline audit); image-generation §19 (flat-to-layered decomposition, editable_text default trap, shadow ownership, invented-background QC). References §37; research-log 2026-12-26.
- **Research basis:** Faceless AI Guide PixRenderer desk report (checked Dec 25, 2026, untested — flagged), Ideogram official Layerize docs (primary, updated Dec 23, 2026); Layerize pricing second-hand.
- **Re-verification:** not due (December cycle done).

## v1.6.11 — 2026-12-25 — Daily update: Yuzu 45 s beat sheet; product lettering lock; StateFlow out-of-sight evolution
- **Type:** technique additions (PATCH per update policy §4).
- **Added:** video-generation §27 (five-beat sheet for 45 s single takes, dialogue/sound budgets, rehearsal ladder; three-photo product lettering lock with letter-by-letter spelling); animation-and-games §B15 (out-of-sight state evolution, progression test). References §36; research-log 2026-12-25.
- **Research basis:** PixAI primary announcement (Dec 24, 2026), Faceless AI Guide desk masterclass (checked Dec 25, 2026, untested — flagged), RefVid one-clip vendor test (Dec 25, 2026), StateFlow project page (HKU + Adobe Research).
- **Re-verification:** not due (December cycle done).

## v1.6.10 — 2026-12-24 — Daily update: code-built editable scenes (GPT-Ada); omission inheritance; two-pass QC
- **Type:** technique additions (PATCH per update policy §4).
- **Added:** animation-and-games §B14 (element-separated code/3D production, physics-as-simulation brief, Voyager-only honesty); image-generation §18 (reference omission inheritance, plain-product rule, identity anchors); quality-control §15 (compliance vs plausibility, mirror/stray-print/set-light checks). References §35; research-log 2026-12-24.
- **Research basis:** OpenAI primary post (Dec 23, 2026), VyneCraft (Dec 24, 2026) and Novoads (Dec 23, 2026) tests, all read in full; vendor/single-run limits flagged in-module.
- **Re-verification:** not due (December cycle done).

## v1.6.9 — 2026-12-23 — Daily update: upscale mode arithmetic (FLUX V2); editable worlds (Hy World 3)
- **Type:** technique additions (PATCH per update policy §4).
- **Added:** quality-control §14 (Precise vs Creative upscale routing, 720p faithful-4K floor, output-based budgeting); animation-and-games §B13 (object-separable worlds, white-box first, geometry-below-threshold reading, separation/contact QC). References §34; research-log 2026-12-23.
- **Research basis:** alfw.ai (Dec 22, 2026) and Tested Intelligence (Dec 22, 2026), both read in full; vendor-side, access-limited, flagged in-module.
- **Re-verification:** not due (December cycle done).

## v1.6.8 — 2026-12-22 — Daily update: persistent-world routing (Martel vs Seed-World)
- **Type:** technique additions (PATCH per update policy §4).
- **Added:** animation-and-games §B12 (explicit-geometry vs streamed world routing; return/relight/locality/replay QC; demo-dressing check). References §33; research-log 2026-12-22.
- **Research basis:** World Labs Martel post Dec 21, 2026 and Senrama Seed-World 1.0 Preview Dec 16, 2026 — both read in full; vendor-side, access-limited (research/invite-only), flagged in-module.
- **Re-verification:** not due (December cycle done).

## v1.6.7 — 2026-12-21 — Search-visibility recheck: Bing sitemap Success (17/17); Google still "Couldn't fetch", resubmitted
- **Type:** documentation / verification (PATCH).
- **Verified:** Bing Webmaster sitemap Success, 17 discovered, 0 errors (2026-12-18 crawl); GSC 1 page indexed, 0 not indexed.
- **Failed/pending:** Google sitemap "Couldn't fetch" since 2026-12-18, 0 discovered; resubmitted 2026-12-21, re-read pending. Diagnosis: no site-side defect (valid live sitemap, no robots block, no noindex). Dashboard updated honestly; indexing of all pages unconfirmed.
- **Fixed:** stale version strings in docs footers/schema/llms.txt synced; seo_check PASS.

## v1.6.6 — 2026-12-21 — Daily update: casting audition + relight; photographic harness; exact-parts split; Kimodo motion library
- **Type:** technique additions (PATCH per update policy §4).
- **Added:** image-generation §§16–17 (casting audition + relight test; photographic harness for code-rendered stills), video-generation §26 (exact-parts split: shader label projection, OSM flyover, Poser3D control exports), animation-and-games §B11 (Kimodo generate-once/bake-many motion library). References §32; research-log 2026-12-21.
- **Research basis:** CinemaDrop casting test Dec 21, 2026; arXiv:2612.27210 (Dec 16) + Harness Hub adversarial review Dec 21; Fervor Creative AI briefing Dec 20 — all read in full; single-tester/preprint/community-repo caveats flagged in-module.
- **Re-verification:** not due (December cycle done; indexing recheck due Dec 21, separate pass).

## v1.6.5 — 2026-12-20 — Daily update: Astra director loop; name+traits evidence; muted lip-read QC
- **Type:** technique additions (PATCH per update policy §4).
- **Added:** animation-and-games §A6 (code-rendered directing), cinematography/lenses dated addition (name + visible traits), speech-and-lipsync §14 (muted lip-read QC + blind-critic warning). References §31; research-log 2026-12-20.
- **Research basis:** wluha Astra guide Dec 13, Angarum Media (checked Dec 19), Chernev arXiv:2612.05183 — all read in full; second-hand items flagged in-module.
- **Re-verification:** not due (December cycle done; indexing recheck due Dec 21).

## v1.6.4 — 2026-12-19 — Daily update: Soul 2.0 three-lock stack; Xmax X2.2 edit-reality
- **Type:** technique additions (PATCH per update policy §4).
- **Added:** Higgsfield Soul 2.0 §15 (image-generation) — Soul ID / Moodboards / Soul HEX as three separate consistency locks, stills → Cinema Studio handoff; Xmax X2.2 §25 (video-generation) — real-time edit-reality routing rule + close-up stress test. References §30; research-log 2026-12-19.
- **Research basis:** Higgsfield PR Newswire release Dec 18, 2026 and Xmax AI PR Newswire release Dec 19, 2026, both read in full; vendor claims untested, flagged in-module.
- **Re-verification:** not due (December cycle done; standing second-hand items remain flagged).

## v1.6.3 — 2026-12-18 — Directory listings tracker (backfilled entry, 2026-12-19)
- **Type:** documentation (PATCH). Directory listings tracker (`updates/directory-listings.md`); skills.sh listing triggered via verified install, other submissions pending/honestly marked. See CHANGELOG [1.6.3].

## v1.6.2 — 2026-12-18 — Keyword search audit (backfilled entry, 2026-12-19)
- **Type:** documentation (PATCH). Keyword search audit (12 queries, URI not yet in top results), FAQ/heading gaps, Skills CLI route untested. See CHANGELOG [1.6.2].

## v1.6.1 — 2026-12-18 — Master prompt completion pass

Evidence status definitions, off-page opportunities (not submitted), indexing table + monitoring cadence, extended seo_check validator.

## v1.6.0 — 2026-12-18 — Ultimate SEO + AEO + GEO optimization

Audit-first gap fixes: BreadcrumbList schema, FAQ expansion, crawler policy + explicit robots groups, keyword/topic map, seo_check.py validator (PASS), entity/contrast/CLS fixes. AI visibility baseline NOT RUN; indexing unconfirmed.

## v1.5.1 — 2026-12-18 — Search Visibility Validation
- **Type:** status/documentation update (PATCH per update policy §4).
- **Recorded:** Google Search Console property verified via HTML tag; sitemap submitted/resubmitted, status "Couldn't fetch", 0 discovered (sitemap URL loads valid XML live — pending Google fetch, recheck later). Bing Webmaster: site imported from Search Console, sitemap submitted successfully, Processing, 0 errors/warnings, 0 URLs discovered so far. Indexing unknown, not claimed.
- **Research basis:** owner login + browser verification 2026-12-18; dashboard `updates/seo-geo-dashboard.md` updated.

---
## v1.5.0 — 2026-12-18 — SEO + GEO discoverability track
- **Type:** new public page + site-wide metadata (MINOR per update policy §4).
- **Added:** fair comparison page, llms.txt, SEO/GEO dashboard, completed structured data (SoftwareApplication/FAQPage/WebPage), Twitter tags, homepage evidence-status card, gallery status on examples page, sitemap 17 URLs.
- **Research basis:** owner-approved parallel SEO/GEO track 2026-12-18; audit-first, gaps only. Search Console/Bing verification pending owner login; indexing unknown, not claimed.

---
## v1.4.0 — 2026-12-18 — Validation framework expansion (Phase 2 central)
- **Type:** substantially expanded module (MINOR per update policy §4).
- **Added:** falsifiable hypotheses incl. null, 15-task distinct-challenge matrix, separate image/video protocols, blind-review form, reproducibility metadata, failed-run documentation, publication policy in `research/validation.md`; adapter supported/approximated/unsupported field boundaries; specification boundaries §5.
- **Corrected (with source):** docs changelog mislabelled v1.3.1 entry and missing entries; this file's missing v1.3.0–v1.3.2 entries (below).
- **Research basis:** owner-approved credibility-first roadmap 2026-12-18; no new results claimed.

---
## v1.3.2 — 2026-12-18 — Website UI fix
- **Type:** corrections (PATCH). Responsive breakpoints after UI review found 360px nav overflow; retested 360/768/1024/1440, no horizontal overflow.

---
## v1.3.1 — 2026-12-18 — Independent validation milestone
- **Type:** validation (PATCH). Scene audit/independent review/gates on A/B images (unblinded, not proof), UI browser review, evidence dashboard, run sheets NOT RUN pending cost approval.

---
## v1.3.0 — 2026-12-18 — Competitor-adoption upgrade
- **Type:** new modules (MINOR). Physical scene audit, independent reviewer, reference-first workflow, three-tier gates, example gallery, identity lock, browser UI audit, adapters, competitor landscape. Modules 28 → 31.

---
## v1.2.0 — 2026-12-18 — Cross-domain realism framework: specification, evidence, executable QC
- **Type:** new modules (MINOR per update policy §4).
- **Added:** core/realism-specification.md, research/evidence-policy.md (+11 evidence tags), tools/qc/ executable QC + template + sample output, benchmarks/multi-model-protocol.md.
- **Refined:** positioning to cross-domain framework + central loop.
- **Research basis:** external comparative analysis roadmap mapped against actual repo audit 2026-12-18; no new benchmark results.

---
## v1.1.22 — 2026-12-18 — Documentation website moved to docs/ for GitHub Pages
- **Type:** packaging fix. Pages branch deployment serves only root or `/docs`; site copied to `docs/` (canonical), `website/` frozen mirror, `.nojekyll` added, sitemap/robots on the Pages URL. Markdown guides unchanged. Pages enablement remains a one-time maintainer setting (`main` + `/docs`).

---
## v1.1.20 — 2026-12-18
- Packaging/discoverability/trust release from a full external repository audit: SKILL.md frontmatter, README honesty fixes (claim, badge, footer), Quick Start, full benchmark transparency, docs/ guides, SECURITY.md, validation workflow. No module research changed.
---

## Entry template (copy for every new version)

```markdown
## vX.Y.Z — YYYY-MM-DD — <short title>

- **Type:** founding release / technique additions / new module / restructure / corrections
- **Added:**
- **Refined:**
- **Corrected (with source):**
- **Conflicts documented:**
- **Research basis:** link to the research-log entry for this version
- **Re-verification:** model-specific claims checked this cycle (or "not due")
```

---

## v1.1.19 — 2026-12-18 — Eleven Lipsync; Hy Image 3.5 GA; PixVerse-Omni paper; Seedance 2.6 Dreamina opening

- **Type:** technique additions (one new model row, two launch technique sections, two refinements)
- **Added:** Eleven Lipsync §13 (speech-and-lipsync); Hy Image 3.5 row + §14 (image-generation); PixVerse-Omni §23 + V-Pitfalls QC checklist (video-generation); references §29.
- **Refined:** PixVerse V7 §7 row (Omni paper: 90 s not online, 30+5+5 paper cap); Seedance 2.6 §7 row (Dreamina open Dec 18, credit rates pending).
- **Corrected (with source):** Seedance 2.6 Flash 15 s 1080p ≈$5.98 (v1.1.18, Dec 17 list read) → **≈$2.92** on BytePlus list read Dec 18 (Fastlane updated Dec 18) — launch-week list prices move between reads; date every briefed price.
- **Conflicts documented:** paper ceiling (90 s) vs product ceiling (60 s) resolved in favour of the surface; vendor composite (+30%) vs dimension table (I2I realism −1.55%) resolved in favour of the worst relevant dimension.
- **Research basis:** research-log entry 2026-12-18; references §29.
- **Re-verification:** Seedance 2.6 watch item re-checked (Dreamina open, API/CapCut still closed — re-check credit rates + API); Eleven Lipsync price unpublished — re-check docs.

---

## v1.1.18 — 2026-12-17 — Muse Video 2 + Muse Image 2; Seedance 2.6 specs land

- **Type:** technique additions (two new model rows + one spec refinement)
- **Added:** Muse Video 2 row + §22 (video-generation); Muse Image 2 row + §13 (image-generation); references §28.
- **Refined:** Seedance 2.6 §7 row with published specs (4–30 s, 50 references, tiers, pricing, API still closed).
- **Corrected (with source):** stage-reported Seedance 2.6 "45 s / 70 references" falsified by ByteDance's own BytePlus/Dreamina pages (Fastlane, checked Dec 17) — Dec 16 keep-briefing-30 s decision vindicated.
- **Conflicts documented:** three long-video architectures (single pass §20 vs orchestrated edit §21 vs multi-shot-in-one-generation §22) resolved by structure; Seedance stage numbers vs model-card numbers resolved in favour of docs.
- **Research basis:** research-log entry 2026-12-17; references §28.
- **Re-verification:** Seedance 2.6 watch item re-checked (specs landed, API still closed — re-check when it opens); Muse AA Elo figures are launch-week reports, re-check on the board.

---

## v1.1.17 — 2026-12-16 — Seedance 2.6 launches at FORCE (specs unpublished); Google Flow agent; Nano Banana 3

- **Type:** Technique additions (patch).
- **Added:**
  - Seedance 2.6 model row + §21 launch discipline (`creative-domains/video-generation.md` §7/§21) — launched Dec 16, 2026 at FORCE Shanghai; transitional, 3.0 early 2027; no specs/API/pricing published; rumoured 45 s/70 refs unconfirmed.
  - Google Flow agent model row + §21 techniques (`creative-domains/video-generation.md` §7/§21) — Dec 15, 2026; 60 s multi-shot orchestrated edit in one thread; approve shot list first; exact-logo grounding; targeted fixes; Ultra early access.
  - Nano Banana 3 model row + §12 (`creative-domains/image-generation.md` §7/§12) — GA Dec 8, 2026 (gap closed); edit-precision model, layers/transparency/SVG, native 1K/2K, no seed/temperature; lock realism at 2K, generate in Pro/2.1 and edit in 3.
- **Refined:** §20 Seedance watch item resolved as launched-but-unspecified (watch note preserved; resolution in §21).
- **Corrected (with source):** none.
- **Conflicts documented:** Flow agent default Lyria soundtrack vs §14 score separation — resolved by deliverable type (§21).
- **Research basis:** `research/research-log.md` — 2026-12-16 entry; `research/references.md` §27.
- **Re-verification:** Google Flow announcement read first-hand (blog.google); Seedance 2.6 via single news-flash source, specs unpublished (flagged); Nano Banana 3 via two guides compiled from Google docs (flagged).

---

## v1.1.16 — 2026-12-15 — PixVerse V7 60 s single pass (Kung Fu Santa revealed); Kling 4.5 Preview; Runway Swap

- **Type:** Technique additions (patch).
- **Added:**
  - PixVerse V7 model row + §20 techniques (`creative-domains/video-generation.md` §7/§20) — launched Dec 15, 2026; 60 s single-pass with native audio (beta), 40 shots, 2K, 0.1 s timestamps, 50+5+5 references; Kung Fu Santa Preview confirmed as its preview build; no per-second price published.
  - Kling 4.5 Preview model row + draft-mode technique (`creative-domains/video-generation.md` §7/§20) — Dec 14, 2026; 3–45 s, Draft Mode 480p→1080p, 18+ dialogue languages, Precision Mode API; pricing/token ceiling second-hand, flagged.
  - Runway Swap model row + scaffold technique (`creative-domains/video-generation.md` §7/§20) — Dec 14, 2026; character/object/location replacement in existing footage, up to 29 references, limits unpublished.
  - Seedance FORCE watch item (`creative-domains/video-generation.md` §20) — debut Dec 16–18, "2.6" specs unconfirmed.
- **Refined:** Kung Fu Santa Preview row (§7) is now historical following the Dec 14 reveal; the row itself is preserved, the reveal is recorded in the V7 row and §20.
- **Corrected (with source):** none.
- **Conflicts documented:** §20 60 s single-pass vs §17's 3–8 s default — resolved by reference lock, as in §19.
- **Research basis:** `research/research-log.md` — 2026-12-15 entry; `research/references.md` §26.
- **Re-verification:** PixVerse and Kling press releases read first-hand (syndicated) today; Runway Swap via two reports of Runway's announcement (own page not read); Kling pricing/tokens and Seedance 2.6 second-hand, flagged.

---

## v1.1.15 — 2026-12-14 — HappyWan 45 s single pass; SenseNova Realita open-sourced; SANA-Video 2.5 open weights

- **Type:** Technique additions (patch).
- **Added:**
  - HappyWan model row + §19 techniques (`creative-domains/video-generation.md` §7/§19) — Alibaba, Dec 7, 2026; 2–45 s single pass, 70 references (50/10/10), $0.05/$0.10/$0.20 per second, Prime +36–40%, reference-video seconds billed on top of output, launch discount ended Dec 14 00:00 UTC, no tech report/benchmarks, "Black Falcon" unconfirmed. Time-band prompting + reference-pool budgeting.
  - SenseNova Realita model row + chunk-direction (`creative-domains/video-generation.md` §7/§19, `human-realism/speech-and-lipsync.md` §12) — SenseTime; code Dec 10, single-5090 FP8 Dec 11, press release + enterprise API Dec 14, 2026; 17-frame chunks (~0.71 s), global + motion prompt grammar, Ref2VA/RefA2V/RefA2VA modes, 24 h consistency vendor-claimed (flagged), 4–8× RTX 5090 for real time, Apache-2.0 code over MiniMax-H3 base terms (EU/US/UK/South Korea excluded).
  - SANA-Video 2.5 model row + prompt grammar (`creative-domains/video-generation.md` §7/§19, `human-realism/speech-and-lipsync.md` §12) — NVIDIA weights Dec 7, 2026; 16B, 5/10/15 s at 1344×768, English/Chinese dialogue, three-section prompt with `<d>` dialogue tags, short prompts out of distribution, few-step 4/8 no-CFG vs 30-step base.
- **Refined:** none.
- **Corrected (with source):** none.
- **Conflicts documented:** §19 long-take rule vs §17's 3–8 s default — resolved by context (reference/keyframe lock present or not).
- **Research basis:** `research/research-log.md` — 2026-12-14 entry; `research/references.md` §25.
- **Re-verification:** SenseTime press release and NVIDIA model card read first-hand today; HappyWan via fal/Alibaba listings compiled by four outlets (no vendor tech report exists). Standing second-hand items unchanged.

---

## v1.1.14 — 2026-12-13 — Midjourney V9 default; V8 timeline corrected; Kung Fu Santa Preview takes I2V #1; both boards first-hand

- **Type:** Technique additions + corrections (patch).
- **Added:**
  - Midjourney V9 model row (`creative-domains/image-generation.md` §7) — default since Dec 9, 2026; prompts up to 4× longer, paragraph-length text in images and simple diagrams hold, live preview in the web prompt bar, `--thinking` first-pass mode, new 4K upscaler (4096px, 2.5 GPU min), HD now 2 GPU min (~54% more); **the edit-model trap:** V9 has no edit model of its own — edits run through the V8.2 Edit Model and return a V8.2 image; Omni Reference / Niji / Turbo not supported yet; `--tile x` / `--tile y`; fallback `--v 8.2`. Vendor docs behind Cloudflare — cross-checked against four outlets, flagged.
  - Kung Fu Santa Preview model row (`creative-domains/video-generation.md` §7) — stealth model appeared Dec 12, 2026; #1 I2V with audio (1,172 Elo) and #1 silent I2V (1,162), #4 T2V (1,170); maker unknown, no website/price/API/release date — arena-only, a benchmark not a tool.
  - Both AA boards read first-hand (`creative-domains/video-generation.md` §11 addendum) — T2V Agnes 1,175 · Utopai X 1,173 · Wan 3.0 1,171 · Kung Fu Santa 1,170 (new) · MiniMax H3 1,162 · Hyperflow 1,155 · Seedance 2.5 1,152 · FLUX 3 Max 1,150 · Gemini Omni Flash 1.2 1,149 · MAGI-2 1,148 · HeyGen 1,147 · Kling 4.0 1,143; I2V Kung Fu Santa 1,172 · MAGI-2 1,157 (#2) · Seedance 2.5 1,156 · Utopai X 1,148 · Boreal-H3 1,140 · Seedance 2.0 1,139 · Kling 4.0 1,136 · Wan 3.0 1,107; new entries HiDream-O1-Video-1.1 (#11), P-Video-2-Pro (#15), Pika H3 Flex (#16, another open-weights H3), Vidu Q4 Preview (#27).
- **Corrected (with source):**
  - Midjourney V8 timeline (`creative-domains/image-generation.md` §7 V8 row + V7-row note) — the Dec 12 row said V8 "launched Dec 2026, alpha website only"; the alpha was Mar 17, 2026, V8.1 Apr 14 (default Jun 10), V8.2 Jul 24 (default until Dec 8, 2026). Corrected against Midjourney's own Version help article via aiformortals, read in full. V8.2 Edit Model replaces Omni Reference / Character Reference / Retexture; `--oref`/`--cref` rejected on V8.2, old `--q` and `::` weights do not work; Relax switched on after the alpha (Standard/Pro/Mega).
  - MAGI-2 I2V standing (video-generation §7 row, in place) — now #2 I2V (1,157); Kung Fu Santa Preview took #1 Dec 12. Boreal-H3 1,140 (was 1,141) and Agnes 1,175 (was 1,176) — 1-point vote noise.
- **Conflicts documented:** none new.
- **Research basis:** `research/research-log.md` — 2026-12-13 entry; `research/references.md` §24.
- **Re-verification:** both AA boards read first-hand today; Midjourney V9/V8 vendor docs remain Cloudflare-blocked (cross-checked, flagged). Standing second-hand items unchanged (Veo 3.1 Cloud pricing/Lite credits, BytePlus Seedance 2.5 guide, FLUX 3.1 Video vendor docs).

---

## v1.1.13 — 2026-12-12 — Kling 4.0 4K/HDR live; Midjourney V8; Boreal-H3; Vidu S3 vendor-verified; I2V board first-hand

- **Type:** Technique additions + corrections (patch).
- **Added:**
  - Midjourney V8 model row (`creative-domains/image-generation.md` §7) — launched Dec 2026, alpha website only; ~5× faster, native 2K via `--hd`, `--q 4` coherence, better short-text rendering, Relax mode unavailable, sref/moodboard 4× cost, `--hd` is a new image not an upscale, fixed seed + small prompt change holds composition (~94%); brief V7 for production until V8 leaves alpha. Alpha-stage, practitioner-tested (geeky-gadgets read in full); vendor release notes not read directly.
  - Boreal-H3 model row (`creative-domains/video-generation.md` §7) — Creatify Labs, Oct 2, 2026; H3 post-train for ads; #4 I2V with audio (1,141 Elo); $2.42/min; I2V-only; arena-only, self-reported ad figures NOT added.
  - Vidu S3 vendor verification (§7 row + `creative-domains/animation-and-games.md` §B10; closes the Dec 11 open item) — HF model card read in full (published Dec 8, 2026): weights GensPI/Vidu-S3, code github.com/shengshu-ai/Vidu-S3, arXiv 2612.05429; four checkpoints confirmed; access gated; S3-Game still no weights.
  - I2V board read first-hand (§11 addendum; closes the second-hand flag on I2V figures): MAGI-2 1,158 (#1) · Seedance 2.5 1,156 · Utopai X 1,148 · Boreal-H3 1,141 · Seedance 2.0 1,139 · Kling 4.0 1,137 · Wan 3.0 1,110. T2V re-checked: top unchanged.
- **Corrected (with source):**
  - Kling 4.0 native 4K + 10-bit HDR now LIVE (§11 + §15; closes the Dec 11 open item): Kling's own API changelog 11/19/2026 — `settings.resolution: "4k"`, `settings.dynamic_range: "hdr"` at 1080p/4K; settings-not-prompt-words technique; 4K 3.5 units/s, HDR +0.5/+0.3 units/s (pricing-page figures via tracker reads); HDR delivery HEVC/BT.2020/HLG MP4 (Runware docs, second-hand); Kling's own pages still disagree (feature page said "coming soon" Nov 20–21) — changelog wins; 2-minute extension still coming soon.
  - MAGI-2 I2V standing (§7 row, in place): outright #1 at 1,158 — the Dec 11 "ties #1" note was second-hand via rctv, now confirmed first-hand.
- **Research basis:** `research/research-log.md` — 2026-12-12 entry.
- **Re-verification:** T2V and I2V board figures now both read first-hand. Remaining second-hand items: Veo 3.1 Cloud $0.40/s and Lite 10-credit figures; BytePlus Seedance 2.5 guide via ClipNovia; FLUX 3.1 Video vendor docs; Midjourney V8 vendor release notes.
- **Status:** GitHub sync per run report. Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## v1.1.12 — 2026-12-11 — Agnes Video 3.0 Preview takes the arena; H3 post-train family; Vidu S3 real-time streaming; deliberate-imperfection kit

- **Type:** Technique additions (patch).
- **Added:**
  - Agnes Video 3.0 Preview model row (`creative-domains/video-generation.md` §7) — announced Dec 9, 2026; MiniMax H3 post-train; #1 on the AA T2V board (1,176 Elo); 1080P fixed, $0.08/s, up to 15 s claimed; T2V only, no I2V yet; Agent Plan credits; async polling (vendor docs read in full; audio and 15 s cap are launch-post claims, not in the API reference).
  - Utopai X + Hyperflow H3 model rows (§7; closes the Dec 10 open item) — Utopai X (Sep 30, 2026; H3 post-train; #2 T2V 1,173, #1 silent 1,144; PAI platform only, no public API); Hyperflow H3 (Sep 2026; open H3 add-on cutting generation steps; #5 T2V 1,156; open weights).
  - MAGI-2 model row (§7) — Sand.ai, Nov 24, 2026; T2V 1,150 (#7 tied), silent #2 (1,144); I2V #1 ties second-hand via rctv; arena-only, no technique attached.
  - Vidu S3 model row (§7) + new games §B10 (`creative-domains/animation-and-games.md`) — weights + code Dec 7, 2026; 1080p real-time streaming in ~0.5 s chunks; S3-Avatar + S3-Editing; Avatar Pro 132.8B MoE / 23.6B active; S3-Game paper-only; community license excludes US/EU/UK/KR without written permission, $1M revenue threshold.
  - FLUX 3.1 Video note (§7 FLUX 3 Max row; second-hand via orcarouter) — shipped Dec 9, 2026; up to 8 mixed references, 5–20 s, HD–UHD, audio included; promo halves the rate card until Dec 23, repricing Dec 24.
  - New video-generation §18 — the board's top is one H3 family; route by access first; buy handles (never plan a deliverable at a model's duration ceiling); preview discipline (read the API reference, not the launch post); real-time streaming as a new job; price per Elo point as a routing number.
  - New image-generation §11 — deliberate-imperfection kit (SYNTX, Dec 10, 2026, read in full): spoil the exposure (1–2 faults per scene); optical flaws only with a bright source, never stacked; accidental-observer effect; freeze the motion not the pose; name the genre not the style; 4–7 dosing rule; close/medium shots for fantasy realism; hard flash as a presence device; creature materials named specifically; treat the character like an actor.
  - Arena refresh (§11 addendum; AA board read in full — closes the second-hand flag on the T2V board): Agnes 1,176 / Utopai X 1,173 / Wan 3.0 1,171 / H3 1,162 / Hyperflow 1,156 / Seedance 2.5-MAGI-2-FLUX 3 Max 1,150; silent board Utopai X / MAGI-2 / HeyGen 1,144.
- **Corrected (with source):**
  - Wan 3.0 arena standing (§7 row, in place): no longer #1 — Agnes (1,176) and Utopai X (1,173) lead the Dec 11 board; Wan 3.0 is #3 (1,171). Read on Artificial Analysis's own board, 2026-12-11.
- **Research basis:** `research/research-log.md` — 2026-12-11 entry.
- **Re-verification:** T2V board figures now read first-hand on Artificial Analysis's own board; I2V board figures still second-hand. Remaining second-hand items: Veo 3.1 Cloud $0.40/s and Lite 10-credit figures; BytePlus Seedance 2.5 guide via ClipNovia. New open item: Cinemadrop claims Kling 4.0 added native 4K and 10-bit HDR on Nov 19–20, 2026 — conflicts with URI's Dec 2/Dec 6 "coming soon" note; first-hand check against Kling's own release notes still owed. Vidu S3 vendor repo and arXiv paper not opened directly this pass (explainer reads only) — flagged in the module.
- **Status:** GitHub sync per run report. Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## v1.1.11 — 2026-12-10 — HappyHorse 1.1 model row; slow motion in post; export-frame chaining; QC interpolation/high-density rules

- **Type:** Technique additions (patch).
- **Added:**
  - HappyHorse 1.1 model row (`creative-domains/video-generation.md` §7) — Alibaba, Jun 23, 2026; 720p/1080p, 24 fps, 3–15 s; joint audio-video single pass; phoneme-level lip-sync in seven languages; reference-to-video 1–9 images (character1…character9); multi-shot in one prompt via timecode ranges; commercial use OK; caps at 1080p, no 4K; I2V lip-sync only when the source image shows a face (Artlist help page, read in full; arena figures second-hand, not in the module).
  - New video-generation §17 — slow motion in post, not in the prompt; export-frame chaining (approved clip's best frame as the next shot's start frame); default generation length 3–8 s with the §11 long-take rule as the locked-model exception; review order identity → hands → motion → flicker (Flova, Dec 9, 2026; therankmasters, Dec 2026 — both read in full).
  - New quality-control §12 — frame-interpolation ghosting check; high-density display rule (laptop screens are low-pass filters that hide micro-flicker); texture boiling fixed by context-aware enhancement, never sharpening; background instability fixed by separating the subject onto a stable plate; eye-tracking note (gaze concentrates on motion boundaries — check seams first).
  - New speech-and-lipsync §11 — review lip-sync at slower playback; dialogue-in-prompt rule for joint audio-video models; face-visible precondition for I2V lip-sync.
- **Conflicts documented:**
  - **Default length vs long take (policy §2 — recorded, resolved by context):** §17's 3–8 s default generation length conflicts with §11's 30 s long-take rule. Resolution: long takes only on Kling 4.0 / Seedance 2.5 where keyframes + reference locks hold the shot; everywhere else, 3–8 s per generation and build the sequence in the edit.
- **Research basis:** `research/research-log.md` — 2026-12-10 entry.
- **Re-verification:** No model claims re-checked this pass; December re-verification status unchanged (remaining second-hand items: Wan 3.0 / MiniMax H3 / FLUX 3 Max arena figures; Veo 3.1 Cloud $0.40/s and Lite 10-credit figures; BytePlus Seedance 2.5 guide via ClipNovia). HappyHorse arena figures second-hand (invideo, Aug 2026) and excluded from the module. Flova's "Seedance 2.5 lists 480p to 4K" conflicts with the verified 1080p 10-bit — not added. therankmasters' Sora 2 model-table row is stale (Sora retired Apr/Sep 2026, verified 2026-12-01) — rejected.
- **Status:** GitHub sync per run report. Trial 4 (v1.1.2 fixes) and blind review still outstanding.

## v1.1.10 — 2026-12-08 — Midjourney V7 deepening; stills fix ladder; anti-AI-look faults

- **Type:** Technique additions (patch).
- **Added:**
  - Midjourney V7 deepening (`creative-domains/image-generation.md` §7 row, dated refinement) — `--oref` replaces `--cref`; `--ow` 0–100; Draft Mode as the stills draft-first loop; opening-words weight; quality-word spam burns positional weight; `--s 25–100 + --style raw` photorealism combo; `--chaos` 0–20; personalization on by default; English prompts; V8.1 status (separate, not default).
  - Stills fix ladder + face-preserving edits + texture-to-framing + text rule + modest apertures (`creative-domains/image-generation.md` §10, new) — edit → retry one variable → regenerate → reframe; 3 controlled retries then switch model/method; face-preserving edit formula with preservation sentence and local mask; texture matched to shot scale; generate textless, add text in an editor; f/4 documentary block; do not stack flattering conditions; grain does not rescue plastic skin; imperfect composition specified; negative-set additions `over-sharpened, excessive bokeh`.
- **Refined:** Midjourney V7 row expanded from a two-line summary to a full reference/draft/wording guide; §8 negative set extended.
- **Corrected (with source):** None.
- **Conflicts documented:** Draft Mode cost/speed figures conflict between the two V7 sources — DigitBin: one-tenth GPU cost at 5× speed; Opten: 0.5× cost at 10× speed. Recorded in-module as conflicting, not resolved. (Note: QuestStudio's use-size diagnosis, Visiora's skin/single-light/negative guidance duplicate existing rules — cross-referenced, not re-added; Runway Aleph aggregator pages added nothing beyond the existing Aleph 2.0 row.)
- **Research basis:** 2026-12-08 daily update pass — see `research/research-log.md`, entry "2026-12-08 — Daily update v1.1.10"; sources in `research/references.md` §20.
- **Re-verification:** December monthly cycle, part 8 — no model re-verification this pass (stills-technique additions only). Still second-hand: arena figures for Wan 3.0 / MiniMax H3 / FLUX 3 Max, Veo 3.1 Cloud pricing and Lite credit cost, BytePlus Seedance 2.5 guide content (JS-gated page, via ClipNovia).

## v1.1.9 — 2026-12-07 — Production loop; Higgsfield Cinema Studio 4.0 vendor-verified

- **Type:** Technique additions + re-verification (patch).
- **Added:**
  - Production loop (`creative-domains/video-generation.md` §16) — four-layer diagnosis, frame-rate rule, aperture + light-level pairing, one focal length per scene, reference set per scene + stills-first, generation-mode decision rule, five-item exclusion cap, shot bible + continuity sheet, engine bake-off, export wider than final framing.
  - Ordered QA checklist, 20-attempt rule, five-word failure log, cut on motion, soft-not-sharp delivery (`core/quality-control.md` §11).
- **Refined:** Higgsfield Cinema Studio 4.0 row's Dec 3 second-hand flag removed — now verified against Higgsfield's own blog (updated Nov 5, 2026; features checked against the Help Center Oct 24, 2026); Soul ID 20–80 photos, 50 references, 30 s / 1080p cap, Colorgrade/Video Relight/speed ramps, vendor's own limits recorded.
- **Corrected (with source):** None.
- **Conflicts documented:** None. (Note: Orelon's "one dominant light source" and room-tone guidance duplicate existing lighting/sound rules — cross-referenced, not re-added; its prompt-layer order duplicates prompt-discipline + §15.)
- **Research basis:** 2026-12-07 daily update pass — see `research/research-log.md`, entry "2026-12-07 — Daily update v1.1.9"; sources in `research/references.md` §19.
- **Re-verification:** December monthly cycle, part 7 — Higgsfield Cinema Studio 4.0 verified first-party. Still second-hand: arena figures for Wan 3.0 / MiniMax H3 / FLUX 3 Max, Veo 3.1 Cloud pricing and Lite credit cost, BytePlus Seedance 2.5 guide content (JS-gated page, via ClipNovia).

## v1.1.8 — 2026-12-06 — Shot Card v2; Kling 4.0 first-hand; faceless-channel seams

- **Type:** Technique additions + re-verification (patch).
- **Added:**
  - Shot Card v2 (`creative-domains/video-generation.md` §15) — one card, reordered per model; reference-role binding; negatives rule; six words to cut; beat-density warning; 3-take check; camera-move precision.
  - Kling 4.0 first-hand confirmation (`creative-domains/video-generation.md` §15) — read on Kling's own User Guide today; 10-bit HDR and 2-minute extension still "coming soon".
  - Faceless channels (`creative-domains/documentary-and-vlogging.md` §7) — seams not the model: 3–5 s clips, AI/real mix, hands rule, melting pass, audio numbers, script/edit/account rules.
- **Refined:** Kling 4.0 row's Dec 2 press-release + tracker verification upgraded to first-hand (official guide read today); NOLGIA's Dec 3 read re-verified (no re-additions — era lock, score separation, five-panel sheet, take budget already in URI).
- **Corrected (with source):** None.
- **Conflicts documented:** None. (Note: ClipNovia states no controlled test of prompt order has been published — the reorder rule is what each maker's guide recommends, not a measured ranking; recorded in-module.)
- **Research basis:** 2026-12-06 daily update pass — see `research/research-log.md`, entry "2026-12-06 — Daily update v1.1.8"; sources in `research/references.md` §18.
- **Re-verification:** December monthly cycle, part 6 — Kling 4.0 verified first-hand against its official guide. Still second-hand: Higgsfield Cinema Studio 4.0, arena figures for Wan 3.0 / MiniMax H3 / FLUX 3 Max, Veo 3.1 Cloud pricing and Lite credit cost, BytePlus Seedance 2.5 guide content (JS-gated page, via ClipNovia).

## v1.1.7 — 2026-12-05 — Veo 3.1 Flow exit in effect; consequences-not-verbs; voice-first ads; Nano Banana Cloud guide

- **Type:** Technique additions + re-verification (patch).
- **Added:**
  - Veo 3.1 Flow exit, first-hand (`creative-domains/video-generation.md` §7) — read on Google Flow's help page on the day it took effect; Lite-only Flow, Omni 1.2 Flow specs, Cloud route; closes the Dec 4 open item.
  - "Consequences, not verbs" + restraint clause (`human-realism/movement.md` §12) — diminishing-sequence physics, "Realistic, not a monster", restraint reads as real.
  - Two-state sheet, real stock start frame, grayboxing, black-video performance transfer, Nano Banana→Veo keyframes, captured grain (`creative-domains/video-generation.md` §14).
  - Voice-first talking-ad workflow (`human-realism/speech-and-lipsync.md` §10) — lock voice first, script as spoken, accent naming, one take, three-spot check.
  - Nano Banana Pro Cloud-guide refinement (`creative-domains/image-generation.md` §7) — strong verb, positive framing, multimodal formula, semantic masking, text-first hack, context windows, C2PA/SynthID, Nano Banana 2 Lite/2.1; closes the Dec 4 known-limitation note.
- **Refined:** Veo row's Dec 2 tracker-verified exit note upgraded to first-hand on the effective date; Nano Banana Pro row's Dec 2 blog.google verification joined by the Cloud guide.
- **Corrected (with source):** None.
- **Conflicts documented:** None. (Note: elabsai's supermarket-tins regression recorded as a compositing fix, not a prompt fix — the baked-text rule has a known hard case.)
- **Research basis:** 2026-12-05 daily update pass — see `research/research-log.md`, entry "2026-12-05 — Daily update v1.1.7"; sources in `research/references.md` §17.
- **Re-verification:** December monthly cycle, part 5 — Veo 3.1 Flow exit verified first-hand; Nano Banana guides read on Google's own pages. Still second-hand: Higgsfield Cinema Studio 4.0, arena figures for Wan 3.0 / MiniMax H3 / FLUX 3 Max, Veo 3.1 Cloud pricing and Lite credit cost.

## v1.1.6 — 2026-12-04 — Runway re-verification closes; FLUX 3.1 Image; video post pass; physics-hint finding

- **Type:** Technique additions + re-verification (patch).
- **Added:**
  - Runway Gen-4.5 / Aleph 2.0 re-verification (`creative-domains/video-generation.md` §7) — read on runway.com/pricing directly; Aleph minimum + export surcharges; plan/rollover details; closes the Dec 1 open item.
  - FLUX 3.1 Image row (`creative-domains/image-generation.md` §7) — launched Dec 3, 2026; mask-based editing, hex codes, bounding boxes, in-image text editing.
  - New `core/quality-control.md` §10: video post pass (upscale → blur → grain 20–40% → desaturate 10–15%), yield budget (~25% usable), 10-second test, disclosure mechanics.
  - New `human-realism/movement.md` §11: T2VPhysBench finding (you can't prompt your way to gravity), slow-camera vocabulary, energy from the edit, medium-distance framing, head-turn cut.
  - Cast-the-face-first (`video-generation.md` §13, Recraft V4); disclosure-mechanics note (`core/anti-ai-slop.md`).
- **Refined:** Runway Gen-4.5/Aleph 2.0's Dec 1 second-hand flag removed — now first-hand verified against runway.com.
- **Corrected (with source):** None.
- **Conflicts documented:** None. (Note: BFL's "under 15 s" 16 MP claim vs its own chart's 13.0–20.5 s range — recorded as best-case, not range.)
- **Research basis:** 2026-12-04 daily update pass — see `research/research-log.md`, entry "2026-12-04 — Daily update v1.1.6"; sources in `research/references.md` §16.
- **Re-verification:** December monthly cycle, part 4 — Runway Gen-4.5/Aleph 2.0 verified first-hand; FLUX 3.1 Image added from BFL's own announcement. Still second-hand: Higgsfield Cinema Studio 4.0, arena figures for Wan 3.0 / MiniMax H3 / FLUX 3 Max; Veo 3.1 Flow exit Dec 5, 2026 (tomorrow).

## v1.1.5 — 2026-12-03 — December re-verification part 3; era lock, score separation, five-panel sheet

- **Type:** Technique additions + re-verification (patch).
- **Added:**
  - Wan 3.0 / MiniMax H3 / FLUX 3 Max model rows + Seedance 2.5 and Higgsfield Cinema Studio 4.0 extensions (`creative-domains/video-generation.md` §7).
  - Gemini Omni 1.2 multi-source verification + 1.1→1.2 auto-routing live today (`video-generation.md` §11).
  - Seedance 2.5 timestamp prompting + reference-clip length rule + task separation (`video-generation.md` §12).
  - New `video-generation.md` §14: era lock + anachronism sweep, score separation, plan-first pipeline.
  - Five-panel character sheet (`human-realism/anatomy.md`); hands restraint in dialogue (`human-realism/movement.md` §10); phonetic name spelling (`human-realism/speech-and-lipsync.md` §9); take-budget rule (`core/quality-control.md` §9).
  - GPT Image 2.6 Flare/Sunburst row (`creative-domains/image-generation.md` §7).
- **Refined:** Gemini Omni 1.2's Dec 1 second-hand flag upgraded to multi-source-verified (Google's own pages still not opened directly).
- **Corrected (with source):** None.
- **Conflicts documented:** None. (Note: Seedance 2.0 prompts with rapid 1-second cuts give glitchy results on 2.5 — re-time into whole-second beats, don't reuse; the 180-second mode is Dreamina-only, not an API feature.)
- **Research basis:** 2026-12-03 daily update pass — see `research/research-log.md`, entry "2026-12-03 — Daily update v1.1.5"; sources in `research/references.md` §15.
- **Re-verification:** December monthly cycle, part 3 — Wan 3.0, Seedance 2.5, MiniMax H3, FLUX 3 Max, GPT Image 2.6 and Gemini Omni 1.2 verified; Runway Gen-4.5/Aleph 2.0, Higgsfield Cinema Studio 4.0 and arena figures still second-hand; Veo 3.1 Flow exit Dec 5, 2026 (two days out).

## v1.1.4 — 2026-12-02 — Veo 3.1 Flow exit, Kling 4.0 verified, Seedance 1.5 Pro audio, locked-clock capture

- **Type:** Technique additions + corrections (patch).
- **Added:**
  - Veo 3.1 Flow exit confirmed (Dec 5, 2026; Lite stays in Flow; Cloud GA until at least May 4, 2027) — `creative-domains/video-generation.md` §7, §11.
  - Kling 4.0 vendor-verified specs + Flash tier + API/ultrawide availability + reference types (`video-generation.md` §11).
  - Seedance 1.5 Pro native joint audio-video, dialogue-markup surface rule, fixed-camera toggle, flex/draft pricing (`video-generation.md` §12).
  - Locked-clock in-engine game capture + shot-list-first + sound split (`creative-domains/animation-and-games.md` §B9) — closes the founding release's open question #1.
  - Nano Banana Pro re-verified against Google's own prompting guide (`creative-domains/image-generation.md` §7).
- **Refined:** Kling 4.0 10-bit HDR and 2-minute extension marked as roadmap ("coming soon"), not live.
- **Corrected (with source):** §11's "up to 10-bit HDR" for Kling 4.0 — press release vs Nov 17 product-checked tracker; tracker wins until HDR is seen in the product.
- **Conflicts documented:** Seedance dialogue markup — double quotes (API/Dreamina surface) vs `{}` (nigo-studio production workflow); use one convention per surface, never mix.
- **Research basis:** 2026-12-02 daily update pass — see `research/research-log.md`, entry "2026-12-02 — Daily update v1.1.4"; sources in `research/references.md` §14.
- **Re-verification:** December monthly cycle, part 2 — Kling 4.0 and Nano Banana Pro verified against vendor/Google sources; Veo 3.1 Flow exit tracker-verified (three sources citing Flow's help page). Seedance 2.5, Wan 3.0, MiniMax H3, FLUX 3, GPT Image 2.6 and image-model rows still unchecked.

## v1.1.3 — 2026-12-01 — Sora retirement, Runway Gen-4.5/Aleph 2.0, I2V motion formula (backfilled 2026-12-02 from CHANGELOG.md; version-history entry was missing)

- **Type:** Technique additions + retirement annotation (patch).
- **Added:** Sora 2 retirement annotation (OpenAI Help Center); Runway Gen-4.5 + Aleph 2.0; Gemini Omni 1.2 Flash pricing/duration; I2V motion-prompt formula, frame-logically-complete rule, long-take timeline, sound perspective, draft-first workflow; movement §9, anatomy §3, facial-expressions §4, quality-control §8, documentary-and-vlogging §6 additions; Revid short-form evidence.
- **Research basis:** 2026-12-01 daily update pass — see `research/research-log.md`, entry "2026-12-01 — Daily update v1.1.3"; sources in `research/references.md` §13.
- **Re-verification:** December monthly cycle, part 1 — Sora retirement verified against OpenAI's own pages; Gen-4.5/Aleph and Omni 1.2 second-hand, flagged.

## v1.0.1 — 2026-11-30 — Sora 2, AI game trailers, Nano Banana Pro, six-check QC

- **Type:** Technique additions (patch).
- **Added:**
  - Sora 2 official-guide material: Characters API identity lock, sora-2/sora-2-pro resolutions and duration parameters, full-clip-context extension (up to 120 s), beats/counts actions, Dialogue block, palette anchors, edit discipline, director's-brief template (`creative-domains/video-generation.md` §7, §10).
  - Input-strength hierarchy (text < image < video-to-video) and sound-as-half-of-believability (`video-generation.md` §10.3–10.4); Higgsfield Standard model row.
  - AI game-trailer routing, HUD authenticity rule, gameplay-to-cinematic gap and labelling/Steam/Kickstarter guidance (`creative-domains/animation-and-games.md` §B8).
  - Gemini 3 Pro Image / Nano Banana Pro model row (`creative-domains/image-generation.md` §7).
  - Six separate video QC checks with fixed pause points; motion-smoothness vs consistency finding; CSIS 51.2% baseline (`core/quality-control.md` §7).
- **Refined:** Sora-class row in the video model table replaced with a full Sora 2 entry (source: OpenAI's official guide, read 2026-11-30).
- **Corrected (with source):** None.
- **Conflicts documented:** None. (Note: Sora 2's "two 4 s clips beat one 8 s clip" confirms, rather than conflicts with, the existing motion-budget rule.)
- **Research basis:** 2026-11-30 daily update pass — see `research/research-log.md`, entry "2026-11-30 — Daily update pass (v1.0.1)"; sources in `research/references.md` §12.
- **Re-verification:** Not due (monthly cycle starts December 2026). New claims only; v1.0.0 model table not re-checked this pass.

## v1.0.0 — 2026-11-29 — Founding release

- **Type:** Founding release.
- **Research basis:** Founding research pass, 2026-11-29 — 40+ sources read via web research (see `research/research-log.md`, entry "2026-11-29 — Founding research pass", and `research/references.md`).
- **Contents — what v1.0.0 establishes:**
  - **Core law:** realism = specific, physically-caused imperfection; one cause per effect; multi-scale uneven behaviour; motion/time budgeting; error returned in post; constraint before generation for web/slides.
  - **Anti-AI-slop diagnosis:** tell clusters for skin/face, light, materials, composition, video, performance, environments, web/UI and slides.
  - **Photo module:** photographer prompt formula; camera/lens/aperture language; the skin behaviour block; film-stock behaviour recipes (Portra family, Ektar, Gold, Pro 400H, Superia, Velvia, CineStill 800T, Tri-X/HP5); motivated lighting format; real-photography composition rules.
  - **Video module:** layered shot formula; image-to-video locking workflow; the motion budget (one primary motion, 4–6 s face shots); human motion specifics (gait, hands, head/breathing, crowds); performance science (fixation+saccade gaze, blink numbers and beat coupling, emotion as physical tells); lip-sync viseme rules and bilabial-closure priority; camera grammars (two-band handheld, phone artifact bundle, gimbal, drone, locked-off).
  - **Performance contexts:** talking-to-camera, vlogs/UGC, podcasts (listening behaviour), speeches/talking heads.
  - **Environments module:** three planes, physical contact, cause-and-effect, the entropy pass (walls, streets/cities, homes/offices), signage rule, imperfect geometry, drone/aerial city rules.
  - **Content-type modules:** vlogs/UGC, funny videos, animation (style-lock), documentaries, games/gameplay, podcasts, travel & discovery, speeches.
  - **Web/UI/slides module:** brief-before-building process, three art directions, content-outward building, motivated-move test, web/UI tell→fix table (incl. second-wave tells), slide rules (action titles, one idea per slide, data integrity, reusable blocklist, generate-into-template).
  - **Finishing & QC:** finishing order with parameter ranges; photo/video/web checklists; factual detector & provenance summary (frequency artifacts, pixel statistics, metadata, C2PA, SynthID).
  - **Model-specific quick table:** Midjourney V7, FLUX/Krea, SDXL, amateur/iPhone LoRAs, Veo 3.1, Runway Gen-4, Kling, Luma/Pika-class, Sora-class, Seedance, generic I2V workflows; universal negative sets.
  - **Research apparatus:** organised bibliography (`research/references.md`), research log with honest open questions (`research/research-log.md`), and the benchmarking framework with empty, to-be-filled-honestly result templates (`research/validation.md`).
  - **Update system:** additive-only continuous-improvement policy with a scheduled external update runner, quality gate, and monthly model-claim re-verification (`updates/update-policy.md`).
  - **Examples:** worked prompt/brief examples for images, video and websites, plus clearly-labelled illustrative evaluation examples (`examples/`).
- **Known limitations at release (stated, not hidden):**
  - Games/gameplay module rests on synthesis — targeted sourcing was thin (see research log).
  - Film-stock recipes are qualitative art-direction shorthand, not calibrated colour science.
  - Model-specific parameters reflect sources as of late November 2026 and churn monthly; first monthly re-verification is due December 2026.
  - No benchmark runs have been executed yet: all validation tables are empty templates awaiting real runs.
- **Re-verification:** Baseline set at release; monthly cycle starts December 2026.

## [1.1.0] — 2026-11-30
- **New core module:** `core/prompt-discipline.md` — Priority Stack (Core/Stage/Life/Texture), hard-requirement budgets (≤7 video / ≤10 image), front-loading, conflict scan, numbers-to-beats rule, restraint defaults, mode rules (T2V/I2V/V2V), failure-mode library, subtract-before-add iteration loop, pre-flight checklist.
- **Decision Engine:** Q0 Camera-Relationship Lock + Priority Stack step (v1.1 amendment).
- **Quality Control:** v1.1 acceptance gates (no critical failure incl. camera relationship; net win vs baseline; ≥3-trial replication; regression rule) + explicit no-universal-pass-rate position.
- **Validation:** §6 acceptance protocol; external tester feedback logging.
- **Anti-AI-Slop:** v1.1 addendum — measured too-clean vs wrong-fact tell families (Hiroska VBench study), temporal-window note.
- **Facial expressions:** Run 002 calibration note (dose words for skin colour accents; anchor light temperature).
- **Benchmark:** Run 001 Trial 2 (URI v1.1) — C 83.3 vs A 79.9 vs B 74.9; camera authenticity 45→90; gates 1–2 passed, replication (gate 3) outstanding.
- Reason: external testers and URI's own Run 001 Trial 1 showed URI-processed prompts could underperform plain briefs; diagnosis = requirement overload without priority (Aelia Vision; Pippit/T2V-CompBench; Creatide; PixVerse).

## [1.1.2] — 2026-11-30
- **Corrections (from Benchmark Run 001, Trial 3 — a tie, D 80.7 vs E 80.4):** (1) video skin-colour accents amplify frame by frame — new drop-or-anchor rule for video prompts in `core/prompt-discipline.md` §5 (dose words stay image-only); (2) closing expressions escalate — new settled, eyes-open tail rule in prompt-discipline §D and `human-realism/facial-expressions.md` §6 + v1.1.2 calibration note. Both findings added to the §7 failure-mode library.
- **Status:** pushed to GitHub 2026-11-30 (commit c2cb4196; corrected 2026-12-01 — the earlier "local only" status was stale). Next: Trial 4 re-run of the same vlog brief to test the fixes.

## [1.1.1] — 2026-11-30
- **Competitor distillation:** the six skills ChatGPT recommends for AI realism were read in full; 20+ techniques that passed the quality gate were integrated across prompt-discipline (v1.1.1 A–H), video-generation (§12), anatomy, composition, lenses, lighting and cameras — each attributed to its source repo. Two source conflicts (exclusions in prose; character restatement) were documented and ruled on by channel/unit instead of silently picking a winner. One repo contributed nothing new (vocabulary duplicating URI rules); one had no written AI-generation techniques yet.

## [1.1.3] — 2026-12-01
- **Corrections (December monthly re-verification, part 1):** **Sora 2 retired** — OpenAI discontinued the Sora web/app Apr 26, 2026 and the Sora API Sep 24, 2026, no replacement (OpenAI Help Center, read 2026-12-01). §10 Sora guidance annotated RETIRED in place (banner, archived §10.1, retired §7 table row); craft rules transfer to other models, Sora-only parameters do not. Nothing deleted (additive-only policy §2).
- **Added:** Runway Gen-4.5 + Aleph 2.0 (§7 table; second-hand, flagged); Gemini Omni 1.2 Flash pricing/duration (§11); new video-generation §13 (I2V motion-prompt formula, frame-logically-complete rule, long-take timeline, sound perspective, draft-first workflow); movement §9 (anticipation–action–recovery, material clue, settle test); anatomy §3 (four hand failure conditions); facial-expressions §4 (emotional trajectory in one shot); quality-control §8 (repair-vs-regenerate table, viewing-size test, 3–5 variation batches); documentary-and-vlogging §6 (Revid TikTok studies: POV vs selfie, say-less, AI reach-vs-approval gap, AI-label rules).
- **Status:** GitHub sync per run report. December re-verification only part-done — full model table still to be re-checked against official docs. Trial 4 and blind review still outstanding.

## [1.1.21] — 2026-12-18
- **Discovery + distribution + authority system (round-2 external audit):** FAQ knowledge base, community templates (issues/PR), changelog Added/Improved/Fixed/Removed/Research format, honest compatibility matrix, growth tracker seeded at 0/0, static documentation website source in `website/` (Pages not enabled — maintainer step), brand description/tagline unified, README header logo fixed (missing image), topics list trimmed to 12 highly relevant (settings step still pending).
- **Research:** citation audit — 44 in-place unverified/vendor/second-hand flags across modules; no claim upgraded without source. Before/after media + demo video pending maintainer cost/preview approval. Gate 3 + blind review outstanding.

## [1.1.23] — 2026-12-18
- **Technical correctness + content depth (round-3 external audit, Phase 1+2):** unique meta descriptions + canonical URLs on all website pages; 7 dedicated HTML guide pages + About/maintainer page; JSON-LD structured data (WebSite/Organization/TechArticle/ProfilePage); sitemap with lastmod for 16 pages; robots.txt explicit OAI-SearchBot allow; README "Why URI wins" → "What URI adds" with documented-capability wording; controlled A/B test protocol documented (no results claimed); spam moderation policy + issue-template config (blank issues disabled).
- **Pending maintainer/browser:** logo + social-preview binary upload (references 404 until then), v1.1.23 release, spam issue close/report, Search Console/Bing verification. Gate 3 + blind review outstanding.

## v1.3.0 — 2026-12-18
Competitor-adoption upgrade: physical scene audit, independent reviewer workflow, reference-first workflow, three-tier quality gates, example gallery, character identity lock, browser UI audit, model adapters structure, competitor landscape. MINOR bump (new modules) per update-policy §4. Protocols untested standalone; no new benchmark results.

## [1.3.1] — 2026-12-18
- Independent Validation & Working Examples: scene audit + independent review + quality gates on A/B images, UI browser review (360px nav overflow found), evidence dashboard, run sheets not run pending cost approval. Failures/partials preserved. No new modules, PATCH bump.

## [1.3.2] — 2026-12-18
- Website UI fix from validation review: responsive breakpoints (nav wrap, table scroll, image max-width) in docs/style.css + website mirror; headless-Chrome retest 360/768/1024/1440, no horizontal overflow. PATCH bump. Logo same-origin copy + contrast measurement still open.
- 1.6.2 (2026-12-18): keyword search audit, FAQ/heading gaps, skills CLI route (untested).
