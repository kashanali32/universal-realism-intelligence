# Update Policy — URI Continuous Improvement

Purpose: how URI improves over time — who runs updates, what may change, what may never be removed, and how versions and changes are recorded.

---

## 1. How updates actually happen (read this first)

**The skill does not update itself.** A document cannot research, browse, or edit anything. URI updates are executed by the project's **scheduled external automation**: a daily research pass run by an external agent on a schedule, which reads the live web, applies the quality gate below, edits this repository additively, and reports a short summary of what changed.

- If that scheduled automation is not running, URI does not change — and no file in this repo should claim otherwise.
- The same updates can also be run manually by any contributor or agent following this policy; the policy, not the runner, is what makes an update legitimate.
- GitHub-side automation (e.g. a scheduled workflow that opens update pull requests) is an acceptable equivalent runner, provided it follows §§2–5.

## 2. The additive-only rule

- **Never delete a useful existing principle merely because a newer technique becomes available.** New knowledge is appended and integrated; old knowledge stays.
- Refinements are allowed (tightening wording, adding a condition, correcting a parameter with a cited source) but the change and its reason must appear in the changelog.
- **When principles conflict, do not pick a silent winner.** Document the conflict in the relevant module: state both principles, and define the context in which each applies (model, medium, production style). Context resolves most apparent conflicts — e.g. "deep focus" is correct for phone UGC and wrong for an 85mm portrait brief.
- The only permitted deletions: exact duplicates, and content shown to be factually wrong — and even then the correction is recorded in the changelog with its source, not silently erased.

## 3. The quality gate (every addition must pass all four)

1. **Specific** — a prompt pattern, a parameter, a number, a workflow step, a decision rule. "Make it more realistic" is not an addition.
2. **Actionable** — a model or creator can apply it directly, without further interpretation.
3. **Sourced** — supported by a source that was actually read (official documentation, tested practitioner workflow, research write-up). Add the source to `research/references.md` and log the pass in `research/research-log.md`.
4. **Non-duplicative** — check the existing modules first; if the knowledge is already there, improve its wording or context instead of adding a parallel copy.

Additions that fail the gate are not added "for now" — they are skipped. A day with nothing solid produces no addition and a one-line log note, not padding.

## 4. Versioning

- The repository version lives in the `VERSION` file and follows semantic-style numbering: **MAJOR.MINOR.PATCH**.
  - **PATCH** — a dated technique addition, a parameter correction, a new example.
  - **MINOR** — a new module, a substantially expanded module, a new benchmark cycle.
  - **MAJOR** — a restructuring of the core principles or module architecture.
- Every version bump is recorded in `updates/version-history.md` and summarised in `CHANGELOG.md` with: date, version, what was added/changed, and the sources behind it.
- Historical versions are preserved (git history / tags). Never rewrite a past version's content to make it look current.

## 5. Monthly re-verification (standing obligation)

Model-specific parameters, capabilities and prices churn monthly. Once a month, the update runner (or a contributor) must:

- Re-check every model-specific claim in the skill (settings, CFG/step ranges, feature names, duration caps, pricing if cited) against the model's **current official documentation**.
- Mark each checked claim in the research log as re-verified (with date) or corrected (with source).
- Downgrade or annotate any claim that can no longer be verified — annotation, not silent deletion (see §2).

## 6. What an update run does, step by step

1. Read the current skill/modules to know what already exists.
2. Research for new, concrete realism techniques and model changes.
3. Apply the §3 quality gate.
4. Append dated additions (modules + `research/research-log.md` + `research/references.md`).
5. Bump `VERSION` per §4 and write the changelog/version-history entries.
6. Report a short summary: what was added, where, and what was checked but rejected (and why).
