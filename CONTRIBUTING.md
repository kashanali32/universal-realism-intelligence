# Contributing to URI

URI grows by verified, practical knowledge. Contributions of techniques, corrections, examples and research are welcome.

## The quality gate

A contribution is accepted when it is all four:

1. **Specific** — a prompt pattern, a parameter, a number, a decision rule, a checklist item. "Make it more realistic" is not a contribution.
2. **Actionable** — an agent following it produces a measurably different output.
3. **Sourced** — cite the source you verified it from (official model docs, tested creator workflows, research, or documented production practice) in `research/references.md` format.
4. **Non-duplicative** — check the module map in `SKILL.md` first; extend the existing module rather than starting a parallel one.

## Rules

- **Additive by default.** Never delete a useful principle because a newer technique exists. If two principles conflict, document the conflict and the context in which each applies (see `updates/update-policy.md`).
- **No fabricated results.** Benchmark tables in `research/validation.md` are filled only from real runs, with the model, settings and prompts recorded. Illustrative examples must be labelled illustrative.
- **No evasion content.** URI is a realism-quality project. Contributions aimed at removing watermarks/provenance or defeating detectors are out of scope.
- **Honest uncertainty.** If a claim is a single test or an un-replicated observation, say so in the text — the research log's "could not verify" section is the model to follow.

## Process

1. Open an issue describing the technique and its source, or
2. Submit a pull request editing the relevant module, plus a line in `CHANGELOG.md` and, for new sources, an entry in `research/references.md`.
3. Every meaningful change gets a version-history entry in `updates/version-history.md`.

## Style

- English, plain and direct. Tables and paste-ready blocks over prose.
- Every module file opens with a one-line purpose statement.
- Numbers beat adjectives, always.

## Templates

Use the issue templates (`.github/ISSUE_TEMPLATE/`: bug report, technique request) and the pull request template (`.github/pull_request_template.md`) — they encode the quality gate above so reviews stay fast and honest.

## Spam and moderation

- Issues and pull requests must be about URI: techniques, corrections, examples, research, bugs in the docs or validation.
- Spam, unrelated promotion, and off-topic content are closed without discussion and reported as spam where GitHub allows. Repeat spam accounts may be blocked by the maintainer.
- Blank issues are disabled; use the bug report or technique request templates so reports carry the information reviews need.
- Security problems go through `SECURITY.md`, not public issues.
