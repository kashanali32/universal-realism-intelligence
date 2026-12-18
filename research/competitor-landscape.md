# Competitor Landscape — Strengths, Gaps, Adopt / Convert / Avoid

**Date:** 2026-12-18 · **Method:** external competitor audit supplied by the maintainer, cross-checked against URI's actual repository. **Honesty distinction:** most competitor findings are README-level (what a project *describes*), not implementation-verified. A README can describe a feature without proving its quality. Star/fork figures below are **as reported in the 2026-12-18 audit**, not live-verified facts, and stars do not determine search or AI-recommendation ranking.

## Summary

| Project (as named in audit) | Reported strength | URI opportunity | Decision |
|---|---|---|---|
| Blender Programmatic Studio | Executable 3D pipeline, scene auditing | Physical scene audit, material validation | **Convert** → `core/physical-scene-audit.md` (universal, not Blender-bound) |
| blender-agent-skills | Small specialist skills, install scopes | Module responsibility clarity, install experience | **Adopt concept** — existing module map; no duplication |
| blender-procedural-animation-skill (173★/20 forks reported) | Multi-agent stages, independent review, quality gates | Independent reviewer, animation gates, contact validation | **Convert** → `core/independent-reviewer.md` |
| Threejs-Awesome-Graphics-Agent-Skills (862★/95 reported) | Implementation examples, visual validation | Example gallery, diagnostic comparisons | **Convert** → `examples/gallery/` |
| unrender (41★/3 reported) | Reference-first staged reconstruction | Reference-first workflow, stage acceptance | **Convert** → `core/reference-first-workflow.md` |
| realism_influ | Evidence discipline, no universal recipe | Strengthen evidence policy | **Adopt into existing** `research/evidence-policy.md` (v1.2.0) |
| taste-skill (~128–130k★ reported) | Full design workflow, browser review, real assets | Browser screenshot audit, real-asset verification | **Convert** → websites-and-ui §7 |
| Hallmark (~70.9k★ reported) | Hard quality gates, tiered rules, viewport linting | Three-tier gates | **Convert** → quality-control §13; **avoid** theme-library as core |
| zero-slop | UI rubric/autopsy (unverified in audit) | Compare rubric criteria | **Inspect first** — no adoption without full review |
| MengTo/Skills | Working demos per skill | Gallery entries with brief→output→review | **Convert** → `examples/gallery/` |
| ai-image-realism-skill | Artifact taxonomy | Only genuinely new checks | **Inspect** — URI already covers image artifacts |
| scientific-agent-skills | Research provenance | Reproducibility discipline | **Adopt methods**, not unrelated workflow |
| video-prompting-skill | Character identity consistency | Identity lock procedure | **Convert** → video-generation §24 |
| cinematic-skills | Shot vocabulary, camera grammar | Cinematography examples | **Inspect** for gallery material |
| vibe-creating-skill | Model-specific prompting | Adapters, model-agnostic core | **Convert** → `adapters/` |
| threejs-cinematic-skill | Three.js camera/lighting presets | Domain adapter candidate | **Later** — adapter, not core |
| awesome-claude-video-skills | Directory/curation | External resources list | **Low priority** |

## Why competitors get visibility (audit synthesis)

Working demos and example galleries, one-command installation, narrow memorable positioning, executable tools (not only instructions), and community distribution. URI's counter-position: broadest cross-domain coverage + evidence discipline + executable QC — but documented capability is not proven capability until blind multi-model runs publish (`benchmarks/multi-model-protocol.md`).

## Avoid list

- Copying competitor text, code, themes or measurements (specific production values are not universal rules).
- Binding URI's universal core to one tool (Blender, one video model, one design system).
- Chasing star counts with artificial mentions; growth tracking stays honest (`updates/growth-tracking.md`).
