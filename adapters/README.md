# Model Adapters — Core Stays Model-Agnostic

URI's core (`core/`, domain modules) describes real-world causes and never depends on one generator. Anything true of only one model — parameter names, prompt syntax quirks, reference limits, pricing, feature availability — belongs in an adapter here, dated and re-verified monthly (`updates/update-policy.md` §5).

## Rules

- An adapter may translate URI principles into a model's syntax; it may not redefine the principles.
- Every capability claim carries: model + version, date checked, source (official docs preferred), tested/untested status per `research/evidence-policy.md`.
- When a model retires or changes, annotate the adapter in place; never silently delete (policy §2).
- Per-model notes already inside domain modules (e.g. `creative-domains/video-generation.md` §7) remain valid; new model-specific material should land here and be linked from the module.

## Index

| Adapter | Model | Status |
|---|---|---|
| _none yet_ | — | Use `TEMPLATE.md` for the first adapter |
