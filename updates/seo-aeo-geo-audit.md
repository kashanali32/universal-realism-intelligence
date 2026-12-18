# SEO + AEO + GEO Audit — URI (2026-12-18, v1.6.0)

Full audit against the Ultimate SEO + AEO + GEO master prompt (§§5–15).
Method: inspected repo + all 17 site pages programmatically
(`tools/qc/seo_check.py`), read homepage/FAQ/guides, checked entity
consistency across homepage, README, llms.txt, schema, comparison, FAQ.
Existing correct work was preserved; only gaps were implemented.
No search volume, ranking, or citation outcome is claimed anywhere here.

## Already correct (verified, not rebuilt)

- Crawlability: static HTML, content in initial HTML, no JS dependency,
  crawlable nav + internal links, robots.txt + sitemap accessible.
- Indexability: no noindex, no canonical conflicts, HTTPS canonicals on
  all 17 pages pointing at themselves, no orphan pages (sitemap set ==
  page set), no duplicate titles/descriptions.
- Sitemap: valid XML, 17 canonical URLs, real lastmod dates.
- On-page: unique title/description per page, one H1, heading hierarchy,
  OG + Twitter tags, alt text on all images, lang + viewport present.
- Schema: WebSite + Organization + SoftwareApplication (home),
  TechArticle (7 guides + comparison), ProfilePage (about), FAQPage
  (faq, matches visible Q&A), WebPage (remaining). All JSON-LD parses.
  No fake ratings/reviews/prices/awards.
- AEO: guides open with a direct answer, then steps, example, failure
  modes ("What can go wrong"), "Sources and limitations", related guides.
- GEO: llms.txt with honesty notes; comparison page fair and
  evidence-based; tested-vs-untested card on homepage; about/ownership.
- GitHub: description, 12 topics, social preview, releases (browser-set).
- Search Console verified + sitemap submitted; Bing verified via import
  + sitemap submitted (2026-12-18; processing/indexing unconfirmed).

## Partially correct → fixed in v1.6.0

- BreadcrumbList schema was missing → added to all 16 inner pages.
- FAQ lacked guarantee / model-agnostic / prompt-library / install /
  limitations questions → 5 grounded answers added (12 total), FAQPage
  schema regenerated from visible content.
- modules.html still said "28 modules" (site/README say 31) → fixed
  in description, OG, Twitter and schema (entity consistency).
- llms.txt had no version/limitations block → added (v1.6.0, MIT,
  maintainer, honest limitations).
- robots.txt named only OAI-SearchBot → explicit search/AI-search and
  training crawler groups per `updates/crawler-policy.md`.
- Images had no width/height (CLS risk) → dimensions added.
- Primary button white-on-#00a88f contrast ≈2.9:1 (fails WCAG AA) →
  background darkened to #00705e (≈5.9:1); focus-visible outline and
  prefers-reduced-motion rules added.
- No repeatable validation → `tools/qc/seo_check.py` added and run:
  `Pages checked: 17 | sitemap URLs: 17 / RESULT: PASS` (2026-12-18).

## Missing (recorded, not faked)

- AI visibility baseline: protocol recorded in the dashboard, NOT RUN.
- External mentions / independent references: pending distribution.
- Search performance data: consoles verified 2026-12-18, no data yet.
- Keyword volume/difficulty data: none available; topic map records
  intent coverage only (`research/keyword-topic-map.md`).

## Incorrect / duplicate

- Incorrect: the stale "28 modules" text above (fixed). Nothing else
  found incorrect; no duplicate pages or duplicate metadata.

## Unverified / blocked by external access

- Google sitemap processing: "Couldn't fetch", 0 discovered (recheck
  scheduled 2026-12-21; diagnose fetchability/robots if it persists).
- Bing sitemap: Processing, 0 discovered. Indexing: unknown/not yet.
- Rich-result eligibility (FAQ etc.) depends on search-engine policy;
  schema validity is verified locally, display is not promised.

## Not applicable

- Sitemap index (17 URLs — unnecessary), hreflang (single language),
  pagination/parameter handling (static site, none), paid/AMP formats.

## Page-by-page metadata (2026-12-18, after v1.6.0)

| Page | Title | Meta description | Schema |
|---|---|---|---|
| about.html | About URI and Maintainer Kashan Ali | 170 chars | ProfilePage, BreadcrumbList |
| ai-image-realism.html | How to Make AI Images Look Realistic — URI Guide | 159 chars | TechArticle, BreadcrumbList |
| ai-video-realism.html | How to Make AI Videos Look Realistic — URI Guide | 154 chars | TechArticle, BreadcrumbList |
| benchmarks.html | Benchmarks — Universal Realism Intelligence (URI) | 152 chars | WebPage, BreadcrumbList |
| changelog.html | Changelog — Universal Realism Intelligence (URI) | 138 chars | WebPage, BreadcrumbList |
| comparison.html | URI Compared With Other Realism Frameworks — Universal Realism Intelligence | 214 chars | TechArticle, BreadcrumbList |
| docs.html | Documentation — Universal Realism Intelligence (URI) | 154 chars | WebPage, BreadcrumbList |
| examples.html | Examples — Universal Realism Intelligence (URI) | 162 chars | WebPage, BreadcrumbList |
| faq.html | FAQ — Universal Realism Intelligence (URI) | 159 chars | WebPage, FAQPage, BreadcrumbList |
| how-uri-works.html | How URI Works — Realism Decision Engine and Scored QC | 159 chars | TechArticle, BreadcrumbList |
| human-realism.html | Human Realism — Why AI Faces Look Fake and How URI Fixes Them | 161 chars | TechArticle, BreadcrumbList |
| index.html | AI Realism Skill for Photorealistic Images & Realistic Videos — Universal Realism Intelligence (URI) | 178 chars | WebSite, Organization, SoftwareApplication |
| installation.html | Installation — Universal Realism Intelligence (URI) | 166 chars | WebPage, BreadcrumbList |
| modules.html | Modules — Universal Realism Intelligence (URI) | 147 chars | WebPage, BreadcrumbList |
| uri-vs-prompting.html | URI vs Prompt Engineering — Causes, Not Adjectives | 170 chars | TechArticle, BreadcrumbList |
| website-ui-realism.html | Realistic AI Website and UI Design — URI Guide | 176 chars | TechArticle, BreadcrumbList |
| what-is-uri.html | What Is Universal Realism Intelligence (URI)? — AI Realism Skill | 161 chars | TechArticle, BreadcrumbList |

Re-run `python3 tools/qc/seo_check.py` after any site change; monthly
re-audit per `updates/seo-geo-dashboard.md`.

## Performance measurements (2026-12-18, local files — not Lighthouse)

- Total site HTML+CSS: ~113 KB across 17 pages + stylesheet; no
  JavaScript, no webfont download (Inter named, system fallback used).
- Social preview: 1280x640 (correct OG size). Logo: 1600x1600 PNG
  served from raw GitHub for 44px/150px display slots — oversized;
  a resized same-origin copy is queued (binary upload step), honestly
  not done yet. Width/height attributes now prevent layout shift.
- No Lighthouse/PageSpeed score is claimed; none was run.
