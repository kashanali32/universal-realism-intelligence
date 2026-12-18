# Evidence Policy — Confidence, Sources and Tested Status

Purpose: every major realism principle in URI should say **how we know it**, **how confident we are**, **where it stops applying**, and **whether it has actually been tested** in a URI benchmark. Breadth without evidence discipline is just a longer prompt. This policy is the tagging schema; it does not upgrade any claim by itself.

> **Honesty rule:** a tag records the state of evidence. It never creates evidence. If a principle is untested, it says `untested`. If a source is a vendor claim, it says `vendor`. Downgrading a tag when evidence weakens is a correction, recorded in the changelog (update policy §2, §5).

---

## 1. The tag

Major principles carry a one-line annotation, placed at the end of the principle's section:

```
> **Evidence:** confidence: high|medium|low · source: primary|vendor|practitioner|unverified · status: tested|partially-tested|untested · limits: <where it stops applying>
```

Example:

```
> **Evidence:** confidence: high · source: primary · status: partially-tested · limits: phone-UGC briefs invert the depth-of-field guidance
```

## 2. Confidence levels

| Level | Meaning |
|---|---|
| `high` | Established real-world physics/optics/biology, or replicated in URI benchmarks |
| `medium` | Consistent practitioner evidence or one URI benchmark run; plausible mechanism, limited replication |
| `low` | Single-source, model-specific, fast-churning, or inferred from analogy |

## 3. Source types

| Type | Meaning | Examples |
|---|---|---|
| `primary` | Peer-reviewed research, official technical documentation, direct measurement | Camera/lens optics, anatomy references, model API docs |
| `vendor` | Claims by the model's own maker (marketing or docs) | Launch posts, capability pages, pricing pages |
| `practitioner` | Tested creator workflows with shown outputs | Documented prompt workflows, reproducible settings |
| `unverified` | Second-hand, undated, or source not actually read | Forum claims, aggregator summaries |

Vendor claims are recorded as vendor claims — never restated as established fact. Model-specific parameters/prices are re-verified monthly (update policy §5) and their tag's confidence drops to `low` when re-verification lapses.

## 4. Tested status

| Status | Meaning |
|---|---|
| `tested` | Exercised in a URI benchmark run with preserved outputs and scores (`benchmark-runs/`) |
| `partially-tested` | Present in a tested brief, but its individual effect was not isolated |
| `untested` | No URI benchmark evidence yet — however well-sourced externally |

Most URI principles are currently `untested` or `partially-tested`: four benchmark runs cannot isolate hundreds of principles. That is the honest state, and closing it is what the multi-model protocol (`benchmarks/multi-model-protocol.md`) is for.

## 5. Limitations field

Every tag states where the principle stops applying: the medium, model class, brief type or production style that inverts or voids it. A principle without stated limits is treated as unfinished (see the conflict rule, update policy §2).

## 6. Coverage and rollout

- Tags are applied module by module, starting with `core/` (the load-first layer). Coverage is reported honestly in the changelog — a count of tagged principles, never a percentage of "the skill" unless the denominator is defined.
- New principles added by update runs must include a tag at addition time (quality gate, update policy §3: "sourced" now means source type + confidence stated).
- Existing in-text flags (`unverified`, `vendor claim`, `second-hand` annotations added in earlier audits) remain valid and are the raw material for tags; they are not removed when a tag is added.

## 7. What this policy does not do

It does not certify outputs, guarantee realism, or convert practitioner advice into science. It makes the strength of every claim visible so an agent (or a human) can weight principles instead of treating all of them as equally proven.

## Evidence status definitions (added 2026-12-18)

- **Implemented** — exists in the repo/site; says nothing about quality.
- **Tested** — run at least once under recorded conditions (date, version, model, settings, reviewer, result, limitations).
- **Partially Tested** — some conditions covered, others not; the gap is stated.
- **Independently Reviewed** — evaluated by someone other than the creator. Creator testing is never independent validation.
- **Replicated** — an independent party reproduced the result from the published protocol.
- **Untested** — documented but not yet run.
- **Planned** — protocol/run sheet exists, not executed.
- **Blocked** — cannot proceed (access, cost approval, external dependency); reason stated.
- **Inconclusive** — run completed but evidence does not settle the claim (e.g. tie, n=1, unblinded).

Failures and negative results are preserved with the same record fields as successes. One successful sample is never a universal claim.
