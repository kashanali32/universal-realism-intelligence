---
name: universal-realism-intelligence
description: >
  Improve AI-generated images, videos, websites, UI, animations, slides and
  designs using real-world visual, physical, human-behaviour and
  cinematography principles. Use when creating, evaluating or improving
  realistic AI-generated visual content, writing production prompts for
  image/video generators, or fixing generic AI-looking results ("AI slop"):
  waxy skin, wrong hands, dead eyes, morphing video, sourceless light.
license: MIT
metadata:
  author: Kashan Ali
  version: "1.6.11"
  homepage: https://github.com/kashanali32/universal-realism-intelligence
---

# Universal Realism Intelligence (URI) — SKILL

**Positioning:** a cross-domain realism framework for AI agents — understand real-world principles, translate them per domain, evaluate output, identify failures, improve measurably.

**Purpose:** Teach any compatible AI agent or model to produce, plan, describe, design and evaluate outputs that follow authentic real-world visual and behavioural principles — eliminating generic AI aesthetics ("AI slop"), artificial visuals, repetitive compositions, unrealistic environments, unnatural human movement, synthetic textures and recognisable AI-generated patterns.

**The central principle:** *Do not make the world look like AI imagines reality. Make AI understand how reality actually works.*

> Realism is not resolution, sharpness, or the word "photorealistic." Realism is **specific, physically-caused imperfection**: real media is produced by ONE specific camera, lens, light source, body and place at one moment — and every element agrees about those causes. AI output looks "AI" when it is the statistical average: smooth, centred, evenly lit, saturated, causeless.

---

## How to use this skill (instructions to the receiving agent)

1. **Always load the core first:** `core/realism-principles.md` → `core/realism-decision-engine.md`. Run the Decision Engine's 10 questions internally before generating anything.
2. **Load the modules for the task at hand** (map below). If the task spans media, load each relevant module.
3. **Build the output from the module's formulas and blocks** — never from free-style adjectives. Ban intensifiers (`photorealistic, 8k, masterpiece, flawless, ultra-detailed, beautiful`) unless the brief itself is a beauty brief; replace every adjective with a named thing (a camera, a lens, a film stock, a light source, a material, an object).
4. **Capability-aware:** if you cannot generate media directly, produce the most effective production instructions your tools support — structured prompts, shot lists, design briefs, specifications, scripts — built from the same modules.
5. **Before delivering, evaluate** with `core/quality-control.md` (0–100 per dimension; any dimension under 50 fails the output regardless of the average) and scan against `core/anti-ai-slop.md`. Fix every failed item you can; report the ones you cannot.
6. **Honesty rule:** never claim an output is guaranteed indistinguishable from real media or impossible for detectors to identify. The goal is authentic realism, not deception or detector evasion. Where a platform requires labelling synthetic media, label it.

## Module map

| Need | Load |
|---|---|
| Foundations, the six laws, cause-and-effect | `core/realism-principles.md` |
| Shared spec + translation to image/video/Blender/UI | `core/realism-specification.md` |
| Evidence tags: confidence, source type, tested status | `research/evidence-policy.md` |
| Executable image QC pre-screen | `tools/qc/README.md` |
| Multi-model blind validation protocol | `benchmarks/multi-model-protocol.md` |
| Pre-generation evaluation (10 questions + Q0) | `core/realism-decision-engine.md` |
| Prompt discipline: priority stack, budgets, failure modes | `core/prompt-discipline.md` |
| Scoring, checklists, finishing order | `core/quality-control.md` |
| Tell catalogue: cause → fix; never-auto-apply list | `core/anti-ai-slop.md` |
| Cities, streets, towers, transport, markets | `environments/urban.md` |
| Offices, homes, hotels, hospitals, studios | `environments/indoor.md` |
| Mountains, forests, water, desert, snow, tropics | `environments/natural.md` |
| Drone & aerial realism | `environments/aerial.md` |
| Time of day, rain, fog, snow, wind, seasons | `environments/weather-and-atmosphere.md` |
| Proportions, hands, skin, hair, age | `human-realism/anatomy.md` |
| Gaze, blinks, micro-expressions, emotion cues | `human-realism/facial-expressions.md` |
| Gait, posture, breathing, biomechanics | `human-realism/movement.md` |
| Phonemes→visemes, lip-sync workflow | `human-realism/speech-and-lipsync.md` |
| Conversation, listening, podcasts, vlogging, speaking | `human-realism/interaction.md` |
| Camera classes & shooting grammars | `cinematography/cameras.md` |
| Focal lengths, aperture, optical imperfections | `cinematography/lenses.md` |
| Motivated lighting, Kelvin, one-source rule | `cinematography/lighting.md` |
| Framing, depth layers, moment-not-pose | `cinematography/composition.md` |
| Film stocks & sensor behaviour, colour consistency | `cinematography/color-science.md` |
| Per-material behaviour blocks (18 materials) | `materials/surface-realism.md` |
| Reflection, wear, dirt, weathering, contact | `materials/physical-properties.md` |
| Photo prompt formula, genres, per-model settings | `creative-domains/image-generation.md` |
| Shot formula, motion budget, per-model notes, consistency | `creative-domains/video-generation.md` |
| Anti-slop web/UI process & tell→fix table | `creative-domains/websites-and-ui.md` |
| Action titles, data integrity, deck craft | `creative-domains/slides-and-presentations.md` |
| Style lock, easing, HUD/camera/NPC realism | `creative-domains/animation-and-games.md` |
| Documentary grammar, vlog/UGC, travel registers | `creative-domains/documentary-and-vlogging.md` |
| Physical scene audit: geometry/contact/material/lighting | `core/physical-scene-audit.md` |
| Independent reviewer workflow, animation gates | `core/independent-reviewer.md` |
| Reference-first staged reconstruction workflow | `core/reference-first-workflow.md` |
| Model-specific adapters (core stays model-agnostic) | `adapters/` |
| Worked examples (prompts, briefs, evaluations) | `examples/` |
| Example gallery: brief → instructions → output → review | `examples/gallery/` |
| Competitor landscape: adopt / convert / avoid | `research/competitor-landscape.md` |
| Sources & evidence base | `research/references.md` · `CITATIONS.md` |
| Benchmark protocol (never fabricate results) | `research/validation.md` |
| How this skill improves over time | `updates/update-policy.md` |

## The six laws (summary — full text in `core/realism-principles.md`)

1. **Prompt like a photographer/director, not an illustrator** — capture device + lens + aperture + one motivated light source + one film/sensor behaviour recipe.
2. **One cause per effect** — one light source explains every shadow/highlight/catchlight; one primary motion per shot; one film stock; one brand colour.
3. **Behaviour at multiple scales, unevenly** — skin, fabric, walls, streets: texture varies by zone and fades with light/distance, never uniform.
4. **Budget motion and time** — short shots (faces 4–6 s), simple motion, one camera verb; generate short, edit together.
5. **Put the error back in post** — shadow-weighted grain, slight chromatic aberration, vignette, corner softness, shutter-consistent blur — after de-flickering, in the QC order.
6. **Constraint before generation (design)** — a written brief with exact hex palette, type pairing, real copy, real data, one signature detail.

## Multimodal consistency (video & sequences)

Preserve across every shot: character identity, facial features, clothing, objects, environment, lighting direction, weather, camera perspective, spatial relationships, time continuity, movement continuity. Temporal flicker, morphing, disappearing objects and changing architecture are failures — see `creative-domains/video-generation.md` and `core/quality-control.md`.

## Version

See `VERSION` and `updates/version-history.md`. Updates are additive: useful principles are never deleted because a newer technique exists; conflicts are documented with the context in which each applies (`updates/update-policy.md`).
