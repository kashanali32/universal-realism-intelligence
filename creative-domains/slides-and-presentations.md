# Slides and Presentations

Purpose: decks that read as argued by a person for a specific audience — every slide making one point in the speaker's voice — instead of template output with label titles and equal bullets.

Depends on: `../core/realism-principles.md`, `../core/anti-ai-slop.md`, `../core/quality-control.md`. Visual-system discipline (palette, type, tokens) is shared with `websites-and-ui.md`.

---

## 1. Action titles — the single biggest fix

Every title is a **full sentence stating the slide's point**, in the speaker's voice:

- ✅ "Churn is driven by onboarding drop-off in week 1, not price"
- ❌ "Key Challenges" · "Market Overview" · "Our Solution"

Generic label titles + no argument is the primary AI-deck tell; the second is the same layout, font and default palette on every slide. If the titles alone, read in sequence, do not tell the story, the deck is not finished.

## 2. One idea per slide; layout chosen FROM content

| Content | Layout |
|---|---|
| One number that matters | Big-number slide |
| Two options | Comparison |
| A process | Steps / flow |
| A trend | Single chart |
| A claim + evidence | Claim title, evidence body, source line |

- Delete 3–5-equal-bullets-everywhere and icon-beside-every-bullet.
- The speaker is the content; slides are support. Type ≥ ~28 pt for conference rooms.
- Vary pacing deliberately: hold slides (one image/number, presenter talks), build slides (argument accumulates), payoff slides (the reveal). Uniform pacing reads generated.

## 3. Data integrity (non-negotiable)

- Supply the actual data. Never let the tool source its own numbers.
- Native **editable** charts — never images of charts.
- One claim per data slide, with a **source line under the chart**.
- A human pass checks every number before the deck ships: AI tools invent claims the data does not support. An unsourced or invented figure is a defect, not a detail.

## 4. Reusable blocklist (save as a standing project instruction)

```
Titles/headers/body follow one consistent type treatment — no italic serif
flourishes. No eyebrow labels or accent bars; use whitespace to separate
sections. One background colour and at most two accent colours. No
dashboard-style stat tiles — every data slide makes a single point, with
real data in an editable chart.
```

## 5. Generate INTO an existing template

The strongest fix of all: codify the existing template — fonts, colours, logo placement, layout set — and generate into it. Slop comes from designing from scratch every time. If no template exists, build one from the brief (one background colour, ≤2 accents, one type treatment, a fixed layout set) and lock it before generating content slides.

## 6. Contrast and legibility minimums

- Text on plain backgrounds. Body text contrast ≥ 4.5:1; large text ≥ 3:1.
- Light text on gradients or photographs is a professional-deck tell as well as an accessibility failure — if an image must sit behind text, use a solid scrim block, not hope.

## 7. Per-type notes

| Type | Rules |
|---|---|
| Corporate | Argument order: situation → complication → resolution. Action titles carry the logic; appendix holds detail. House template mandatory |
| Investor decks | Every claim quantified with a source or a method note; traction shown as a real time series, not three stat tiles; the ask stated in numbers on its own slide |
| Educational | One concept per slide; diagrams built from the content (labelled, editable), not decorative icons; worked examples over definitions; recap slides that restate points as sentences |
| Research presentations | Methods visible, not hidden; charts show uncertainty where it exists; citations on the slide, not only in a bibliography; negative results reported, not airbrushed |
| Product presentations | Show the product (real screenshots/photos per `websites-and-ui.md` §2), workflows as step sequences, before/after with the same framing. Kill: feature lists with icons |
| Data-driven reports | One claim per data slide (§3); tables set with tabular numerals and aligned decimals; every figure traceable to its source line |
| Documentary-style | Full-bleed photography (per `image-generation.md` documentary rules), minimal text, captions that add facts the image cannot; pacing like a film — hold on images, let text be sparse |

## 8. Pre-ship check

□ Titles read in sequence tell the whole story □ One idea per slide, layouts vary with content □ Every number checked against its source □ Charts editable, source lines present □ Blocklist (§4) applied □ Contrast minimums (§6) pass □ No label titles, no stat-tile dashboards, no eyebrow/accent-bar furniture.
