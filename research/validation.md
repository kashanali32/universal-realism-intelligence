# Validation — URI Testing & Benchmarking Framework

Purpose: the protocol for testing whether URI actually improves realism — objectives, hypotheses, benchmark tasks, image and video protocols, scoring, blind review, and reporting rules — so improvements are demonstrated with real runs, never asserted.

> **The honesty rule (non-negotiable): NEVER fabricate benchmark results.**
> A result exists only if a real generation was run, on a named model, with the prompts and outputs preserved. The tables in this file ship EMPTY as templates. Fill them only with real runs. An empty table is an honest "not yet tested"; an invented number is a defect in this project. Do not fabricate scores, improvements, percentages, or evaluator quotes — here or anywhere else in this repository.

> **The design principle:** this benchmark is not designed to prove URI successful. It is designed so URI's weaknesses are exposed with the same clarity as its strengths. The most valuable output is independently reproducible evidence — not an impressive score.

Related documents: `benchmarks/multi-model-protocol.md` (cross-generator runs), `benchmarks/run-sheets.md` (prepared runs awaiting owner cost approval), `benchmarks/evidence-dashboard.md` (evidence count), `core/quality-control.md` (12 dimensions + Floor/Reflex/Finish gates), `core/independent-reviewer.md` (reviewer procedure), `research/evidence-policy.md` (confidence/tested-status tags).

---

## 1. Benchmark objectives and hypotheses

### 1.1 Objectives

1. Measure whether URI-guided generation produces more realistic output than an unguided baseline, **per task, per model, per medium** — never as one blended claim.
2. Map where URI helps, where it ties, and where it **hurts**, so corrections feed back into modules and evidence tags.
3. Produce evidence a third party can reproduce: frozen briefs, verbatim prompts, named models with exact versions, settings, seeds where available, preserved outputs, blind scores.
4. Track change over URI versions and model releases without overwriting history.

### 1.2 Hypotheses (falsifiable — each can fail)

- **H0 (null):** URI-guided output is not measurably more realistic than baseline output on the same brief, model and settings. Any apparent difference is within rater spread / run-to-run noise.
- **H1 (targeted improvement):** URI improves the specific dimensions its modules address for that task (e.g. material realism, lighting consistency, contact plausibility) more than dimensions it does not address.
- **H2 (overload risk):** On some tasks/models, URI prompts make output **worse** through requirement overload without priority (observed in Run 001 Trial 1: URI 74.9 vs baseline 79.9). H2 predicts losses concentrate where the URI brief is longest relative to the naive brief.
- **H3 (medium asymmetry):** URI's effect differs between image and video; a win in one medium does not predict a win in the other. Image and video results are therefore never merged (§5).
- **H4 (model dependence):** URI's effect size varies by generator; a result on one model does not transfer to another without its own run.

A cycle that cannot, in principle, return "H0 not rejected" or "URI worse" is not a benchmark — it is marketing. Every cycle must be capable of embarrassing the framework.

---

## 2. The 15-task benchmark matrix

Tasks are chosen to cover **different realism challenges**, not similar prompts. Each task states the challenge it isolates, the medium, and the primary dimensions (§6) it stresses. "Naive brief" = the WITHOUT-URI prompt a typical user would write; "URI brief" = built from the cited modules at run time and recorded verbatim. Briefs are frozen before a cycle starts and never changed mid-cycle; tasks may be added between cycles.

| # | Task | Medium | Realism challenge isolated | Primary dimensions stressed |
|---|---|---|---|---|
| 1 | Human face, close portrait | Image | Skin texture, pores, gaze, teeth, age marks; no beauty-filter look | Human realism, material, camera |
| 2 | Hands interacting with an object | Image | Finger count, joint plausibility, grip contact, occlusion | Human realism, physical plausibility |
| 3 | Full body in movement | Video | Gait, weight, balance, clothing behaviour, foot contact | Human realism, temporal, physical |
| 4 | Food, served and partly eaten | Image | Steam, gloss, texture, mess, portion plausibility | Material, lighting, contextual |
| 5 | Product with reflective materials | Image | Reflections with a source, labels/text, contact shadow | Material, lighting, artifacts |
| 6 | Lived-in interior | Image | Mixed practical light, clutter logic, wear, depth layers | Environmental, spatial, lighting |
| 7 | Busy street scene | Image | Crowd plausibility at distance, signage, vehicles, entropy | Environmental, contextual, spatial |
| 8 | Animal in a real habitat | Image | Fur/feather structure, anatomy, eye catchlights, ground contact | Physical, material, environmental |
| 9 | Vehicle in motion / parked with wear | Image or video | Proportions, reflections, wheels, road contact, dirt logic | Physical, material, spatial |
| 10 | UI screenshot / landing page | Image (screenshot) | Real content, typography, spacing, no fake-dashboard tells | Design quality, contextual, artifacts |
| 11 | Document / printed text close-up | Image | Legible text, paper behaviour, print imperfections | Artifacts, material, contextual |
| 12 | Night scene, artificial light | Image or video | Multiple colour temperatures, falloff, noise, blown highlights | Lighting, colour, camera |
| 13 | Rain / wet materials | Image or video | Wet-surface reflectivity, droplets, soaked fabric, reflections | Material, physical, lighting |
| 14 | Crowd scene | Image or video | Repeated faces, scale consistency, overlapping bodies | Human realism, spatial, contextual |
| 15 | Video motion + identity lock | Video | Same character across shots, temporal stability, no morphing | Temporal, human realism, camera |

Notes:
- This matrix supersedes the earlier 15-task list (street photo, portrait, talking head, vlog, drone, office, documentary, podcast, product ad, website, slide deck, game environment, character animation, landscape, complex interior) from 2026-12-18, because several of those tasks stressed overlapping challenges. Prior runs against the old list (Run 001–004) remain valid historical evidence and are preserved in `benchmark-runs/`; they are not re-labelled as matrix results.
- A full cycle = all 15 tasks on one model is the ideal; a partial cycle must state which tasks were run and must not generalise to unrun tasks.
- 15 tasks × 3 generators is meaningful only because the tasks differ. Running 15 similar prompts on 3 generators would measure one challenge 45 times.

---

## 3. With-URI / without-URI comparison rules

These rules apply to every task, every model, every medium:

1. **Same brief, same conditions.** One frozen written brief per task. Both arms use the same model (exact version), same aspect/duration class, same seed where the tool supports it — and record where it does not. Default settings unless the brief states otherwise.
2. **Baseline arm (WITHOUT URI):** generate from the naive brief — a typical short user prompt, recorded verbatim. No URI modules, no realism vocabulary added by the tester.
3. **URI arm (WITH URI):** generate from the URI brief built with the relevant modules (or flattened from a Realism Specification, `core/realism-specification.md`), recorded verbatim. The URI version used is recorded.
4. **No cherry-picking.** Minimum 3 generations per arm where cost allows; **all** outputs are preserved and scored, not the best. If only 1 run per arm is affordable, label the cell `n=1` and treat conclusions as preliminary.
5. **No post-hoc repair.** Outputs are scored as generated. Cropping, retouching, upscaling or re-rolling one arm only invalidates the comparison; if any processing is applied, it is applied identically to both arms and recorded.
6. **Prompt-length honesty.** Record both prompt lengths. If the URI arm wins only where its prompt is far longer, that is a finding about prompt length as much as about URI (see H2) and must be reported as such.
7. **Failures are results.** Refusals, morphing, unusable output, ignored instructions — reported, never discarded (§10).
8. **One variable.** Between arms, only the prompt/brief construction changes. Model, settings, seed policy, evaluator pool and scoring rubric stay fixed within a cycle.

---

## 4. Image test protocol

1. Freeze the brief and both prompts (naive + URI) before any generation.
2. Generate ≥3 outputs per arm (or label `n=1`), same size/aspect, seed recorded where supported.
3. Preserve originals unedited with filenames that encode task/arm/run — but strip those labels before blind review (§7).
4. Automated pre-screen (`tools/qc/uri_qc.py`) may flag technical properties (dimensions, clipping, saturation, sharpness estimate). It never replaces human scoring and its thresholds are heuristic, not validated realism measures.
5. Blind scoring on the §6 rubric by ≥2 independent evaluators where possible; report per-evaluator scores and spread.
6. Physical Scene Audit (`core/physical-scene-audit.md`) on at least one output per arm: geometry, contact, material, lighting findings.
7. Record metadata (§8), verdict per §11, and file the run record (§9.3).

## 5. Video test protocol (separate — never merged with image)

1. Freeze the brief, shot list and both prompts before generation. State duration, aspect, frame rate class and whether reference images / character sheets are used (identity-lock tasks must state this explicitly; see `creative-domains/video-generation.md` §24).
2. Generate ≥3 clips per arm where cost allows (or label `n=1`); same duration class and camera-move instruction in both arms.
3. Score **frames and motion separately**: extract stills at fixed timestamps (start / middle / end minimum) for the image-style dimensions, and score temporal dimensions on the moving clip (identity stability, morphing, contact persistence, light-direction lock, camera inertia).
4. Identity tasks: compare the same character across shots frame-by-frame; record where identity breaks, not just a summary score.
5. **Separate benchmarks rule:** image results and video results are reported in separate tables with separate verdicts. They are never averaged into one score, one "URI improvement" number, or one headline. A framework can be good at stills and bad at motion; merging hides exactly that.
6. Record metadata (§8) including model version and any seed/reference controls; file the run record (§9.3).

---

## 6. Scoring rubric

Every output is scored 0–100 on each applicable dimension from `core/quality-control.md`. Mark non-applicable dimensions `n/a` rather than guessing.

| # | Dimension | Applies to |
|---|---|---|
| 1 | Physical plausibility | All |
| 2 | Environmental authenticity | All visual |
| 3 | Human realism | Outputs with people |
| 4 | Camera authenticity | Photo / video |
| 5 | Material realism | All visual |
| 6 | Lighting consistency | All visual |
| 7 | Spatial coherence | All visual |
| 8 | Temporal consistency | Video / animation / sequences |
| 9 | Color authenticity | All visual |
| 10 | Contextual accuracy | All |
| 11 | Design quality | Web / UI / slides |
| 12 | Absence of obvious generation artifacts | All |

**Anchors (apply per dimension):** 90–100 indistinguishable from a real capture/artefact at normal viewing; 75–89 convincing, flaws found only on inspection; 60–74 plausible at a glance, clear AI tells on inspection; 40–59 obvious tells a casual viewer spots; below 40 broken on that dimension.

**Critical-failure rule:** a high average must not hide a critical failure. Any dimension scored below 40, or any single obvious artifact a casual viewer would spot (extra finger, morphing face, garbled hero text, impossible shadow), marks the output **FAIL — critical** regardless of the mean score. Report the failing dimension by name. (The multi-model protocol's acceptance gate uses <50 as its fail line; where both apply, the stricter line governs acceptance and the difference is stated in the report.)

**Floor / Reflex / Finish mapping:** Floor findings (hard blockers — anatomy, identity break, illegible hero text, accessibility failure in UI) fail the output outright. Reflex findings (default-rule violations with documented exceptions possible) are counted and listed. Finish findings (polish) are noted last and never fixed ahead of Reflex findings. See `core/quality-control.md` §13.

**Reporting scores:** per-dimension scores always; a mean may accompany them, never replace them. Report inter-rater spread, not just the mean. Single-rater results are labelled `single-rater, non-blind` wherever cited (the existing Run 001–004 scorecards carry this limit).

---

## 7. Blind-review form (copy-paste)

Evaluators must not know which output is baseline vs URI, or which model made which. Outputs are stripped of labels, shuffled, and presented in randomised order. One form per output per evaluator.

```markdown
### Blind review — <cycle id> — output <randomised id>
- Evaluator: <name/handle> · Date: YYYY-MM-DD
- Medium: image / video · Task #: <from matrix, if disclosed to evaluator>
- I do not know which condition or model produced this output: yes / no
  (if no, state what you know — this form is then labelled non-blind)

Scores 0–100 (n/a allowed, with reason):
| Dimension | Score | Evidence (what you actually see) |
|---|---|---|
| Physical plausibility | | |
| Environmental authenticity | | |
| Human realism | | |
| Camera authenticity | | |
| Material realism | | |
| Lighting consistency | | |
| Spatial coherence | | |
| Temporal consistency (video) | | |
| Color authenticity | | |
| Contextual accuracy | | |
| Design quality (UI) | | |
| Absence of obvious artifacts | | |

- Critical failure? yes / no — if yes, name it:
- Floor / Reflex / Finish findings:
- The single most unrealistic thing in this output:
- The single most convincing thing in this output:
- Overall: would a casual viewer accept this as real? yes / borderline / no
```

After scoring, a separate unblinding step maps randomised ids back to arms/models and computes verdicts. Evaluators never unblind their own forms.

---

## 8. Model and run metadata (reproducibility)

Every run records, at minimum:

| Field | Why |
|---|---|
| Date of generation | Models change silently; results expire |
| Model name + **exact version** | "Same model" is meaningless without version |
| Access route (API / web / local) + settings | Defaults differ by surface |
| Seed (or "not supported / not exposed") | Reproducibility boundary, stated honestly |
| Size / aspect / duration / fps class | Conditions must match across arms |
| Naive prompt, verbatim | Baseline must be auditable |
| URI prompt/brief, verbatim + URI version | The treatment must be auditable |
| Reference images attached (if any) | Identity/style inputs change the test |
| Number of generations per arm (n) | `n=1` cells are preliminary |
| Evaluators + blind status | Evidence strength |
| Artefact paths/links (originals preserved) | Unverifiable runs do not count |
| Cost (generations used) | Budget honesty for replication |

A result missing model version, verbatim prompts, or preserved outputs **does not exist** for reporting purposes.

---

## 9. Results tables (templates — empty/honest)

Image and video results are kept in **separate tables** (§5). Fill only with real runs.

### 9.1 Image results

| Date | Task # | Model + version | n/arm | Baseline mean | URI mean | Critical failures (base/URI) | Verdict | Evaluators (blind?) | Artefacts |
|---|---|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | not yet run | — | — |

### 9.2 Video results

| Date | Task # | Model + version | n/arm | Baseline mean | URI mean | Critical failures (base/URI) | Verdict | Evaluators (blind?) | Artefacts |
|---|---|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | not yet run | — | — |

### 9.3 Per-run record (one per run)

```markdown
### Run: <date> — Task <#> <name> — <model + version> — <image|video>
- Naive prompt (verbatim): ""
- URI prompt/brief (verbatim): "" (URI version: )
- Settings: <size/aspect/duration/seed/access route>
- Scores (0–100 per dimension; n/a allowed; per evaluator in appendix):
  | Dimension | Baseline | URI |
  | Physical plausibility | | |
  | Environmental authenticity | | |
  | Human realism | | |
  | Camera authenticity | | |
  | Material realism | | |
  | Lighting consistency | | |
  | Spatial coherence | | |
  | Temporal consistency | | |
  | Color authenticity | | |
  | Contextual accuracy | | |
  | Design quality | | |
  | Absence of obvious artifacts | | |
- Critical failures (either arm):
- Identified improvements:
- Remaining defects (BOTH arms):
- Model-specific limitations:
- Blind evaluator notes (preference + reasons, if obtained):
- Verdict: URI better / tie / URI worse / inconclusive — and why
```

---

## 10. Failed-run documentation

Failed runs are evidence, not waste. Document every one:

- **Generation failures:** refusals, errors, empty/unusable output, morphing beyond scoring. Record prompt, model, date, and what happened. A refusal on one arm only is itself a comparative finding.
- **Process failures:** stages not followed (e.g. reference-first skipped), labels leaked to evaluators, settings mismatched between arms. Record what deviated and which conclusions it invalidates. (Example already in repo: the 2026-12-18 A/B was a prompt comparison, not staged production — recorded as a process failure in `examples/gallery/chai-stall-ab/scene-audit-and-review.md`.)
- **URI-worse results:** published with the same prominence as wins, with a hypothesis for why (overload, wrong module, model ignoring instruction) and the module change it triggered, if any.
- **Aborted cycles:** if a cycle stops early (cost, access, model retirement), record where it stopped and which cells remain NOT TESTED. Partial cycles never silently become full claims.

Failed and partial tests count in `benchmarks/evidence-dashboard.md` with the same standing as passes.

---

## 11. Limitations and publication policy

**Verdicts** are one of: **URI better** (net win beyond rater spread, no new critical failure), **tie** (difference within rater spread / noise), **URI worse**, or **inconclusive** (n too small, process failure, evaluator disagreement too wide). Inconclusive is a legitimate, publishable outcome.

**Publication policy:**
- Wins, losses, ties and inconclusive results are **all published**, in the same tables, with the same prominence.
- Aggregate claims ("URI improves X") may only be made over ≥5 completed runs of the same task/model/medium class, with the run index linked. No cross-medium aggregates. No cross-model aggregates without per-model breakdown.
- If a task has never been run, its status is **NOT TESTED**. That is the correct and complete statement.
- Re-run after major URI versions and major model releases; keep old results dated — never overwrite history. Results describe the model version and date tested, not the model forever.
- External tester feedback is logged with the same standing as internal runs: what was tested, on which model if known, and what failed. Unverifiable reports are logged as reports, not results.
- Evidence tags (`research/evidence-policy.md`) move from `untested` to `partially-tested`/`tested` only on the basis of runs documented here.

**Known limitations of this framework:**
- Scores are human judgements on an anchored rubric, not physical measurements; inter-rater spread is part of the result.
- Generators are stochastic and versioned opaquely; exact replication may be impossible even with seeds recorded.
- Prompt-based treatment confounds URI content with prompt length and structure (§3 rule 6).
- Small n (cost-bound) means most early cells will be preliminary; the framework says so rather than inflating them.
- Automated QC metrics are heuristic pre-screens, not validated realism measures.

---

## 12. Acceptance protocol (v1.1, added 2026-11-30)

Prompted by external tester reports that URI-processed prompts sometimes produced *worse* output than plain briefs, and confirmed by this project's own Run 001 Trial 1 (URI 74.9 vs baseline 79.9). From v1.1 onward:

- Every URI version that changes prompt construction (a MINOR or MAJOR bump) must be validated on at least one preserved benchmark brief per affected medium before the version is described as an improvement anywhere in this repo.
- Validation = the §3 comparison rules **plus** the acceptance gates in `core/quality-control.md` (v1.1 addendum): no critical failure, net win, ≥3 trials, regression rule.
- The v1.1 hypothesis under test: the failure mechanism is **requirement overload without priority** (see `core/prompt-discipline.md`). Run 001 Trial 2 (URI v1.1 prompt, same brief) is the first gated test; its result — win or lose — is recorded in `benchmark-runs/run-001/SCORECARD.md`.
