# SEO + GEO Dashboard — URI

Separate progress dashboard for the discoverability track (owner-approved 2026-12-18, parallel to validation). SEO = discoverable on Google/Bing. GEO = understandable, trustworthy and citable by AI search systems and assistants. **GEO does not mean guaranteed AI recommendation**; the goal is accurate discovery, understanding and trustworthy citations. No keyword stuffing, no fake claims, no artificial mentions.

Last audit: 2026-12-18 (v1.5.0). Site: https://kashanali32.github.io/universal-realism-intelligence/ · Repo: https://github.com/kashanali32/universal-realism-intelligence

## SEO checklist

| Item | Status | Evidence / note |
|---|---|---|
| robots.txt | Done | Allow all + explicit OAI-SearchBot allow; sitemap line present |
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
| Google Search Console verification | **Pending — owner login** | Property added, HTML meta tag live in homepage head; Verify click + sitemap submission not yet confirmed. Do not claim verified. |
| Bing Webmaster verification | **Pending — owner login** | Sign-in card shown to owner; site add/import + verification + sitemap submission await his Google sign-in. Do not claim verified. |
| Indexing status | **Unknown** | Cannot be known until Search Console/Bing verification completes; no indexing claim made. |
| Search performance (impressions/clicks/errors) | **Blocked** | Needs verified Search Console / Bing access. |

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
| AI discovery check | **Pending** | Periodically ask AI search systems to describe URI and record accuracy; first check not yet run — do not claim discoverability. |
| External mentions / independent references | **Pending** | Distribution after indexing verified; no fake mentions, no same-text spam |

## Monthly monitoring plan

Once a month (with the update-policy §5 re-verification):
1. Search Console + Bing (once verified): impressions, clicks, indexing errors, top queries — record real numbers only.
2. AI-discovery spot check: ask 2–3 AI search systems "What is Universal Realism Intelligence (URI)?" and record whether the description is accurate, with date.
3. Re-run the technical audit: canonical/meta uniqueness, structured data presence, broken links, sitemap vs pages.
4. Update this dashboard with dated results; failures and unknowns stay recorded, not hidden.
