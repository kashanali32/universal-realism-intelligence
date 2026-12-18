# Multi-Model Validation Protocol

Purpose: test whether URI improves realism **across different generators**, under identical conditions, with blind evaluation — and publish whatever comes out, including losses. This extends the single-model A/B protocol in `research/validation.md`; that file's honesty rule applies here in full: **never fabricate results. Empty tables are honest; invented numbers are a defect.**

> Status at creation (2026-12-18): protocol only. **No multi-model runs have been executed yet.** The results table below ships empty.

---

## 1. Design

For each benchmark task (brief) and each model:

1. **Same task, same conditions.** One written brief per task, frozen before any generation. Same aspect/duration class, same seed where the tool supports it (record where it does not), default settings unless the brief states otherwise.
2. **Two runs per model:** baseline (naive user prompt, verbatim) and URI (prompt built from the Realism Specification, `core/realism-specification.md`, verbatim). Prompts and outputs preserved unedited.
3. **Multiple runs:** minimum 3 generations per condition where cost allows; report all, not the best. If only 1 run is affordable, label the cell `n=1` and treat conclusions as preliminary.
4. **Models named exactly** (name + version + date accessed). A result without a named model does not exist.

## 2. Blind evaluation

- Outputs are stripped of condition labels, shuffled, and scored by evaluators who do not know which is baseline vs URI, or which model made which.
- Scoring: the 12 dimensions in `core/quality-control.md` (0–100 each, critical-failure rule applies: any dimension <50 = fail regardless of mean).
- Minimum 2 independent evaluators per output; report inter-rater spread, not just the mean. Single-rater results are labelled `single-rater, non-blind` wherever cited (the existing Run 001–004 scorecards carry this limit).
- Automated QC (`tools/qc/`) may pre-screen technical properties; it never replaces human scoring.

## 3. Reporting

Per task × model cell, publish: prompts verbatim, settings, all outputs (or durable links), per-dimension scores per evaluator, identified improvements, remaining defects in **both** conditions, and an explicit verdict: URI better / tie (within rater spread) / URI worse. Failed generations (refusals, morphing, unusable output) are results and are reported, not discarded.

## 4. Results table (template — empty until real runs exist)

| Date | Task | Model (version) | n per condition | Baseline mean | URI mean | Verdict | Evaluators | Artefacts |
|---|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | not yet run | — | — |

## 5. Task set (proposed, frozen before first run)

1. Human portrait in a real place (chai-stall brief — spec already written).
2. Interior with mixed practical light.
3. Product shot with reflective materials.
4. Short video: one subject, one camera move, identity lock.
5. Website hero section screenshot brief.

Tasks may be added between cycles, never changed mid-cycle.

## 6. What counts as success for URI

Not "URI always wins." Success is a **measured, per-model, per-task map** of where URI helps, where it ties, and where it hurts — feeding corrections back into modules and evidence tags (`research/evidence-policy.md`: principles exercised here move from `untested` to `partially-tested`/`tested`).
