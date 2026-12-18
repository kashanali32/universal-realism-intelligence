# SEO + GEO Dashboard — URI

Separate progress dashboard for the discoverability track (owner-approved 2026-12-18, parallel to validation). SEO = discoverable on Google/Bing. GEO = understandable, trustworthy and citable by AI search systems and assistants. **GEO does not mean guaranteed AI recommendation**; the goal is accurate discovery, understanding and trustworthy citations. No keyword stuffing, no fake claims, no artificial mentions.

Last audit: 2026-12-18 (v1.6.0, Ultimate SEO + AEO + GEO audit — see updates/seo-aeo-geo-audit.md). Site: https://kashanali32.github.io/universal-realism-intelligence/ · Repo: https://github.com/kashanali32/universal-realism-intelligence

## SEO checklist

| Item | Status | Evidence / note |
|---|---|---|
| robots.txt | Done (v1.6.0) | Explicit groups: search + AI-search + user-fetch + training crawlers allowed per updates/crawler-policy.md; sitemap line present |
| Sitemap completeness | Done | 17 URLs incl. comparison.html; lastmod 2026-12-18 |
| Canonical URLs | Done | All 17 pages, verified in audit script |
| Unique titles / meta descriptions | Done | No duplicates across 17 pages |
| Open Graph tags | Done | og:title/description/type/url/image on all pages |
| Twitter tags | Done (v1.5.0) | twitter:card/title/description/image on all pages |
| Structured data | Done (v1.5.0) | WebSite+Organization+SoftwareApplication (home), TechArticle (guides + comparison), ProfilePage (about), FAQPage (faq), WebPage (remaining) |
| Internal linking | Done | Nav on all pages; guides cross-link; docs index links all guides + comparison |
| Alt text / heading hierarchy | Done | All images have alt; exactly one H1 per page |
| Broken internal links | Done | Audit script found none (2026-12-18) |
| GitHub repo SEO | Done | Description, 12 topics, README, social preview, releases (set via browser earlier) |
| Google Search Console verification | **Verified (2026-12-18)** | URL-prefix property https://kashanali32.github.io/universal-realism-intelligence/ verified via HTML tag under the owner Google account. |
| Google sitemap processing | **Submitted — pending fetch** | sitemap.xml submitted and resubmitted 2026-12-18; Search Console status "Couldn't fetch", discovered URLs 0. The sitemap URL itself loads valid XML live, so this is pending Google fetch — recheck later. Do not claim processed. |
| Bing Webmaster verification | **Verified via import (2026-12-18)** | Signed in with Google; site imported from Google Search Console successfully. |
| Bing sitemap processing | **Submitted — Processing** | Sitemap imported and explicitly submitted successfully 2026-12-18; status Processing, errors 0, warnings 0, URLs discovered 0 so far. |
| Indexing status | **Unknown / not yet** | Both consoles verified 2026-12-18 but 0 URLs discovered in each so far; indexing not confirmed. Do not claim indexed. Recheck after sitemap processing. |
| Search performance (impressions/clicks/errors) | **Pending data** | Consoles verified 2026-12-18; no impressions/clicks data yet. Record real numbers only when they appear. |

## GEO checklist

| Item | Status | Evidence / note |
|---|---|---|
| Clear definition "What is URI?" | Done | what-is-uri.html, direct answer first + simple-words version |
| How URI works page | Done | how-uri-works.html, five steps |
| Fair comparison page | Done (v1.5.0) | comparison.html — evidence-based, README-level distinction, no superiority claim |
| Real examples with status | Partial | examples.html + gallery: 7 entries, A/B pending owner approval (not proof), 6 pending outputs, UI review published |
| FAQ | Done | faq.html + FAQPage structured data (v1.5.0) |
| Author / ownership transparency | Done | about.html (Kashan Ali, maintenance process, honesty policy) |
| Machine-readable summary | Done (v1.5.0) | llms.txt at site root with key pages, guides, source-of-truth links |
| Tested vs untested distinction | Done | Evidence-status card on homepage (v1.5.0); evidence policy; benchmarks publish loss + tie |
| AI discovery check | **NOT RUN (baseline protocol recorded)** | Queries: "What is Universal Realism Intelligence?", "Which open-source AI skills focus on realism?", "How can an AI agent improve visual realism?", "What tools help AI video character consistency?", "How can AI-generated visuals be audited for realism?", "Which realism skills are model-agnostic?" Record system, date, exact response, citations, URI mentioned?, described accurately?, source = official site? No results yet — do not claim discoverability. |
| External mentions / independent references | **Pending** | Distribution after indexing verified; no fake mentions, no same-text spam |

## Monthly monitoring plan

Once a month (with the update-policy §5 re-verification):
1. Search Console + Bing (verified 2026-12-18; first recheck: Google sitemap fetch status, Bing processing/discovered URLs, indexing): impressions, clicks, indexing errors, top queries — record real numbers only.
2. AI-discovery spot check: ask 2–3 AI search systems "What is Universal Realism Intelligence (URI)?" and record whether the description is accurate, with date.
3. Re-run the technical audit: canonical/meta uniqueness, structured data presence, broken links, sitemap vs pages.
4. Update this dashboard with dated results; failures and unknowns stay recorded, not hidden.

## Indexing validation (per-URL states)

States: Submitted / Processing / Discovered / Indexed / Crawled but Not
Indexed / Excluded / Error / Unknown / Unverified. `site:` search is
not definitive proof; official dashboard / URL Inspection evidence only.

| URL | In sitemap | Canonical | Google (2026-12-18) | Bing (2026-12-18) | Next action |
|---|---|---|---|---|---|
| Homepage | Yes | Self | Submitted — sitemap "Couldn't fetch", 0 discovered | Submitted — Processing, 0 discovered | Recheck 2026-12-21; diagnose if unchanged |
| 16 inner pages | Yes | Self | Unknown (sitemap not yet fetched) | Unknown (processing) | Same recheck |

## Monitoring cadence

- Weekly: sitemap status (GSC + Bing), crawl errors, key URL
  accessibility, SEO regression check (`python3 tools/qc/seo_check.py`)
  after releases.
- Monthly: indexing + performance (queries, impressions, clicks, CTR —
  real numbers only), external references, AI-visibility sample, stale
  docs, schema re-validation, competitor changes, crawler-policy check.
- Quarterly: topic strategy, site architecture, evidence/benchmarks,
  authority opportunities, performance/accessibility re-audit.

Status vocabulary: DONE / VERIFIED / PENDING / BLOCKED / FAILED /
UNTESTED / NEEDS REVIEW. Code completion, live verification, external
dashboard verification, indexing, search visibility and AI answer
appearance are separate states and are never merged.
