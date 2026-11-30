# Changelog

All meaningful changes to Universal Realism Intelligence are recorded here. Format follows Keep a Changelog; versions follow the policy in `updates/update-policy.md`.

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
