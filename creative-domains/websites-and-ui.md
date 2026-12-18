# Websites and UI

Purpose: for digital design, realism means authentic design decisions — a site that looks art-directed for one specific business, not generated from the statistical average of every landing page.

Depends on: `../core/realism-principles.md` (constraint before generation), `../core/anti-ai-slop.md`, `../core/quality-control.md` (web checklist). Slides live in `slides-and-presentations.md`.

---

## 1. The process (non-negotiable order)

### Step 1 — Brief before build. Leave no gaps.

An unconstrained model fills every gap with the most probable pattern in its training data. Close the gaps in writing first:

```
SUBJECT      what it is, who it is for, what the visitor must do
CHARACTER    3 adjectives specific to THIS subject (not "modern, clean, sleek")
TRADITION    a real-world reference tradition (e.g. Swiss editorial print,
             broadsheet newspaper, industrial documentation, 1970s airline print)
PALETTE      3–5 actual HEX values, each with a source (product material,
             brand colour, a photograph) — not "blue-ish tones"
TYPE         a named type pairing appropriate to the niche
SIGNATURE    ONE detail that belongs to this site only
```

### Step 2 — Three art directions as text first

Before any code or layout, produce 3 distinct named directions, each specifying: mood · exact hexes for bg / surface / text / primary / accent / border · real typeface pairing · layout philosophy · 2–3 recognisable treatments. Pick one and pin it as a non-negotiable design-system block on every subsequent request.

Directions inherently far from the default: academic editorial (serif display, cream paper, rules instead of cards) · Swiss/International (visible grid, grotesk, one accent) · data-terminal (dark, mono tabular numerals, dense rows).

### Step 3 — Build from content outward

- Real content, or specific plausible content: real-sounding names, believable numbers, a real-feeling address. Never lorem ipsum, never marketing filler.
- Content decides layout: a menu wants columns + dotted leaders; a portfolio wants big images and little chrome; documentation wants a sidebar and dense text.
- Vary section structure deliberately: one long text section, one dense table, one grid-breaking image. Uniform rhythm is a tell.

### Step 4 — Motivated-move test for every flourish

> "Does this flourish communicate a state change or guide attention to a high-priority action? If no — cut it."

Unmotivated parallax, glowing orbs, glass blur and animated gradient borders are the UI equivalent of unmotivated camera moves.

### Step 5 — Audit against §2 before handover.

## 2. Tell → fix table (run as QC)

| Tell | Fix |
|---|---|
| Purple-to-blue gradient / gradient text / violet hero glow | One brand colour, used flat; gradients only where they carry real meaning (data, heat, depth) |
| Same radius + soft shadow on everything | Vary radius by element type; only raised things cast shadows |
| Glassmorphism + neon glow on dark | Hierarchy from contrast + spacing, not effects |
| Emoji / generic icons (✨🚀⚡ in coloured circles) | Show the product: screenshots, real UI, real photos |
| Everything centred | Left-align text; centre only short single items |
| Three identical feature cards (icon + 2-word title + vague sentence ×3) | Fewer, specific features, each with its own proof |
| Uniform section rhythm | Vary section size/layout for pace |
| One font, one weight | Real type scale with weight/size contrast; tabular numbers for data; a display face ≠ Inter-for-everything |
| Filler copy ("Unlock the power of…", "seamless", "Fast. Secure. Simple.") | Say what it does, for whom, with numbers |
| Vague social proof ("Trusted by 10,000+ teams", "Sarah K., CEO") | Real names/logos/quotes, or none |
| Abstract 3D blobs / stock imagery | The product itself |
| Monospace "eyebrow" furniture (`// SYSTEM STATUS: OPTIMAL`, `01 — CONFIGURATION MODULE`) | Delete when the heading already says it |
| Context leakage (UI explaining its own backend/prompt) | Delete — end users never see process |
| Pulsing badges / fake status decoration | Delete, or wire to a real state |

**Second-wave tells (late 2026 — yesterday's fixes are today's defaults):** cream + serif + terracotta everywhere, eyebrow labels on everything, 01/02/03 numbering, hairlines on every block, fade-in on every section. Art direction must come from the product and audience, not from the new trend template.

## 3. Tokens to pin in the brief (design-system block)

```
TYPEFACES   display: [name] · text: [name] · mono for data: [name or none]
TYPE SCALE  ratio [e.g. 1.25], body line length ~45–75 characters
SPACING     4/8-pt scale used VARIABLY — dense data areas vs airy hero
COLOUR      bg / surface / text / primary / accent / border = exact hexes
RADIUS      tokens by component (e.g. inputs 6px, cards 12px, pills full)
SHADOWS     three tokens only: none / flat / raised
```

Emulate a real published design system where one fits the platform — real systems beat invented per-page styling.

## 4. Per-type notes

| Type | Realism decisions |
|---|---|
| Business / corporate | Restraint is the signal: real photography of the actual work, named people, a real address and phone number, services described with specifics (areas served, prices or ranges, process steps). Kill: hero stock handshake, "solutions" filler |
| SaaS dashboards | Data density is realism: dense tables, tabular numerals, real-feeling datasets with plausible messiness (long names, edge-case values, empty states), sparing accent colour, status shown with text + colour, never colour alone. Kill: three stat tiles and a gradient chart of nothing |
| E-commerce | Product photography per `image-generation.md`; prices, variants, stock states and delivery terms stated concretely; reviews with specific, imperfect, dated text. Kill: identical card grids with lorem descriptions, fake countdown urgency |
| Editorial / magazine | The grid IS the design: strong display type, rules and folios, image-led pacing, bylines and dates on everything. Kill: card-ified articles, centred headlines over stock photos |
| Portfolio | Big images, little chrome; project pages with role, year, constraints and outcomes — process evidence over adjectives. Kill: "passionate creative" filler, uniform mockup tiles |
| Mobile apps | Platform-native patterns (iOS/Android conventions) over invented gestures; real content lengths stress-tested (long names, empty states, error states); touch targets and type sizes per platform guidelines. Kill: web landing page shrunk to phone width |
| Landing pages | One page, one job: a specific offer, specific proof, one primary action. Structure follows the argument, not a template. Kill: feature-card trio, vague social proof band, gradient hero with blob |

## 5. Copy rules (apply everywhere)

- Every claim names a number, a name, or a mechanism — or it is deleted.
- Search the final copy for filler words and rewrite every hit: `seamless, unlock, elevate, delve, cutting-edge, revolutionise`.
- Testimonials, logos and statistics must be real and supplied, or absent. Never invent social proof.
- Microcopy (buttons, errors, empty states) written for the situation, not boilerplate: "No invoices yet — your first one takes about a minute" beats "Nothing here".

## 6. Pre-ship check

Run the web checklist in `../core/quality-control.md`: §2 table literally, filler-word search, every number sourced, no invented testimonials/logos, tokens from §3 applied consistently across every page/state.

## 7. 2026-12-18 additions — browser-based UI audit

*Source: competitor landscape review 2026-12-18. Design rules are necessary; rendered evidence decides. Audit the built page in a real browser, not the mock.*

- **Screenshot review:** capture the live page (full-page and viewport) and review the captures against §2 tell→fix table. Review screenshots, not intentions: spacing, hierarchy and contrast are judged as rendered.
- **Responsive viewport checks:** inspect at minimum 360 / 768 / 1024 / 1440 px widths. No horizontal scroll, no orphaned headings, tap targets ≥ 44 px, type scale holds without overlap.
- **Real asset & icon verification:** every photo, logo and icon is real and attributable; no invented brand marks, no emoji-as-icon, no stock-photo people presented as customers/team.
- **Content & functionality preservation (redesigns):** inventory existing real content, links, forms and data before redesign; the new design must preserve all of it or explicitly log removals with reasons. Prettier but emptier is a regression.
- **Fresh-context reviewer:** someone/agent who did not build it runs `core/independent-reviewer.md` on the screenshots; Floor-tier items (accessibility, fake data) block shipping (`core/quality-control.md` §13).

### Before/after redesign report template
```markdown
# Redesign Report — <site/page>
- Date / URI version / reviewer:
- Before screenshots (viewports): <files>  After screenshots: <files>
- Preserved: <content, links, forms, data — verified list>
- Removed/changed with reasons: <list or none>
- Floor findings: / Reflex findings (exceptions documented): / Finish notes:
- Verdict: ship / fix-and-recheck
```
