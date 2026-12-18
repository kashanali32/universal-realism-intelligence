# Anatomy — Human Body Realism

> Purpose: give any generator the physical facts of real bodies — proportions, weight, posture, hands, age, skin and hair — so humans are built like bodies, not mannequins.

## 1. Body proportions — use ratios, not adjectives

- Adult height ≈ **7.5 head-lengths** (fashion-illustration 8–9 reads stylised; children: ~4 heads at age 2, ~6 at age 10).
- Shoulder width ≈ 2 head-widths (men) / ~1.75 (women); hips ≈ 1.5 head-widths. Elbow lands at navel height; wrist at crotch height; fingertips reach mid-thigh.
- Hands are large: a hand spans roughly chin-to-hairline (~¾ of face height). Undersized hands are a quiet AI tell.
- Feet ≈ forearm length. Prompt-ready: `natural body proportions, hands large enough to cover most of the face, no elongated limbs`.
- Never generate from "beautiful body / perfect figure" — that phrasing summons the averaged mannequin. Name build, age, occupation wear: `stocky 50-year-old dock worker, thick forearms, slight belly, one shoulder lower than the other from years of carrying on the right side`.

## 2. Weight, balance, posture

- A standing body is never symmetric: weight sits on **one leg** (supporting leg near-vertical under the pelvis), the free leg relaxes, pelvis tilts ~3–5°, shoulders counter-tilt. Prompt: `weight resting on the right leg, left knee soft, pelvis slightly tilted, relaxed contrapposto stance`.
- Centre of mass must stay over the support base: leaning bodies shift a foot, a hand, or a hip to compensate. If the pose can't balance in real life, it reads fake instantly.
- Posture carries history: desk workers round forward slightly; elderly spines curve; tired people lean on surfaces. Add one posture fact per character: `slight forward head posture, shoulders rounded from desk work`.
- Sitting compresses: flesh spreads on the seat, trousers crease at the hip fold, the spine slumps unless the character is performing formality. Prompt: `weight settled into the chair, fabric creasing at the hips, lower back rounded`.
- Contact is non-negotiable: buttocks flatten against seats, feet flatten against floors, backs press into chair backs — with contact shadow at every touch point.

## 3. Hands — the highest-risk element

Hands break first in every generator. Strategy order: **reduce exposure → constrain pose → guard anatomy**.

**Risk-reduction strategies (apply before any anatomy prompt):**
- Hands at rest (on a table, in a lap, at sides) beat hands performing tasks.
- One hand visible beats two. Hands partially out of frame beat full-frame hands.
- Hands **holding a prop with visible contact** (cup, phone, railing, steering wheel) anchor finger placement — the object dictates the grip.
- Avoid in close-up unless the workflow is proven for it: interlaced fingers, finger-counting, sign language, playing piano/guitar, two hands interacting with each other, hands overlapping faces.
- Hands go still in grief, fists close in anger, palms open in joy — use hand state as an emotion tell (see facial-expressions.md).

**Anatomy guards (paste into the prompt, stated positively):**
```
hands keep stable anatomy with five fingers on each hand, natural finger lengths,
fingers bend only at the knuckles, fingernails short and slightly uneven,
knuckle creases visible, tendons show on the back of the hand when gripping,
the held object presses into the fingertips with a contact shadow
```
**QC:** count fingers on every hand in every frame; check joints bend one way only; check the grip actually wraps the object; check both hands are the same person's size and skin tone.

**2026-12-01 addition — the four hand failure conditions (Media.io, read 2026-12-01):** hands break most often when they (1) contact objects, (2) cross the face, (3) rotate rapidly, or (4) leave the frame mid-motion. Design the shot around the failure list: keep the hand large enough to resolve, slow it down, and avoid unnecessary contact; if the hands are not essential to the story, frame the shot around the face or torso instead of asking the model to render a hand it will get wrong. This extends the reduce-exposure strategy above with the specific conditions to design against.

## 4. Age-related characteristics — age is a system, not a filter

- **Children:** larger head-to-body ratio, shorter limbs, no sharp jaw definition, skin near-featureless (do NOT add adult pore texture), movements less damped — bigger, faster, less economical.
- **20s–30s:** full skin elasticity, firm jawline, minimal static lines; expression lines appear only during expression.
- **40s–50s:** nasolabial folds deepen, forehead lines persist at rest, slight jowl softening, grey appears at temples first, skin recovery slows (pillow creases linger).
- **60s+:** thinning skin with visible veins on hands, age spots on sun-exposed zones (face, hands, forearms — NOT evenly everywhere), deeper folds, slower gait with shorter steps, reduced neck rotation (turns the shoulders to look), ears and nose proportionally larger.
- Prompt age as facts, never as "old person": `68 years old, deep nasolabial folds, grey at the temples, age spots on the backs of the hands, slight stoop, reading glasses pushed up on his forehead`.

## 5. Skin as anatomy — multi-scale, uneven, alive

Real skin is **multi-scale texture that varies by zone and dies in shadow**. Uniform texture = plastic.

- **Zones behave differently:** T-zone (forehead, nose, chin) catches light and shines first; cheeks stay comparatively matte; under-eye skin is thinnest and creases first; lips are drier and more textured than surrounding skin.
- **Pores:** visible near nose and mouth, fading into shadow and distance. Uniformly sharp pores across the whole face = etched, artificial. Prompt: `visible pores near the nose and mouth, fading in shadow, no uniform pore pattern`.
- **Micro-detail:** fine peach fuzz (vellus hair) catches rim light on cheeks/jaw; tiny tonal shifts and redness around nose, cheeks, ears; small moles, freckles, scars — placed asymmetrically, interrupting each other at random.
- **Subsurface scattering:** thin skin glows warm where light passes through — ears and nose edges backlit, fingertips against a bright source. Prompt: `subsurface scattering in the ears and nose when backlit, warm red glow at the ear edges`.
- **Skin moves:** crow's feet appear WITH a smile and relax after; forehead lines rise with the brows; cheeks compress when chewing. Static wrinkles on a moving face = mask.
- **Skin reacts:** flush on cheeks/neck with embarrassment or heat, pallor with fear, shine with sweat on forehead/upper lip first.
- Paste-ready skin block:
```
natural visible pores (visible near nose/mouth, fading in shadow), subtle uneven
skin texture, fine peach fuzz catching the light, slight tonal variation and
redness around nose and cheeks, subsurface scattering in ears/nose when backlit,
unretouched skin, small natural imperfections, slight facial asymmetry,
age-appropriate fine lines that move with expression
```

## 6. Hair behaviour — hair is a delayed, secondary system

- Hair **lags the head**: it follows head turns a fraction late, overshoots slightly, then settles. Hair moving in perfect sync with the skull = wig tell.
- Hair moves in **clumps and sections**, not individual strands and not as one solid helmet. Prompt: `hair moving in natural sections, lagging slightly behind head movement, settling after the head stops`.
- **Flyaways are mandatory:** a few fine hairs escape any style, catch backlight, and break the silhouette. Zero flyaways = CGI.
- Hair reacts to the world: wind moves hair + cloth + trees in ONE direction; humidity frizzes; hats flatten the crown; static lifts fine hairs near synthetic fabric.
- Wet hair darkens, clumps into points, and sticks to skin — it does not stay fluffy.
- Facial hair: stubble has direction and patchiness (denser on chin/upper lip, sparse on cheeks); beards compress where a hand or collar presses them.

---

> **Evidence (module):** confidence: high for anatomy facts · source: primary · status: untested as isolated principles · limits: prompt-level anatomy instructions bias generation; they do not enforce correctness — human check required.

## v1.1.1 (2026-11-30) — The three-panel character sheet (nigo-studio, character-consistency)

The identity artefact that feeds every consistency lock: generate ONE 16:9 sheet from a locked close-up —
- **Left panel:** bust-up front view, ~45% of the sheet's width.
- **Centre panel:** full-body front, ~90% of panel height.
- **Right panel:** full-body rear view.
- Background: seamless **cool grey** (white clips highlights and destabilises identity), even studio light, **no film grade baked in** — a neutral sheet composites into any scene.
- **Eyes get the most words** — identity lives in the eyes.
- The outfit is written **item by item** (garment, material, colour, wear), because the full-body panels are built entirely from that text.
- A wardrobe change means a **new sheet**, never an ad-hoc description mid-sequence.
- Ship the sheet with a fixed role line: *"@Image 1 defines NAME's facial features, hairstyle, and clothing. Do not use the grey background or the panel layout."*

## v1.1.5 (2026-12-03) — The five-panel character sheet (NOLGIA, tested on GPT Image 2.6)

*Source: NOLGIA, "How to make realistic AI videos" (read in full 2026-12-03; guide updated Dec 2, 2026). Extends the v1.1.1 three-panel sheet above — it does not replace it: use five panels when profile/three-quarter identity matters; three panels when the brief is front-facing only.*

- **Layout — five panels on mid-grey:** (1) front portrait, waist up, face exactly forward, head level — the one straight-on face; (2) full-body front, **no face** (cropped below the chin, so the outfit and both shoes are the subject); (3) full-body back, **no face** (back of the hair and the whole back of the outfit); (4–5) two three-quarter close-ups, one from each side. Plain mid-grey seamless backdrop, soft even light from the front in every panel, thin white gutters, **no text**. One outfit in every panel — the sheet is what every shot copies.
- **Wording trap — write the close-ups as frame directions, not body directions.** Write "the face turned toward the LEFT edge of the frame" and "toward the RIGHT edge". Written as "her left side" / "her right side", one of NOLGIA's two sheets came back with **both close-ups facing the same way**. Then check the body panels show no face.
- **Proven on GPT Image 2.6 Sunburst** — the five-panel layout came back as written on the first try; Flare drew it too (NOLGIA, Dec 2026). See image-generation.md §7 for the Flare/Sunburst split.
- **Fix the sheet, not the shot.** Anything wrong on the sheet is wrong in every shot that uses it: a modern haircut, a logo, a second outfit, an era leak. Regenerate the sheet until it is right — it costs one image, and a shot costs far more. Check the sheet for the era before saving it (see video-generation.md §14, era lock).
