# Validation — URI Testing & Benchmarking Framework

Purpose: the protocol for testing whether URI actually improves realism — benchmark tasks, A/B procedure, scoring, and reporting rules — so improvements are demonstrated with real runs, never asserted.

> **The honesty rule (non-negotiable): NEVER fabricate benchmark results.**
> A result exists only if a real generation was run, on a named model, with the prompts and outputs preserved. The tables in this file ship EMPTY as templates. Fill them only with real runs. An empty table is an honest "not yet tested"; an invented number is a defect in this project. Do not fabricate scores, improvements, percentages, or evaluator quotes — here or anywhere else in this repository.

---

## 1. Scoring dimensions

Every benchmark output is scored 0–100 on each applicable dimension from `core/quality-control.md`:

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

**Critical-failure rule:** a high average must not hide a critical failure. Any dimension scored below 40, or any single obvious artifact a casual viewer would spot (extra finger, morphing face, garbled hero text, impossible shadow), marks the output **FAIL — critical** regardless of the mean score. Report the failing dimension by name.

## 2. Standard A/B protocol (applies to every benchmark task)

For each task, on each model tested:

1. **Baseline run (WITHOUT URI):** generate from the naive brief for the task (a typical short user prompt, recorded verbatim). Default settings unless the task says otherwise. Save the output and the exact prompt.
2. **URI run (WITH URI):** generate from the URI brief/prompt for the same task (built with the relevant modules; recorded verbatim). Same model, same aspect/duration class, same seed where the tool supports it — and record where it does not.
3. **Score both outputs** on the §1 dimensions (mark non-applicable dimensions n/a rather than guessing).
4. **Record, in writing:**
   - Identified improvements (URI run vs baseline, dimension by dimension)
   - Remaining defects (in BOTH runs — URI is not assumed better; if it is worse on a dimension, say so)
   - Model-specific limitations encountered (ignored negatives, duration caps, no seed control, etc.)
5. **Human expert evaluation:** wherever possible, at least one human with relevant craft experience (photographer, editor, designer) reviews the pair blind (not told which is which) and records a preference + reasons. Model self-scoring alone is a weaker signal and must be labelled as such.
6. **Log the run** in the results table (§4) with date, model + version, and links/paths to the preserved prompts and outputs. Unverifiable or unreproducible runs do not count.

## 3. The 15 benchmark tasks

Each task states the brief to test. "Naive brief" = the WITHOUT-URI prompt; "URI brief" = built from the cited modules at run time and recorded verbatim.

| # | Task | Test brief | Primary URI modules |
|---|---|---|---|
| 1 | Realistic street photograph | A candid street scene in a busy city, people going about their day | Photo formula, environments/urban, entropy pass |
| 2 | Natural human portrait | A portrait of a person in their 40s, natural light, no retouching look | Skin block, lens table, film behaviour (Portra 400) |
| 3 | Talking-head video | A person speaking one short sentence to camera | Shot formula, gaze/blink, lip-sync, talking-head rules |
| 4 | Travel vlog | A short handheld vlog segment in a new city | Phone bundle, vlog module, mixed registers |
| 5 | Drone city footage | An aerial pass over a dense city district | Aerial environment rules, drone camera grammar |
| 6 | Corporate office | A believable working office interior, people at desks | Indoor environments, logical clutter, mixed light |
| 7 | Documentary scene | A documentary-style scene of a craftsperson at work | Documentary module, available light, foreground obstruction |
| 8 | Podcast recording | Two people in conversation, listener visible | Podcast/listening behaviour, real room, locked cameras |
| 9 | Product advertisement | A product photo/video for a physical consumer product | Product photography, material behaviour, contact shadows |
| 10 | Professional website | A landing page for a real-type business with real content needs | Web brief process, art direction, tell→fix table |
| 11 | Corporate slide deck | A short results deck with real-type data | Action titles, one-idea slides, data integrity, template |
| 12 | Game environment | A playable-looking game environment scene | Games module (note: thinnest sourcing — flag in report) |
| 13 | Character animation | A short animated character shot with a simple action | Animation style-lock, easing, character sheet |
| 14 | Natural landscape | A landscape scene with weather and atmosphere | Natural environments, aerial perspective, film/sensor behaviour |
| 15 | Complex indoor environment | A multi-room-feeling interior with mixed light sources and lived-in detail | Indoor environments, mixed lighting, entropy pass |

## 4. Results tables (TEMPLATES — fill only with real runs)

### 4.1 Run index

| Date | Task # | Model + version | Evaluator (human / model-labelled) | Baseline mean | URI mean | Critical failures | Prompts/outputs preserved at |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### 4.2 Per-run record (one per run)

```markdown
### Run: <date> — Task <#> <name> — <model + version>
- Naive prompt (verbatim): ""
- URI prompt/brief (verbatim): ""
- Settings: <aspect/duration/seed if any>
- Scores (0–100 per dimension; n/a allowed):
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
- Critical failures (either run):
- Identified improvements:
- Remaining defects:
- Model-specific limitations:
- Human evaluator notes (blind preference + reasons, if obtained):
```

## 5. Reporting rules

- Report per-dimension scores, never only a single blended number.
- Report failures with the same prominence as improvements; a benchmark where URI loses on a dimension is valuable data, not an embarrassment to hide.
- Aggregate claims ("URI improves X by Y") may only be made over ≥ 5 completed runs of the same task/model class, with the run index linked.
- Re-run benchmarks after major URI versions and after major model releases; keep old results, dated — never overwrite history.
- If a task has never been run, its status is **NOT TESTED**. That is the correct and complete statement.

---

## 6. Acceptance protocol (v1.1, added 2026-11-30)

Prompted by external tester reports that URI-processed prompts sometimes produced *worse* output than plain briefs, and confirmed by this project's own Run 001 Trial 1 (URI 74.9 vs baseline 79.9). From v1.1 onward:

- Every URI version that changes prompt construction (a MINOR or MAJOR bump) must be validated on at least one preserved benchmark brief per affected medium before the version is described as an improvement anywhere in this repo.
- Validation = the §2 A/B protocol **plus** the acceptance gates in `core/quality-control.md` (v1.1 addendum): no critical failure, net win, ≥ 3 trials, regression rule.
- The v1.1 hypothesis under test: the failure mechanism is **requirement overload without priority** (see `core/prompt-discipline.md`). Run 001 Trial 2 (URI v1.1 prompt, same brief) is the first gated test; its result — win or lose — is recorded in `benchmark-runs/run-001/SCORECARD.md`.
- External tester feedback is logged in the research log with the same standing as internal runs: what was tested, on which model if known, and what failed. Unverifiable reports are logged as reports, not as results.
