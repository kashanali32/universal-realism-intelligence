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

---
[URI home](../README.md) · [Skill entry point](../SKILL.md)
