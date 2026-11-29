![Universal Realism Intelligence — AI that understands how reality actually works](IMG-20261129-WA0012.png)

# Universal Realism Intelligence (URI)

**The open-source realism skill for AI agents.** URI teaches any AI model or agent how to generate images, videos, websites, slides, animations and game content that follow how reality actually works — instead of how AI imagines it.

> *"Do not make the world look like AI imagines reality. Make AI understand how reality actually works."*

AI output looks "AI" for a learnable reason: it is the statistical average — smooth skin, sourceless light, too-clean environments, constant-speed motion, purple-gradient websites. Real media is the opposite: **specific, physically-caused imperfection**, produced by one camera, one lens, one light source, one body, one place, at one moment — with every element agreeing about those causes. URI encodes that craft as modular, actionable instructions any agent can load and follow.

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

## Who it's for

Content creators, filmmakers, designers and developers who generate with AI — and the agents working for them. URI is model-agnostic: it works as instructions for text models, image generators (Midjourney, FLUX, SDXL…), video generators (Veo, Runway, Kling, Sora-class, Seedance…), coding agents, website builders, presentation generators, 3D and animation systems. If a model can't generate media directly, URI tells it to produce production-grade prompts, briefs, shot lists and specifications instead.

## Quick start

1. Give your agent the entry point: **[`SKILL.md`](SKILL.md)**.
2. The agent loads `core/` first, runs the 10-question **Realism Decision Engine** before generating, then loads the modules for your medium (photos, video, environments, human performance, cinematography, materials, web, slides, animation/games).
3. Before delivering, the agent scores the output with the **Quality Control** framework (0–100 across 12 dimensions — any dimension under 50 fails, no matter how good the average looks) and scans it against the **Anti-AI-Slop** catalogue.

Worked before/after examples live in [`examples/`](examples/) — portrait, street photo, product shot, vlog shot, walking scene, drone shot, two website briefs, and filled evaluation scorecards.

## Repository structure

```
SKILL.md                  Entry point — read this first
core/                     Principles · Decision Engine · Quality Control · Anti-AI-Slop
environments/             Urban · Indoor · Natural · Aerial · Weather & Atmosphere
human-realism/            Anatomy · Facial Expressions · Movement · Speech & Lip-Sync · Interaction
cinematography/           Cameras · Lenses · Lighting · Composition · Color Science
materials/                Surface Realism · Physical Properties
creative-domains/         Image · Video · Websites & UI · Slides · Animation & Games · Documentary & Vlogging
examples/                 Worked prompt, brief and evaluation examples
research/                 References · Research Log · Validation (benchmark protocol)
updates/                  Update Policy · Version History
```

## Principles

- **Research before writing.** Every technique in URI traces to the evidence base in [`research/references.md`](research/references.md) (40+ sources: cinematography and photography practice, gaze/blink/lip-sync science, environment-realism workflows, design systems, finishing/QC practice). What could not be verified is recorded openly in [`research/research-log.md`](research/research-log.md).
- **Actionable or it doesn't ship.** Formulas, numbers, checklists, prompt-ready blocks — no module is allowed to just repeat the word "realistic."
- **Honest limits.** URI maximises realism; it does not promise that output is indistinguishable from real media or undetectable — detectors and provenance systems (C2PA, SynthID) evolve, and platforms may require labelling synthetic media. Realism is a quality goal, not a deception tool.
- **Additive evolution.** URI improves through a scheduled research update system (see [`updates/update-policy.md`](updates/update-policy.md)). Useful principles are never deleted because something newer appeared; conflicts are documented with the context where each applies.

## Benchmarks

URI ships a 15-task benchmark protocol (street photo, portrait, talking head, vlog, drone city, office, documentary, podcast, product ad, website, slide deck, game environment, character animation, landscape, complex interior) in [`research/validation.md`](research/validation.md). Result tables start empty on purpose: **results are only recorded from real runs** — never fabricated.

## Contributing

Techniques, corrections and sourced research are welcome — see [`CONTRIBUTING.md`](CONTRIBUTING.md). The quality gate: specific, actionable, sourced, non-duplicative.

## License

MIT — see [`LICENSE`](LICENSE). Use it in your agents, products and pipelines.

## Version

Current: see [`VERSION`](VERSION) · History: [`updates/version-history.md`](updates/version-history.md) · Changes: [`CHANGELOG.md`](CHANGELOG.md)
