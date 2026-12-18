# Keyword Search Audit — 2026-12-18

Method: 12 target queries run through web search on 2026-12-18; top results inspected. This is a search-tool snapshot, not a Google rank tracker: positions are approximate ("in top results shown" vs "absent"), and personalisation/location can change real Google results. No search-volume or difficulty figures are claimed.

**Headline finding: URI (repo or site) appears in the top results for none of the 12 queries yet** — including its own exact name. The site is one day old, sitemap processing is unconfirmed (Google "Couldn't fetch", Bing "Processing" on 2026-12-18), and the repo has no external backlinks yet. This is expected at this stage, not a content-quality verdict.

## Results by query

| Query | URI present? | Who ranks top | Why they rank (evidence from results) |
|---|---|---|---|
| Universal Realism Intelligence | No | arXiv/PhilPapers paper "Realist and Pluralist Conceptions of Intelligence" | Exact-ish phrase match on an established academic domain with many citations/backlinks; URI pages not yet indexed |
| what is Universal Realism Intelligence | No | Same arXiv paper | Same as above; no indexed URI page to match the question |
| AI realism skill | No | SkillMD listing (aiverse-filmmakers/ai-realism), Spiral skill page, Skillget listing (beatra-ai) | Skill directories with exact-match titles, install commands, FAQ Q&A blocks, fresh crawls |
| AI image realism skill | No | Spiral "Create Realistic Images", Skillget + SkillMD beatra-ai listings | Exact-match skill names in directory titles; Q&A content; active repos |
| AI video realism framework | No | Long-form guides (aicheatbook, jonigutierrez book pages, domer.io) | Deep single-topic guide content, exact phrase in headings, established domains |
| photorealism agent skill | No | Spiral, ottermind "Photoreal Stills", SkillMD photorealism, LobeHub marketplace | Directory/marketplace listings with exact-match names and install routes |
| anti AI slop skill | No | flaviocopes comparison article, SkillSlap anti-ai-slop, ssdnodes write-up, roundup article | Comparison/roundup content and exact-match skill names; intent is mostly writing/code slop, not visual |
| AI visual quality control | No | Industrial visual-inspection vendors (plccode, bytemotion, neurotrack, meshnex) | Query intent is manufacturing inspection; URI does not match this intent and should not chase it |
| character consistency AI video skill | No | SkillMD character-consistency skills, DN Studio guide, PromptVideo method page | Exact-match skill names + practical method guides with named workflows |
| claude skill realism | No | realistic-style (Blender) listings, beatra-ai, film-look-fixer | Directory listings with install counts/stars shown, Claude-specific phrasing |
| human realism AI generated images | No | PMC research article, imagine.art model test, ryla.ai guide | Research authority + tested-comparison content with named models |
| which open source AI skills focus on realism | No | procedural-realism SKILL.md (raw GitHub), TypingMind listing, SkillMD, Skillget | Directories and raw SKILL.md files with realism in the name/description |

## Ranking factors observed (adopt)

1. **Skill directories dominate skill-intent queries** (SkillMD, Skillget, Spiral, LobeHub, MCPInstall, TypingMind). Being listed there is the single biggest missing channel — URI is on none of them.
2. **Exact-match names/titles**: winning pages put the query phrase in the skill name or title ("AI Image Realism", "Character Consistency", "Photorealism").
3. **Install command up front**: `npx skills add owner/repo` appears in nearly every ranking skill page.
4. **FAQ Q&A blocks** ("How do I install X?", "What does X do?") match question intent and feed answer engines.
5. **Freshness signals**: recently crawled/updated pages and active repos.
6. **Tested-comparison content** wins informational queries (model tests, method guides with named steps).
7. **Established domains/backlinks** win name queries until URI's own pages are indexed and linked.

## Avoid

- Chasing "AI visual quality control" (manufacturing intent mismatch).
- Keyword stuffing exact phrases where untruthful; copying competitor text/workflows.
- Fake stars, installs, reviews or directory spam.
- Claiming rankings/indexing before dashboards confirm them.

## Implemented in v1.6.2

- FAQ: added grounded answers for character consistency, anti-AI-slop scope, visual quality control, and open-source realism skills; FAQPage schema regenerated from visible content (16 questions).
- Exact-phrase sections: "Open-source AI skills that focus on realism" (comparison page), "Character consistency in AI video" (AI video guide).
- Skills CLI install route listed in README/installation, honestly marked untested.

## Rank-up plan (next, in order)

1. **Indexing first**: confirm Google/Bing sitemap processing (recheck 2026-12-21); name queries should resolve once pages are indexed.
2. **Directory listings**: submit URI to skill directories (SkillMD, Skillget, LobeHub, skills.sh-type registries) — owner-approved submissions only, one accurate listing each.
3. **Backlinks via distribution**: Reddit/LinkedIn/X launch posts, awesome-list PRs where genuinely on-topic.
4. **Tested content**: publish the controlled validation runs when executed — tested comparisons are what informational queries reward.
5. **Monthly re-audit**: rerun these 12 queries, record position changes honestly in the SEO/GEO dashboard.
