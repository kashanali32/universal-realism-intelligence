<p align="center">
  <img src="assets/logo.png" alt="Universal Realism Intelligence logo" width="220">
</p>

<h1 align="center">Universal Realism Intelligence</h1>

<p align="center">
  <strong>Universal Realism Intelligence — a cross-domain realism framework for AI agents, updated daily.<br>
  <em>Photorealistic AI images, realistic AI videos and authentic digital experiences, without the AI look.</em></strong><br>
  URI gives any AI model real-world visual intelligence — photorealism, natural human behaviour,<br>
  authentic environments, realistic motion and anti-AI-slop principles — as one loadable skill.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/URI-v1.6.12-00C2A8?style=flat-square" alt="URI v1.6.12">
  <img src="https://img.shields.io/badge/license-MIT-00C2A8?style=flat-square" alt="MIT License">
  <img src="https://img.shields.io/badge/type-AI%20Agent%20Skill-00C2A8?style=flat-square" alt="AI Agent Skill">
  <img src="https://img.shields.io/badge/modules-31-00C2A8?style=flat-square" alt="31 modules">
  <img src="https://img.shields.io/badge/research-40%2B%20sources-00C2A8?style=flat-square" alt="40+ sources">
  <img src="https://img.shields.io/github/stars/kashanali32/universal-realism-intelligence?style=flat-square&color=00C2A8" alt="GitHub stars">
</p>

<p align="center">
  <a href="https://github.com/kashanali32/universal-realism-intelligence/stargazers"><strong>⭐ Star this repo</strong></a>
  &nbsp;·&nbsp; <a href="SKILL.md"><strong>Read the Skill →</strong></a>
  &nbsp;·&nbsp; <a href="examples/"><strong>See Examples →</strong></a>
</p>

> **In simple words:** AI photos and videos often look fake — wrong fingers,
> waxy skin, light from nowhere. URI is a free "teacher book" you give to your
> AI so it learns how the real world actually looks, moves and lights. It is
> updated every day with new tools and techniques.

**The central loop:** understand real-world principles → translate them into domain-specific instructions (the [Realism Specification](core/realism-specification.md)) → evaluate the output ([QC framework](core/quality-control.md) + [executable QC tool](tools/qc/README.md)) → identify realism failures ([anti-AI-slop catalogue](core/anti-ai-slop.md)) → improve through measurable feedback ([benchmarks](research/validation.md), [multi-model protocol](benchmarks/multi-model-protocol.md), [evidence policy](research/evidence-policy.md)).

## Quick Start

1. **Clone or download this repo:** `git clone https://github.com/kashanali32/universal-realism-intelligence.git`
2. **Give your agent [`SKILL.md`](SKILL.md)** — it loads `core/` first, runs the 10-question Realism Decision Engine, then loads only the modules your task needs.
3. **Ask for your output** (image prompt, video shot list, website, slides…). URI scores it 0–100 and fixes what fails before delivery.

Skills CLI route (untested, pending confirmation): `npx skills add kashanali32/universal-realism-intelligence`.

Per-environment installation: [`docs/installation.md`](docs/installation.md).

| Platform | Status |
|---|---|
| Generic agent (clone-and-load) | ✅ Tested |
| Claude Code · Codex · Cursor · Gemini CLI · OpenCode | ⏳ Pending confirmation |

Only tested paths are marked Tested — see the [compatibility matrix](docs/installation.md#compatibility-matrix).

---

## What is Universal Realism Intelligence (URI)?

**Universal Realism Intelligence (URI)** is a free, open-source **AI realism skill** — a modular knowledge system that teaches AI agents and generators how the real world actually looks, moves, lights and wears, so their output stops looking AI-generated. It is also known as an **anti-AI-slop system** and a **photorealism prompt framework**: instead of "photorealistic, 8K" buzzwords, URI encodes the *causes* of realism — multi-scale skin behaviour, gaze and blink science, lip-sync discipline, environment entropy, camera physics, material behaviour, prompt discipline and scored quality control (0–100 with fail gates). URI works with any model or agent (Midjourney, FLUX, Kling, Seedance, Wan, Runway, Sora-class and Gemini video models, coding and design agents) because it is plain markdown: load [`SKILL.md`](SKILL.md) and the relevant modules, and the agent generates — or writes production prompts — with real-world intelligence.

---

## The problem: everything AI makes looks "AI"

Waxy skin. Light from nowhere. Dead eyes. Morphing video. Showroom-clean rooms. Purple-gradient websites. Audiences spot it in under a second — and scroll past it.

It happens for a learnable reason: **AI output is a statistical average.** Real media is the opposite — *specific, physically-caused imperfection*, produced by one camera, one lens, one light source, one body, one place, at one moment, with every element agreeing about those causes.

> *"Do not make the world look like AI imagines reality. Make AI understand how reality actually works."*

**URI encodes that craft** — researched from 40+ professional sources — as modular, actionable instructions any agent can load and follow.

---

## What URI adds

| Documented capability | "Photorealistic, 8K" prompting | Generic prompt packs | **URI** |
|---|:---:|:---:|:---:|
| Based on real-world causes, not vibes | Not typically | Varies | **✓ documented** |
| Skin, gaze, blink & lip-sync science | Not typically | Varies | **✓ documented** |
| Environment entropy & wear system | Not typically | Varies | **✓ documented** |
| Motion budget for video | Not typically | Varies | **✓ documented** |
| Scored quality control (0–100, fail gates) | Not typically | Varies | **✓ documented** |
| Works across image, video, web, slides, games | Partial | Partial | **✓ documented** |
| Model-agnostic — any agent, any generator | — | Varies | **✓ plain Markdown** |
| Open source (MIT) | — | Varies | **✓** |

This table describes documented scope, not measured superiority. Generic prompt packs vary widely, and URI's own published benchmarks include a loss and a tie (see Benchmarks below) — no general superiority claim is made.

---

## What URI fixes

| The AI look | The URI correction |
|---|---|
| Waxy, uniform skin | Multi-scale skin behaviour: pores that fade in shadow, T-zone shine vs matte cheeks, peach fuzz, asymmetry |
| Light from nowhere | One motivated light source; every shadow, highlight and catchlight must agree with it |
| Morphing, flickering video | Motion budget: one primary motion per shot, 4–6 s face beats, positive anti-morphing syntax |
| Dead eyes, robot blinks | Gaze science: fixations + saccades, blinks 15–20/min tied to sentence ends, asymmetric lid timing |
| Flappy lip-sync | Phoneme→viseme discipline; bilabial closures on P/B/M; shapes slightly ahead of audio |
| Showroom environments | The entropy pass: wear, repairs, logical clutter, mixed light, windows that vary |
| Floating objects, no weight | Contact, displacement and cause-and-effect: every element must affect its surroundings |
| Purple-gradient websites | Brief-before-build: exact hex palette, real type pairing, real content, one signature detail |
| Bullet-dump slides | Action titles, one idea per slide, layout chosen from content, real editable data |

---

## Inside the skill

| System | What it does |
|---|---|
| **Realism Decision Engine** | 10 questions the agent answers *before* generating — medium, camera, light, subject, motion, failure risks |
| **Quality Control** | 0–100 scoring across 12 dimensions; any dimension under 50 fails the output, no matter the average |
| **Anti-AI-Slop Catalogue** | The named failure patterns — and the exact correction for each |
| **Human Realism** | Anatomy, a 9-emotion physical-tell table, movement mechanics, speech & lip-sync, interaction physics |
| **Environments** | Urban, indoor, natural, aerial, weather & atmosphere — each with an entropy pass |
| **Cinematography** | Cameras, lenses, lighting, composition, and 13 film-stock colour recipes |
| **Materials** | 18 surfaces with real optical behaviour + physical properties (weight, contact, displacement) |
| **Creative Domains** | Playbooks for image, video, websites & UI, slides, animation & games, documentary & vlogging |
| **Physical Scene Audit** | Geometry, contact, material and lighting consistency checklist with scene report template |
| **Independent Reviewer** | Fresh-context review workflow, animation quality gates, one-change-at-a-time iteration |
| **Reference-First Workflow** | Staged reconstruction from a real reference with per-stage acceptance |
| **Three-Tier Gates** | Floor (hard blockers) / Reflex (documented exceptions) / Finish (polish) in Quality Control |
| **Example Gallery** | Brief → instructions → output → honest review entries, failures included |

---

## How it works

**1 — Load.** Give your agent [`SKILL.md`](SKILL.md). It loads `core/` first.
**2 — Decide.** The agent runs the 10-question Realism Decision Engine, then loads only the modules your medium needs.
**3 — Generate & grade.** Output is scored with Quality Control and scanned against the Anti-AI-Slop catalogue before it ships.

No fine-tuning. No API keys. No lock-in. Just intelligence, in markdown.

---

## Who it's for

- **Creators & filmmakers** — AI video and images your audience can't clock as AI
- **Designers** — websites and slides that look art-directed, not generated
- **Developers & agent builders** — a drop-in realism layer for any pipeline
- **Marketers** — product visuals and ads with real-world credibility

URI is model-agnostic: text models, image generators (Midjourney, FLUX, SDXL…), video generators (Veo, Runway, Kling, Sora-class, Seedance…), coding agents, website builders, presentation generators, 3D and animation systems. If a model can't generate media directly, URI tells it to produce production-grade prompts, briefs, shot lists and specifications instead.

---

## Benchmark results (real runs, honestly reported)

URI is tested against plain prompting on the same brief, same model, same settings — and losses are published, not hidden ([full scorecards](benchmark-runs/)).

Every completed trial is listed below — wins, losses and ties with equal prominence. Single-rater, non-blind scoring; replication (Gate 3) and blind review are still outstanding, so **no general superiority claim is made yet**.

| Trial | Brief | Baseline (no URI) | URI | Result |
|---|---|---|---|---|
| Run 001 · Trial 1 | Documentary selfie vlog (video, 12 dimensions) | 79.9 | v1.0: 74.9 | **URI lost** — prompt overload broke the camera relationship |
| Run 001 · Trial 2 | Same vlog brief | 79.9 | v1.1: 83.3 | **URI won** — camera authenticity 45 → 90 (Q0 Camera-Relationship Lock + prompt discipline) |
| Run 001 · Trial 3 | Same vlog brief, fresh baseline | 80.7 | v1.1.1: 80.4 | **Tie** (within noise) — led to the drop-or-anchor and settled-tail corrections |
| Run 002 · Image | Fisherman portrait at dawn (image, 12 dimensions) | 80.9 | v1.0: 87.7 | **URI won** |

Scorecards: [`benchmark-runs/`](benchmark-runs/) · Protocol and open gates: [`research/validation.md`](research/validation.md) · Summary page: [`docs/benchmarks.md`](docs/benchmarks.md). The generated media outputs are archived locally and not yet published in-repo; prompts and scorecards are published.

v1.1 exists *because* v1.0 lost a benchmark: the failure was diagnosed (requirement overload, no priority), fixed with a new core module, and re-tested. Replication trials and blind review are tracked openly in [`research/validation.md`](research/validation.md).

## See the difference

Same brief, same model, same settings — plain prompting vs URI (Benchmark Run 001, documentary selfie vlog; full scorecards in [`benchmark-runs/run-001/SCORECARD.md`](benchmark-runs/run-001/SCORECARD.md)):

| Plain prompting (baseline) | With URI |
|---|---|
| Score **79.9 / 100** — camera relationship read as staged; skin and light too clean | Score **83.3 / 100** (v1.1) — camera authenticity 45 → 90 after the Q0 Camera-Relationship Lock |
| Trial 1: URI v1.0 scored **74.9 — it lost** (prompt overload) | Trial 3: URI v1.1.1 scored **80.4 vs a fresh baseline 80.7 — a tie** |

Honest note: the generated video outputs and frame stills from these runs are kept with the local benchmark archive and are **not yet published in this repository** (large binary files); the prompts and scorecards are. A published before/after image set is planned — it will use real generated outputs, never mock-ups.

---

## FAQ

**Is URI free?** Yes — MIT licensed. Use it in your agents, products and pipelines.

**Does URI work with my model?** If your model or agent can read instructions, yes. URI is plain markdown — no plugins, no fine-tuning, no API.

**Does URI guarantee undetectable AI content?** No — and it never will. URI maximises realism as a *quality* goal. Detectors and provenance systems (C2PA, SynthID) evolve, and platforms may require labelling synthetic media.

**How is URI maintained?** Through a scheduled research update system: new techniques are researched and *added* — useful principles are never deleted. See [`updates/update-policy.md`](updates/update-policy.md).

**Are the benchmark results real?** The 15-task benchmark protocol ships with empty result tables on purpose — results are only recorded from real runs, never fabricated. See [`research/validation.md`](research/validation.md).

**How do I make AI videos look real?** The short version of URI's method: one primary action per shot, a named capture device (a phone, not "a camera"), one motivated light source, skin and behaviour written as physical tells instead of emotion words, 3–5 specific traces of use in the environment, and a prompt short enough that its core instruction can't be outvoted. The full system is in [`core/`](core/) and [`creative-domains/video-generation.md`](creative-domains/video-generation.md).

**Why do my AI generations look fake ("AI slop")?** Measured research cited in this repo found generated footage is *cleaner and smoother than real film* — the core tell is missing imperfection, not low quality. The rest splits into too-clean tells (poreless skin, sourceless light, floating camera, showroom sets) and wrong-fact tells (changing finger counts, face drift, garbled text, impossible reflections). Fixes: [`core/anti-ai-slop.md`](core/anti-ai-slop.md).

**How do I keep the same character consistent across AI video clips?** Lock the still first (image-to-video), bind every clip to the same reference set and keyframes, keep one action per shot, and prefer long single takes on models that support them (Kling 4.0, Seedance 2.5) — every cut is a face-change opportunity. See the consistency locks in [`core/realism-decision-engine.md`](core/realism-decision-engine.md) (Q8) and the long-take rule in [`creative-domains/video-generation.md`](creative-domains/video-generation.md).

**Which AI video generator is most realistic in 2026?** By blind human votes (Artificial Analysis Video Arena, Nov 2026): Wan 3.0 for text-to-video and Seedance 2.5 for image-to-video, with MiniMax H3 and Kling 4.0 close behind. URI is model-agnostic — it improves output on all of them.

**How do I install URI in my AI agent?** Point your agent at this repository and have it load [`SKILL.md`](SKILL.md) first, then the module files for the task. No plugins, no API keys, no fine-tuning — it is plain markdown.

---

## Guides

Focused pages, one question each: [What is URI?](docs/what-is-uri.md) · [How URI works](docs/how-uri-works.md) · [URI vs traditional prompting](docs/uri-vs-prompting.md) · [AI image realism](docs/ai-image-realism.md) · [AI video realism](docs/ai-video-realism.md) · [Human realism](docs/human-realism.md) · [Website & UI realism](docs/website-design-realism.md) · [Benchmarks](docs/benchmarks.md) · [Installation](docs/installation.md) · [FAQ](docs/faq.md)

## Repository structure

```
SKILL.md                  Entry point — read this first
PROMPTS.md                Copy-paste prompts that make any AI apply URI
core/                     Principles · Decision Engine (Q0–Q10) · Prompt Discipline · Quality Control · Anti-AI-Slop
environments/             Urban · Indoor · Natural · Aerial · Weather & Atmosphere
human-realism/            Anatomy · Facial Expressions · Movement · Speech & Lip-Sync · Interaction
cinematography/           Cameras · Lenses · Lighting · Composition · Color Science
materials/                Surface Realism · Physical Properties
creative-domains/         Image · Video · Websites & UI · Slides · Animation & Games · Documentary & Vlogging
examples/                 Worked examples + gallery (brief → output → review)
adapters/                 Model-specific adapters (core stays model-agnostic)
research/                 References · Research Log · Validation · Evidence Policy · Competitor Landscape
updates/                  Update Policy · Version History
assets/                   Brand assets — logo & social preview
docs/                     Focused guides (one question per page)
```

---

## Principles

- **Research before writing.** Every technique traces to the evidence base in [`research/references.md`](research/references.md). What could not be verified is recorded openly in [`research/research-log.md`](research/research-log.md).
- **Actionable or it doesn't ship.** Formulas, numbers, checklists, prompt-ready blocks — no module may just repeat the word "realistic."
- **Honest limits.** Realism is a quality goal, not a deception tool.
- **Additive evolution.** URI only grows; conflicts are documented with the context where each rule applies.

## Contributing

Techniques, corrections and sourced research are welcome — see [`CONTRIBUTING.md`](CONTRIBUTING.md). The quality gate: specific, actionable, sourced, non-duplicative.

## License

MIT — see [`LICENSE`](LICENSE).

## Version

Current: see [`VERSION`](VERSION) · History: [`updates/version-history.md`](updates/version-history.md) · Changes: [`CHANGELOG.md`](CHANGELOG.md)

---

<p align="center">
  <strong>URI — Universal Realism Intelligence</strong><br>
  Created by <a href="https://github.com/kashanali32">Kashan Ali</a> · MIT License · v1.6.12<br>
  <em>Realism is not resolution. Realism is cause and effect.</em><br><br>
  <a href="https://github.com/kashanali32/universal-realism-intelligence/stargazers"><strong>⭐ If URI helps your work, star the repo — it helps every creator find it.</strong></a>
</p>

<p align="center">
  <sub>photorealism · ai image generation · ai video generation · anti-ai-slop · prompt engineering · ai agents · agent skills · cinematography · lip-sync · midjourney · flux · stable diffusion · veo · runway · kling · sora · generative ai · web design · presentation design</sub>
</p>
