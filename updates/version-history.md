# Version History — URI

Purpose: the dated record of every URI release — what each version contains and what changed — following the rules in `update-policy.md`.

Versions are preserved, never rewritten. New entries are appended at the top.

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
