# Security Policy

URI is a knowledge-based agent skill: plain Markdown, no executable code, no
dependencies, no network calls, no data collection. The only automation in this
repository is a read-only GitHub Actions validation workflow
(`.github/workflows/validate.yml`) that checks links, skill metadata and
version consistency.

## Reporting a problem

If you find content in this repository that is factually wrong in a way that
could cause harm, or a broken/misleading instruction, please open a GitHub
issue with the file path and the correction, ideally with a source. Per
`updates/update-policy.md`, corrections are recorded openly in the changelog,
never silently erased.

## Scope note

URI improves realism as a quality goal. It must not be used to evade AI-content
detectors or provenance systems, and synthetic media should be labelled where
platforms or law require it (see the honesty rule in `SKILL.md`).
