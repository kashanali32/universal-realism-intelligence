# Image Examples — URI Worked Prompt Examples

Purpose: worked examples showing the URI photo formula in action — naive prompt vs URI prompt, with annotations — for portraits, street photography and product shots.

> These are **prompt examples**, written to teach the method. They are not claimed generation results: no output images are presented or scored here. For how real runs get tested and recorded, see `research/validation.md`.

The formula used throughout (from the photo module):

```
[Subject] + [Environment: 3 planes + traces of use] + [ONE light source]
+ [Camera + lens + aperture] + [Film/sensor behaviour] + [Skin/material behaviour]
+ [One deliberate imperfection] + [Aspect ratio + parameters]
```

---

## Example A — Natural human portrait

**Brief:** a believable portrait of a woman in her late 30s — the kind of photo a friend took, not a beauty campaign.

### ❌ Naive prompt
```
beautiful woman portrait, photorealistic, 8k, flawless skin, perfect lighting, masterpiece
```
Why it fails: every word is an intensifier. The model averages them into the default AI portrait — centred, smiling, waxy skin, sourceless "perfect" light, blurred empty background.

### ✅ URI prompt
```
A woman in her late 30s, mid-sentence and looking slightly off-camera at someone
beside the photographer, one hand holding a chipped ceramic mug; seated by a
kitchen window, foreground edge of a door frame out of focus at frame left,
midground wooden table with a notebook and reading glasses, background shelves
with mismatched jars slightly out of focus; single light source: soft window
light from camera-left, 5600K overcast daylight, gentle shadow falloff across
the right side of her face, no fill; Sony A7R, 85mm lens at f/2.0; Kodak Portra
400 behaviour — warm natural skin tones, creamy highlight roll-off, soft low
contrast, fine grain strongest in midtones; natural visible pores (near
nose/mouth, fading in shadow), T-zone catching light while cheeks stay matte,
fine peach fuzz along the jaw catching the window light, slight redness around
the nose, unretouched skin, a few flyaway hairs, slight facial asymmetry, teeth
not visible; deliberate imperfection: horizon of the window frame tilted about
one degree, one jar on the shelf with its label peeling; 4:5 aspect
(Midjourney: --style raw --s 70 --ar 4:5)
```

### Why each element is there
- **Mid-sentence, looking off-camera** — a moment, not a pose; kills the centred-smiling default and gives the gaze a target.
- **Chipped mug, mismatched jars, peeling label** — entropy pass: specific mundane traces models never volunteer.
- **ONE light source with direction, hardness, Kelvin and shadow behaviour** — every shadow and the single catchlight will agree with it.
- **85mm at f/2.0** — portrait compression and subject isolation without the razor-thin f/1.4 look that melts ears/jewellery.
- **Portra 400 written as behaviour, not just a name** — the name alone barely separates stocks; the recipe (warm skin, roll-off, low contrast, fine grain) does the work.
- **Skin block with zones** — pores that fade in shadow and a shiny T-zone against matte cheeks is the strongest single anti-plastic lever; "uniform pores everywhere" would be its own tell.
- **One-degree tilt** — a deliberate, small imperfection; perfection is the tell, not the goal.

### QC notes (check on the output)
One light source explains all shadows/catchlight · skin texture uneven across zones · no uniform pore pattern · mug hand: finger count and contact shadow · glasses/jewellery edges not melted · background objects functionally sensible · passes at thumbnail AND at 100%.

---

## Example B — Street photograph

**Brief:** a candid street scene in an old city district, late afternoon, that feels found rather than staged.

### ❌ Naive prompt
```
cinematic street photography, busy city street, people walking, dramatic lighting, ultra detailed
```
Why it fails: "cinematic" + "dramatic" buys orange-teal gloss and staged composition; nothing specifies a camera, a moment, or a real street's wear.

### ✅ URI prompt
```
Candid street photograph, old commercial district, late afternoon: a delivery
rider pushing a bicycle loaded with crates past a row of small shops, shot from
across the street as he passes a sunlit gap between buildings; foreground: the
dark out-of-focus corner of a parked van at frame right putting the camera
inside the scene; midground: the rider mid-stride, one foot planted, crates
casting contact shadows; background: shopfronts of different ages and sign
styles, signage small and partly out of focus (no readable invented text),
upper windows varied — some curtained, some with AC units, one open; single
light source: low sun from camera-left at roughly 4800K raking across the
street, long shadows all agreeing in direction, shaded side of the street in
soft blue shadow; Leica M11, 35mm Summilux at f/5.6; Kodak Gold 200 behaviour —
warm golden tones, saturated warm reds and yellows, slightly muddy shadows,
moderate grain; street entropy: rectangular patched asphalt, a drain cover,
litter collected in the gutter (not centre-frame), road markings worn pale at
the crossing, one shop shutter half-down with peeling paint; deliberate
imperfection: horizon tilted slightly, a passer-by's shoulder clipped at the
left edge of frame; 3:2 aspect
```

### Why each element is there
- **A specific passing moment (mid-stride, foot planted)** — decisive-moment language; contact and gait phase prevent floating/sliding figures.
- **Foreground van corner** — three-plane depth; the camera is *in* the street, not rendering it.
- **Varied windows and mixed-age shopfronts** — the uniform-window/uniform-facade pattern is a top city tell.
- **Signage small and out of focus** — models garble text; almost-readable text is worse than none.
- **35mm at f/5.6** — reportage default: context sharp, mild edge stretch, honest perspective.
- **Gold 200 behaviour** — warm consumer-film snapshot register suits a sunlit street; muddy shadows keep it off the HDR look.
- **Entropy items placed like reality places them** — litter in the gutter, patches in rectangles, wear at the crossing — not sprinkled decoratively.

### QC notes
All shadows agree on one sun direction · windows vary (lit/curtained/AC/open) · no almost-readable signage · rider's feet in contact with ground shadow · planes separated by contrast (foreground dark, background hazier) · grain present at frame edges, not a uniform overlay.

---

## Example C — Product photograph

**Brief:** an honest e-commerce/lifestyle photo of a leather wallet — premium but real, not a floating CGI render.

### ❌ Naive prompt
```
luxury leather wallet product photo, studio lighting, perfect, high end advertisement, 8k
```
Why it fails: "studio lighting" with no source, "perfect" surfaces, and no environment produce the classic render look — one sheen everywhere, no contact, no scale.

### ✅ URI prompt
```
A brown full-grain leather bifold wallet resting at a slight angle on a worn
oak desk, one corner of a banknote and the edge of a brass key beside it for
scale; midground: the desk surface with visible wood grain, a faint ring stain
from a mug near frame left; background: softly out-of-focus window blinds and
the edge of a notebook, nothing else; single light source: window light from
camera-left, soft 5200K daylight, the wallet's left edge catching a highlight
while the right side falls into gentle shadow, contact shadow pooled directly
under the wallet grounding it on the wood; Canon EOS R5, 100mm macro at f/8;
clean full-frame digital behaviour, true colour, no film emulation; leather
behaviour: visible grain that varies across the surface, slightly darker worn
edges and corners, stitching with minor natural irregularity, one small scuff
on the front face, the leather creasing subtly where the fold flexes; the brass
key with duller worn high points and darker recesses — not a uniform metallic
sheen; deliberate imperfection: a few dust specks on the desk catching the
light; 4:5 aspect
```

### Why each element is there
- **Angle, props, scale cues** — a wallet alone on a void has no size; the note and key give it physical scale and a reason to be there.
- **Contact shadow pooled under the object** — grounding is the difference between "placed" and "floating render."
- **Leather described as behaviour** (varying grain, worn edges, a crease at the fold, one scuff) — materials with memory; uniform sheen is the CGI tell.
- **Metal described differentially** — worn bright high points, dark recesses; one sheen everywhere reads as plastic.
- **100mm macro at f/8** — product-appropriate: texture detail with the whole object in focus, not a glamour-thin slice.
- **Clean digital, no film stock** — the register decision is deliberate: commercial product work is usually clean digital; film behaviour is a choice, not a default.

### QC notes
Contact shadow present and directionally consistent with the window light · leather grain varies; no repeating texture pattern · stitching irregularity subtle, not broken · metal sheen varies by surface angle · no melted lettering anywhere in frame · dust/scuff read as wear, not dirt noise.
