# Validation Run Sheets — NOT RUN (pending owner cost approval)

No generation has been run for these. Credits are reserved until the owner approves cost explicitly.

## Run sheet 1 — Character Identity Lock (video)

- **Status:** NOT RUN — pending owner approval
- **Protocol:** `creative-domains/video-generation.md` §24 + `core/independent-reviewer.md` animation gates
- **Brief:** Same character (32-year-old man, light blue checkered shirt) in 3 shots: (1) sitting at chai stall holding glass, (2) standing, paying at counter, (3) walking away from stall, street behind. 5s each, 16:9.
- **Arms:** A = text prompt only per shot. B = character sheet reference + identity lock assets + re-anchor per shot.
- **Settings to record:** model + version, seed if available, aspect, duration, references attached, exact prompts (saved verbatim in run folder).
- **Scoring:** identity consistency per frame pair, hands/contact gates, temporal continuity checklist; ≥2 blind raters; publish failures.
- **Cost estimate fields:** clips needed: 6 (3 shots × 2 arms) minimum, budget 3 takes/shot per take-budget rule = up to 18 clips. Owner to approve model + clip budget before any generation. Estimated credit cost: TO BE FILLED at approval time from current model pricing — not guessed here.

## Run sheet 2 — Multi-model blind comparison (image)

- **Status:** NOT RUN — pending owner approval
- **Protocol:** `benchmarks/multi-model-protocol.md`
- **Brief:** chai-stall scene, identical base prompt both arms (A base only, B base + URI direction), ≥3 runs per arm per model, ≥2 image models, shuffled blind scoring by ≥2 raters on 12 dimensions.
- **Settings to record:** model + version, size/aspect, seed, exact prompts, date, URI version.
- **Acceptance:** quality-control acceptance gates (no dimension <50, net win ≥ baseline, replication ≥3). Losses published with same prominence.
- **Cost estimate fields:** images needed: 3 runs × 2 arms × 2 models = 12 minimum. Owner to approve models + image budget. Estimated credit cost: TO BE FILLED at approval time — not guessed here.
