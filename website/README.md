# URI documentation website

**Canonical copy: `../docs/`** — GitHub Pages branch deployment only serves the
repository root or `/docs`, so the live site files (HTML, `style.css`,
`sitemap.xml`, `robots.txt`, `.nojekyll`) live in `docs/` alongside the
Markdown guides (`docs/*.md`, unchanged). Edit the site in `docs/`; this
`website/` folder is a frozen mirror kept for history — do not edit it, to
avoid drift.

Publish (maintainer, one-time): repo Settings → Pages → Build and deployment →
Deploy from a branch → `main` + `/docs` → Save. Site URL:
https://kashanali32.github.io/universal-realism-intelligence/

`.nojekyll` in `docs/` serves the HTML as-is (no Jekyll processing); the
Markdown guides remain readable on GitHub itself. Update version strings in
the `docs/*.html` footers when VERSION changes.
