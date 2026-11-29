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

## 2026-11-29 — Founding research pass (v1.0.0)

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
