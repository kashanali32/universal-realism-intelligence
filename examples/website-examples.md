# Website Examples — URI Worked Brief Examples

Purpose: worked examples showing the URI web method — constraint before generation — for a SaaS landing page and a local business site: naive request vs the URI brief that replaces it.

> These are **brief examples**, written to teach the method. They are not claimed build results: no finished sites are presented or scored here. For how real runs get tested and recorded, see `research/validation.md`.

The method behind both examples (from the web module): **brief before building** (subject, character, reference tradition, exact hex palette with a source, type pairing, one signature detail) → **three art directions as text, pick one, pin it** → **content outward** (real content decides layout) → **motivated-move test** for every flourish → **audit against the tell→fix table**.

---

## Example A — SaaS landing page (project-management tool)

### ❌ Naive request
```
Make a modern, stunning landing page for my project management SaaS. Hero section,
features, testimonials, pricing. Make it pop.
```
What the model does with this: it fills every gap with the statistical average — purple-to-blue gradient hero, glassmorphic cards, three identical feature cards with emoji icons, "Unlock the power of seamless collaboration," "Trusted by 10,000+ teams," a fake "Sarah K., CEO" testimonial. Every tell in the catalogue, in one page.

### ✅ URI brief

**Subject:** A project-management tool for small architecture studios (5–25 people) whose specific pain is drawing revisions and client approvals getting lost in email. The visitor must understand that in 10 seconds and find the pricing.

**Character (3 adjectives specific to this subject):** precise, unhurried, paper-serious.

**Reference tradition:** Swiss/International editorial design crossed with architectural drawing conventions — visible grid, grotesk type, numbered drawings, revision marks.

**Palette (exact hex, with source — sampled from architectural blueprint and tracing-paper tones):**
- Background: `#FAFAF7` (warm paper white)
- Surface: `#FFFFFF`
- Text: `#1A1D21`
- Primary (used flat, never as a gradient): `#1D4ED8`-free zone — instead blueprint blue `#274690`
- Accent (revision-mark red, used sparingly): `#C0392B`
- Border/hairline: `#D8D5CC`

**Type pairing:** Display + text: a grotesk (e.g. "Archivo" / system grotesk) in two weights only (500/700); data and plan numbers in a mono with tabular numerals. Body line length 45–70 characters.

**Signature detail (belongs to this site only):** every section is numbered like a drawing sheet (A-101, A-102…) with a small revision triangle (△1, △2) marking what changed in the product — the site's furniture IS the product's world.

**Layout philosophy:** left-aligned text throughout; centre nothing except the final short CTA line. Section rhythm deliberately uneven: one long text section (the email-chaos problem, told as a short narrative), one dense comparison table (email vs the tool, real rows), one grid-breaking full-width product screenshot. The product itself is the imagery — real UI screenshots, no abstract 3D blobs, no stock photos.

**Content rules:**
- Real or specifically plausible content only: named features with numbers ("approvals tracked per drawing revision," "comments pinned to coordinates on the plan"), believable studio names for testimonials with full names + studio + city — or no testimonials at all. Never "Trusted by 10,000+."
- Banned copy: "unlock," "seamless," "supercharge," "revolutionise," "Fast. Secure. Simple." Every claim says what it does, for whom, with a number.
- One brand colour used flat. Gradients only where they carry meaning (none needed here — so none).

**Tokens:** radius varies by element (2px inputs, 6px cards, 0px tables); shadows only on the one raised element (sticky nav on scroll); spacing on a 4/8 scale used variably — dense table, airy hero.

### Tell-avoidance notes
- Purple-blue gradient / violet glow → flat blueprint blue, one colour, no glow anywhere.
- Three identical feature cards → features presented as an annotated drawing list, each with its own proof (a number or a screenshot crop).
- Emoji icons in coloured circles → no icons; sheet numbers and revision triangles do the wayfinding.
- Everything centred → left-aligned editorial grid; asymmetry is the design.
- Vague social proof → two named studios with cities, or none.
- Fade-in on every section / animated gradient borders → motivated-move test: no flourish survives unless it communicates a state change. (The revision triangle appearing on the "what's new" entry passes; parallax does not.)

---

## Example B — Local business site (family bakery)

### ❌ Naive request
```
Create a beautiful website for my bakery with a hero image, menu, about us and contact page. Warm and inviting.
```
What the model does with this: cream background + italic serif flourishes + terracotta (the late-2026 second-wave default), eyebrow labels on every section, a stock croissant photo, lorem-flavoured copy about "passion for baking," and a menu as three identical cards with prices invented roundly.

### ✅ URI brief

**Subject:** A family bakery, third generation, one shop, famous locally for two specific things (a cardamom bun and a seeded loaf). The visitor must be able to: see today's bakes, find opening hours, and get directions. Ordering is by phone — the site must make the number impossible to miss.

**Character:** plain-spoken, early-morning, flour-on-the-apron.

**Reference tradition:** A printed bakery price list / market-stall signage — big honest type, ruled lines, prices with dotted leaders, nothing decorative that isn't information.

**Palette (exact hex, with source — sampled from the shop's actual paper bags and painted sign):**
- Background: `#FFFDF8` (bag paper)
- Surface: `#FFFFFF`
- Text: `#2B2118` (dark cocoa brown)
- Primary (the sign's painted green, used flat): `#2F5233`
- Accent (used for prices and the phone number only): `#A63D2A` (brick red)
- Border/hairline: `#E3DCCB`

**Type pairing:** A sturdy slab or old-style serif for headings ("Zilla Slab" class) + a plain grotesk for body and prices with tabular numerals. Two families maximum; no italic serif flourishes as decoration.

**Signature detail:** the menu is set exactly like the shop's chalkboard — item, dotted leader, price — and carries a handwritten-style "today" line at the top ("Out of the oven at 7:40 — cardamom buns, seeded loaves, yesterday's bread half price after 5"). One detail, unmistakably this shop.

**Layout philosophy:** content decides layout — a menu wants columns and dotted leaders, not cards. Page order follows the visitor's real questions: today's bakes + hours (top, immediately visible), menu, the short family story (one text column, one real photo of the shopfront — not stock), find us (address, phone in the accent colour, a plain list of bus routes). No hero image carousel; one good photo of the actual shop.

**Content rules:**
- Real content only: actual menu items and prices supplied by the owner; actual hours including the closed day; the family story in facts (founded year, street, who bakes now) — no "passion for the art of baking since forever."
- If a fact isn't supplied, the brief leaves a marked placeholder — the model must never invent prices, hours, awards or reviews.
- Photos: the shop's own photos, however imperfect, beat stock. A slightly crooked real photo of the counter outperforms a perfect stock croissant, because visitors will compare the site to the shop.

### Tell-avoidance notes
- Cream + serif + terracotta trend template → palette sourced from the shop's own bags and sign; the resemblance to the trend is avoided by the green primary and the price-list layout logic.
- Eyebrow labels everywhere (`OUR STORY`, `VISIT US`) → plain headings that say the thing; whitespace separates sections.
- Menu as three identical cards → dotted-leader price list, the layout the content actually wants.
- Invented round prices / fake reviews → supplied facts or marked placeholders; reviews omitted entirely unless real ones are provided.
- Stock imagery → the shop's own photography, deliberately.
