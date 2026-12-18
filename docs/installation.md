# Installing URI

URI is plain Markdown — no plugins, API keys or fine-tuning. Universal method (verified): `git clone https://github.com/kashanali32/universal-realism-intelligence.git`, then point your agent at `SKILL.md`.

## Per environment

- **Claude Code:** clone the repo into your skills directory as `~/.claude/skills/universal-realism-intelligence/` so `SKILL.md` (with its `name`/`description` frontmatter) is discovered as a skill. *(Standard Agent Skills layout; not yet independently tested by the maintainer — reports welcome.)*
- **OpenAI Codex:** clone into `~/.codex/skills/universal-realism-intelligence/`. *(Agent Skills layout; untested by maintainer.)*
- **Cursor:** clone the repo into your project and reference `SKILL.md` from your Cursor rules, or paste the relevant modules into a rule file. *(Untested by maintainer.)*
- **Gemini CLI:** clone the repo and reference `SKILL.md` from your `GEMINI.md` context file. *(Untested by maintainer.)*
- **OpenCode:** clone into `.opencode/skill/universal-realism-intelligence/` in your project. *(Untested by maintainer.)*
- **Any other agent / chat model:** upload or paste `SKILL.md` plus the modules for your task, or give the agent this repository URL and ask it to load `SKILL.md` first.

Honesty note: only the universal clone-and-load method is verified end-to-end by the maintainer today; per-environment paths follow each tool's documented skills/context layout and are marked untested until confirmed.

## Compatibility matrix

Honest status: a platform is marked **Tested** only after the maintainer has run URI there end-to-end. Everything else is **Pending** — the path follows the tool's documented layout, but nobody has confirmed it yet. Reports welcome via issues.

| Platform | Install path | Status |
|---|---|---|
| Generic agent / chat model (clone-and-load `SKILL.md`) | `git clone`, point agent at `SKILL.md` | ✅ Tested |
| Claude Code | `~/.claude/skills/universal-realism-intelligence/` | ⏳ Pending |
| OpenAI Codex | `~/.codex/skills/universal-realism-intelligence/` | ⏳ Pending |
| Cursor | Repo in project + rules reference | ⏳ Pending |
| Gemini CLI | Repo + `GEMINI.md` reference | ⏳ Pending |
| OpenCode | `.opencode/skill/universal-realism-intelligence/` | ⏳ Pending |

---
[URI home](../README.md) · [Skill entry point](../SKILL.md)


## Skills CLI

`npx skills add kashanali32/universal-realism-intelligence` — listed for convenience, **untested** until confirmed on a clean machine; the verified route remains clone-and-load.
