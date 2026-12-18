# URI — Frequently Asked Questions

## What is URI?
URI (Universal Realism Intelligence) is a free, open-source **skill** for AI agents: a modular set of Markdown instructions that teaches an AI how the real world actually looks, moves, lights and wears, so its images, videos, websites, UI, slides and animations stop looking AI-generated. Tagline: *Real-world visual intelligence for AI agents — updated daily.*

## How does URI work?
You give your agent [`SKILL.md`](../SKILL.md). It loads the core principles first, runs a 10-question Realism Decision Engine (camera, light, body, place, moment), then loads only the modules your task needs — human realism, environments, cinematography, materials, or a creative domain. Output is scored 0–100 against fail gates and fixed before delivery.

## Does URI work with any AI model?
URI is plain Markdown, so it works with any agent or model that can read instructions: Claude, Codex, Cursor, Gemini, OpenCode, and chat models. For image/video generators (Midjourney, FLUX, Kling, Seedance, Runway and similar), the agent uses URI to write production prompts for that generator. Compatibility status per platform is tracked honestly in [installation.md](installation.md) — only tested paths are marked Tested.

## Does URI generate images or videos itself?
No. URI contains no model and generates nothing on its own. It is knowledge your agent applies while *it* generates, prompts, designs or reviews. Think teacher book, not camera.

## Can URI improve my existing prompts?
Yes. Paste an existing prompt and ask the agent to run it through URI: it will find the missing causes (one light source, camera/lens behaviour, skin and gaze behaviour, environment wear, motion budget), rewrite with specific physical detail instead of buzzwords like "photorealistic, 8K", and score the result.

## Is URI free and open source?
Yes — MIT license, free to use, copy and modify. See [`LICENSE`](../LICENSE).

## How is URI different from prompt engineering?
Prompt engineering is usually a bag of tricks for one model ("add these magic words"). URI encodes the *causes* of realism that hold across models — how skin, eyes, light, cameras, materials and rooms actually behave — plus scored quality control and a daily research update process. See [URI vs traditional prompting](uri-vs-prompting.md).

## How often is URI updated?
Daily, by a scheduled research pass that follows [`updates/update-policy.md`](../updates/update-policy.md): every addition must be specific, actionable, sourced and non-duplicative. The skill itself does not update itself — a document cannot browse; the automation (or any contributor following the policy) does the updating.

## Does URI guarantee realistic output or detector evasion?
No. URI improves the odds and gives you a scoring system to catch failures; no honest tool can guarantee a result from a probabilistic generator. URI is a quality project — it does not help remove watermarks/provenance or defeat AI detectors.

## Where is the proof?
Published benchmark scorecards, including a loss and a tie, are in [`benchmark-runs/`](../benchmark-runs/) and summarised in [benchmarks.md](benchmarks.md). There is no general superiority claim; replication and blind review are still open gates.

---
[URI home](../README.md) · [Installation](installation.md) · [What is URI?](what-is-uri.md)
