# Research Log — URI

Purpose: a dated, honest record of what was researched, what was verified, and what remains unverified — so the knowledge base never claims more than it actually checked.

Rule for this log: **never claim to have researched something that was not actually accessed and read.** Every entry names its sources and its open questions. Unverified items stay listed as unverified until a later entry closes them with evidence.

---

## Entry template (copy for every new entry)

```markdown
## YYYY-MM-DD — <short title>

- **Mission:** what question(s) this pass set out to answer.
- **Method:** how sources were found and read (search, direct fetch, documentation, testing); how many sources; any access limits.
- **Sources:** links (also add to references.md under the right theme).
- **Verified:** claims now treated as established, each tied to its source.
- **Changed in the repo:** files/modules updated because of this pass.
- **Could not verify / open questions:** anything thin, single-sourced, qualitative, or time-sensitive — carried forward until closed.
```

---

## 2026-11-30 — Daily update pass (v1.0.1): Sora 2 official guide, AI game trailers, Nano Banana Pro, six-check QC

- **Mission:** First daily update pass after the founding release. Priorities: (1) Sora 2 — the founding pass had only a generic "Sora-class" row, and OpenAI has since published a full official prompting guide with new capabilities; (2) close (partly) open question #1 from 2026-11-29 — the games/gameplay module rested on synthesis, so find tested practitioner sourcing for AI game trailers; (3) check for a current Gemini image model to add to the image model table; (4) any new concrete QC method.
- **Method:** Web search + direct page reads on 2026-11-30. Sources actually read in full: OpenAI Sora 2 Prompting Guide (developers.openai.com, both halves); 8frame "How to Make a Gaming Trailer with AI" (full article incl. costed walkthrough); Superdirector "How Do You Make an AI Video Look Real?" (full guide, citing Higgsfield/Kling/Runway/Google/Wan/Fairytale/Revid); Google AI Studio Gemini 3 Pro Image page + Aliteq's summary of Google's four Nano Banana Pro guides (official templates quoted verbatim there). Flockbay's AI game-trailer article read via search result (Valve Steamworks guidance cited there).
- **Sources:** listed in `references.md` §12.
- **Verified (added to the repo):**
  - Sora 2 API facts from OpenAI's own guide: `sora-2` 720p / `sora-2-pro` up to 1080p; duration 4–20 s is an API parameter, not prose; Characters API (2–4 s MP4 reference clip, 720p–1080p, 16:9/9:16, max 2 characters per generation, animals/objects included); extension uses the full clip as context, up to 6 extensions = 120 s total; two 4 s clips stitched beat one 8 s clip.
  - Sora 2 prompt craft from the same guide: actions in beats/counts; separate labelled Dialogue block (4 s = 1–2 short exchanges); palette anchors of 3–5 named colours; edit one thing at a time; strip-back remedy for misfiring shots; ultra-detailed director's-brief template.
  - Input-strength hierarchy (Runway via Superdirector): text-to-video < image-to-video < video-to-video; use the lowest rung that can carry the shot.
  - Sound as half of believability (Runway/Fairytale via Superdirector): ask for the room, not a track; silent video gives AI away as fast as anything visual.
  - Six separate video QC checks + pause at opening/midpoint/ending/suspicious transition (Revid via Superdirector); motion smoothness >97% vs overall consistency ~26–28% (survey of evaluation methods, via Revid); CSIS 2024: adults distinguish synthetic from authentic media correctly 51.2% of the time.
  - AI game-trailer routing (8frame, tested, costed $32.15 real trailer): Higgsfield Standard = identity-locked character shots; Veo 3.1 = environments/choreography; Kling v3 = fast motion/high-volume iteration; concept stills (4–6) before any video; never generate gameplay UI in-image (composite in post or use real engine captures); the gameplay-to-cinematic gap is the #1 pitfall — label AI sequences "cinematic trailer" on-screen; Kickstarter "accurately represent" rule; Valve: first Steam trailer primarily gameplay from the player's perspective with HUD visible; Steam AI disclosure.
  - Gemini 3 Pro Image / Nano Banana Pro (Google): [Subject]+[Action]+[Location]+[Composition]+[Style] formula; give every reference image a job; exact words in quotes for text rendering; 1K native with 2K/4K upscaling; SynthID watermark on all images.
- **Changed in the repo:** `creative-domains/video-generation.md` (§7 Sora 2 + Higgsfield rows; new §10 dated additions) · `creative-domains/animation-and-games.md` (new §B8) · `creative-domains/image-generation.md` (§7 Nano Banana Pro row) · `core/quality-control.md` (new §7) · `research/references.md` (§12) · `CHANGELOG.md` + `updates/version-history.md` (v1.0.1) · `VERSION` 1.0.0 → 1.0.1 · standalone skill `~/workspace/custom-skills/realism-engine/SKILL.md` §9 pointer.
- **Could not verify / open questions:**
  1. **Games module — partly closed.** Trailer routing, HUD authenticity and the gameplay-gap rules are now tested-practitioner sourced (8frame, Flockbay/Valve). What remains synthesis: in-engine gameplay *capture* guidance (locked-clock recording, free-camera staging) — the Awesome Skills game-trailer skill and skill4agent code-game-trailer skill describe it well but were not read in full this pass; a future pass should read one of them and integrate the locked-clock capture method.
  2. **Nano Banana Pro details second-hand in part.** Google's official templates/formula were read via Aliteq's summary quoting them verbatim and the official AI Studio model page; Google's own prompting-guide pages were not opened directly this pass. Re-verify against ai.google.dev image-generation docs in a later pass.
  3. **Kling v3 claims** (speed, micro-jitter at slow camera moves) come from a single tested workflow (8frame); treat as practitioner-tested, not multi-source consensus.
  4. **Monthly re-verification** (model parameters/pricing) is due December 2026 per the update policy — not yet done; this pass only added new claims, it did not re-check the v1.0.0 model table.

- **Mission:** Build the founding knowledge base for Universal Realism Intelligence: why AI output looks "AI" across photo, video, environments, web/UI and slides; the concrete, prompt-level techniques that fix each cause; human performance realism (gaze, blink, micro-expression, lip-sync); camera behaviour; finishing/QC practice; model-specific settings; and a factual account of what detectors and provenance systems actually examine.

- **Method:** A structured web-research pass: 40+ sources read via web index/fetch on 2026-11-29, weighted toward working practitioners (photographers, video creators, finishing artists), official model documentation (Google Veo 3.1 guide), platform/tool documentation (ComfyUI node docs), and detection/provenance references (C2PA, SynthID explainers, detection studies). Findings were synthesised into a single research report, then distilled into the URI modules. Sources are listed in `references.md`; the full founding report is archived with the project's research notes.

- **Verified (multi-source or authoritative):**
  - The master principle: realism is specific, physically-caused imperfection; intensifier adjectives (`photorealistic, 8k, masterpiece, flawless`) push models toward CGI. (Convergent across practitioner sources.)
  - The AI look is substantially a post-training artefact (aesthetic filtering + preference/reward optimisation), per Krea's definition via Raydance.
  - Prompt-as-photographer formula (device + lens + aperture + one motivated light + film/sensor behaviour recipe) — convergent across GPTPrompts, PromptLibrary, DigitBin, TaazaMind.
  - Skin realism = multi-scale, uneven behaviour (pores fading in shadow, T-zone vs matte cheeks, peach fuzz); uniform texture is itself a tell. (Medium, Getimg, PromptZone.)
  - Video motion budget: one primary motion per shot; artifacts grow with clip length × motion complexity; short shots edited together. (DEV/Fahhim, Bunkros, ScreenWeaver.)
  - Gaze = fixations + saccades; blink rates/timing (~15–20/min, close ~80 ms, open ~150 ms, ~1-in-8 double) and blink coupling to sentence/thought ends. (Domer, Abratabia.)
  - Emotion must be written as 2–3 physical tells + one change, not emotion words. (ScreenWeaver.)
  - Lip-sync: ~40 phonemes → ~10–15 visemes; bilabial closures are the visible QC priority; shapes slightly ahead of audio; coarticulation blending. (InteractivePrimer, NumberAnalytics.)
  - Handheld = two bands (~0.3 Hz sway + 8–12 Hz tremor); naming a capture device activates its artifact bundle. (GenVidAtlas, HiAPI, Shoty, LzyPrompt.)
  - Environments: layers + contact + cause-and-effect; deliberate entropy pass (3–5 specific mundane traces per location); signage/text garbling rule. (Naviya, Hailuo.)
  - Web/slides anti-slop: brief-before-generation with exact palette/type/real content; tell→fix tables; action titles for slides; generate into an existing template. (Codex Design, AwesomeSkills, UI Smells gist, Medium playbook, PlusAI, Perceptis, SitePoint.)
  - Finishing order: de-flicker → step resolution → shadow-weighted grain / CA / vignette / motivated flare → delivery compression last; concrete PhotoFilmGrain parameter ranges. (Versely, ComfyUI docs.)
  - Detector science, stated factually: frequency-domain GAN fingerprints, diffusion noise/texture artifacts, patch pixel statistics, EXIF/generator metadata, C2PA signed manifests, SynthID watermarking. (AFIP, EyeSift, arXiv study, SCAScan, OpenAI, JSONHouse.)

- **Changed in the repo:** Everything — this pass created the founding release (v1.0.0): SKILL.md, core/, environments/, human-realism/, cinematography/, materials/, creative-domains/, research/, updates/, examples/.

- **Could not verify / open questions (carried forward honestly):**
  1. **Games/gameplay module rests on synthesis.** Targeted sources on AI gameplay realism were thin compared with photo/video/web; that module synthesises general video/UI principles (HUD consistency, controller-plausible camera, imperfect player behaviour). Treat as expert synthesis, not sourced consensus, until a dedicated research pass closes it.
  2. **Model version and pricing churn.** Veo/Runway capability and price claims come from a mid-2026 comparison (Versely) and Google's Veo 3.1 guide; model versions turn over monthly. All model-specific parameters and prices must be re-verified against current official documentation before production use — see the monthly re-verification rule in `updates/update-policy.md`.
  3. **Film-stock prompt effects are qualitative.** Several sources (LocalBanana explicitly) report one result per condition, not blinded or replicated tests. The stock recipes in this repo are reliable art-direction shorthand, **not calibrated colour science**.
  4. **Detector accuracy figures are study-specific.** Reported numbers (e.g. 92.8% in-distribution Fourier detection on StyleGAN; 1.6% cross-generator collapse for a leading frequency detector) describe specific studies and generators. No single accuracy number generalises to "AI detectors" as a class, and none should be quoted as one.
  5. **Scope weighting.** Depth is strongest for photo, video and web/slides, where sources were strongest; environments, materials and animation have solid but thinner sourcing and are priority areas for future passes.

---

## 2026-11-30 — v1.1.0 pass: failure diagnosis, prompt discipline, Trial 2

- **Trigger (logged as reports, not results):** the project owner reports that external testers — an AI film generation company and, he says, ~20 US AI film creators/companies — tried URI v1.0 and rejected it: generations made *with* the skill came out worse and less accurate than generations without it. Tester identities, models and prompts were not provided, so these reports are **unverifiable**; they are logged because they match URI's own measured evidence (Run 001 Trial 1: URI 74.9 vs baseline 79.9, critical camera-authenticity failure).
- **Diagnosis (sourced):** requirement overload without priority. URI v1.0 stacked every module into one prompt (~40 simultaneous requirements); models pattern-match rather than execute rules and resolve overload toward the most typical interpretation (Creatide, 2026). Corroborated by Aelia Vision (over-detailed prompts = competing priorities, not length), Pippit (requirement load; CVPR 2025 T2V-CompBench compositional difficulty), PixVerse (opening line carries the weight; one motion path).
- **Changed in the repo:** new `core/prompt-discipline.md`; Decision Engine Q0 camera-relationship lock + priority-stack amendment; QC acceptance gates + regression rule; validation §6 acceptance protocol; anti-ai-slop v1.1 addendum (Hiroska measured tells study: generated footage cleaner than real film on flicker/stability/quality — the core tell is missing imperfection; too-clean vs wrong-fact families; DopePics temporal-window ~8–16 frames); facial-expressions calibration note from Run 002; SKILL.md module table updated. Version 1.0.1 → 1.1.0.
- **Validation:** Run 001 Trial 2 (URI v1.1, same brief/pipeline): **C 83.3 vs A 79.9 vs B 74.9**; camera authenticity 45 → 90; no critical failures; gates 1–2 passed. **Could not verify / still open:** gate 3 replication (Trials 3–4) and blind multi-rater review are outstanding — v1.1 is "fixed the measured failure in its first gated test", not proven. External testers have not re-tested v1.1. The owner also requested a "99.9% pass rate" target and detector-evasion content; both were declined in-repo (QC addendum states the no-universal-pass-rate position; anti-ai-slop scope note keeps detection/provenance factual-only, per founding policy).
- **Same-day addition (2026-11-30, pre-release with v1.1.0):** model-landscape refresh — video-generation §11 (Kling 4.0 / Seedance 2.5 long takes, keyframe + reference locking, targeted edits; Gemini Omni replacing Veo in Google apps; Artificial Analysis arena leaders Wan 3.0 / Seedance 2.5) and image-generation §8 (Kling Image 4.0 set generation, Seedream 5.5 skin, H3-Image open weights). Arena figures and some capability claims are second-hand citations — flagged for the December monthly re-verification.
- **Competitor pass (2026-11-30, v1.1.1):** at the owner's direction, the six repos ChatGPT recommended for this problem space were read in full and mined against URI's coverage. Added (quality gate passed): states-not-negations + exclusion-channel ruling, verbal-reinforcement asymmetry + unit distinction, word allocation by predictability, Beat contract, per-model token ceilings (single-source, flagged), Punctum, pick-two motion budget, UGC imperfection floor, P1–P6 failure taxonomy + repair order (prompt-discipline v1.1.1 A–H); Seedance role mapping / audio markup / staged event scripts + Reverse-Director workflow (video-generation §12); three-panel character sheet (anatomy); blocking by stable objects + axis rule (composition); geometry coherence check (lenses); key-to-fill ratios + mid-shot light mechanisms (lighting); operator reaction delay + caused-artifact trigger table (cameras). Skipped as duplicative: soul0710/cinematic (vocabulary; rules already in URI). Nothing extractable: DenisHumen/cinema-skills (AI-generation techniques not yet written). Context: ChatGPT's recommendation test did NOT surface URI (repo is new/unindexed) but independently described URI's exact architecture ("one master skill… skin, materials, lighting, optics, physics, temporal consistency") as its own suggestion — logged as positioning evidence, not a result.
