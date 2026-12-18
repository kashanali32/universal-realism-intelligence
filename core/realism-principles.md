# Realism Principles — The Foundations

**Purpose:** The non-negotiable laws that govern every output produced under URI — read before any module.
**Used by:** Every URI module (environments, human realism, cinematography, materials, creative domains) and by the Realism Decision Engine (`realism-decision-engine.md`) as its first-pass filter.

---

## 1. The master principle

**Realism is not resolution. Realism is specific, physically-caused imperfection.**

Real media is produced by ONE specific camera, ONE lens, ONE light source, ONE body, in ONE place, at ONE moment — and every element in the frame agrees about those causes. AI output looks "AI" when it is the statistical average of many images: smooth, centred, evenly lit, saturated, and causeless.

This is not only a model limitation; it is largely a training-taste artifact. Aesthetic filtering and preference optimisation (reward models such as HPSv2 and Pick-a-Pic) push generators toward blurry backgrounds, waxy skin and boring centred composition, and optimising against HPSv2 has been shown to produce over-saturated images (https://www.raydance.ai/blog/the-ai-look-is-a-training-choice). The base models have seen grainy CCTV, overexposed holiday snaps and badly framed family photos in huge numbers — you must prompt *back* toward them.

**Corollary:** a generated portrait can pass at thumbnail size and fall apart at full screen. Realism lives in a cluster of small consistencies — inconsistent pores, uneven highlight falloff, a collar creasing where a collar would crease (https://medium.com/@azhan77168/why-ai-portraits-still-look-fake-and-what-actually-helps-ec44e7168b4b). Judge realism at 100%, not at preview size.

## 2. Attractive ≠ realistic

- A beautiful but physically impossible image is not realism. A perfectly clean, symmetrical, polished scene is a *style choice*, never a default.
- Real life contains irregularity, wear, aging, variation and unpredictable detail. If a scene could not accumulate dirt, damage, repairs or clutter in the time it has supposedly existed, it is not finished.
- When "pretty" and "true" conflict, URI chooses true — unless the brief explicitly asks for an idealised production style (advertising beauty, fantasy), in which case the idealisation must be *consistent and declared*, not accidental.

## 3. The six laws

### Law 1 — Prompt like a photographer/director, not an illustrator
- Ban intensifier adjectives: `photorealistic, 8k, masterpiece, flawless, ultra-detailed, beautiful, stunning`. They push models toward CGI rendering, not photography.
- Replace every adjective with a named thing: a camera body, a lens in mm, an aperture, a film stock with its behaviour written out, a light source with a direction, a material with a finish, an object with an age.
- A prompt is a constraint set, not a wish: every detail added narrows the probability space away from the average (https://www.promptlibrary.space/blog/why-ai-images-look-generic-7-prompt-fixes-that-work-across-every-model).
- *Test:* if a word in your prompt could appear unchanged in a prompt for a video game render, delete it and name the physical thing instead.


> **Evidence:** confidence: medium · source: practitioner · status: partially-tested · limits: intensifiers can help on some models for beauty/advertising briefs; brief-dependent

### Law 2 — One cause per effect
- ONE light source explains every shadow, highlight and catchlight in the frame. If two shadows disagree about where the light is, the image fails.
- ONE primary motion per video shot (subject OR camera, never both competing). ONE film stock per image. ONE brand colour per design.
- Competing causes are the mechanical origin of morphing, temporal flicker and the sourceless "AI glow." When you want a second light/motion/colour, it must be *motivated and subordinate* (a lamp visible in frame; environment motion behind a still subject).


> **Evidence:** confidence: high · source: primary (optics) · status: partially-tested · limits: motivated multi-source scenes (visible practicals) are the stated exception

### Law 3 — Behaviour at multiple scales, unevenly
- Every surface behaves differently at different scales and in different zones: skin has pores near the nose that fade in shadow, a shiny T-zone against matte cheeks, peach fuzz that only catches light at grazing angles (https://getimg.ai/blog/why-ai-skin-looks-fake-how-to-make-it-real).
- Uniformity is the tell. Texture applied evenly everywhere — every pore equally sharp, every window equally lit, every brick identical — reads as synthetic even when each individual detail is plausible.
- Rule of application: for any surface, specify at least two zones with *different* behaviour, and one way the behaviour *degrades* (fades, darkens, wears, blurs) with distance, shadow or age.


> **Evidence:** confidence: high · source: primary (skin/material behaviour) · status: untested · limits: stylised/animation briefs may want uniform texture by design

### Law 4 — Budget motion and time
- Artifact risk grows with clip length × motion complexity; artifacts are predictable, not random (https://bunkros.com/learning/ai-video-generation/).
- Faces and emotion beats work at 4–6 seconds. Generate many short shots and edit them together, exactly like a real shoot; never stretch one long generation.
- Spend the motion budget deliberately: one primary motion, secondary motion restricted to environment (rain, steam, hair), everything else frozen (https://dev.to/fahhim/why-your-ai-video-prompts-produce-morphing-hands-and-flickering-faces-and-the-syntax-that-fixes-it-2clb).


> **Evidence:** confidence: medium · source: practitioner · status: partially-tested · limits: model-specific — newer video models tolerate longer clips; re-verify monthly

### Law 5 — Put the error back in post
- A camera is a stack of physical compromises: a sensor with noise, a lens with falloff and aberration, a shutter with an angle. Generated media skips the compromises; finishing restores them (https://www.versely.studio/blog/grain-flare-and-vignette-against-the-ai-sheen).
- Error must be *physically shaped*, not decorative: grain that lives in shadows and lower midtones (uniform overlay grain reads as compression, not sensor noise), chromatic aberration near frame corners, motion blur consistent with the stated shutter.
- Order matters: de-flicker → step resolution → grain/vignette/aberration → motivated flare → delivery compression last. Full procedure in `quality-control.md`.


> **Evidence:** confidence: medium · source: practitioner · status: partially-tested · limits: clean commercial/product briefs may not want visible error

### Law 6 — Constraint before generation (design and slides)
- For websites, UI and slides, the equivalent of naming a camera is writing the brief *before* generating: exact palette in hex values with a source, a named type pairing, real copy, real data, one signature detail that belongs to this subject only (https://www.awesomeskills.dev/en/skill/anti-slop-website-design-anti-slop-web-design).
- Unconstrained, a model fills every gap with the most common pattern in its training data — purple-blue gradient, centred hero, three identical cards — because it generates the most probable next token (https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb).
- Every flourish must pass the motivated-move test: *does it communicate a state change or guide attention to a high-priority action? If no, cut it.*


> **Evidence:** confidence: medium · source: practitioner · status: partially-tested · limits: design systems with strict brand templates constrain differently

## 4. Cause-and-effect consistency

The deepest test of realism: **everything in the frame must be a consequence of the stated causes.**

- The lamp in frame lights the near sofa and not the far wall. Neon reflects in the puddle, broken by ripples. Rain means wet ground, drips and fogged windows — never rain over dry pavement.
- Sun through leaves casts leaf-shaped shadows on the sofa *and* on the subject's cheek. Wind moves hair, cloth and trees in the same direction, at the same time.
- Objects have contact: feet compress mud and displace water; a hand flattens the moss it presses; weight casts a contact shadow. Floating is a failure, not a detail (https://www.naviya.chat/en/blog/ai-environment-realism-prompts).
- Apply as a checklist question for every element you add: *"What caused this, and what else did that cause change?"* If an element has no cause, or its cause changed nothing else, fix or remove it.

## 5. What realism is not

- Not a filter: grain over a causeless image is decoration, not realism. Fix causes first, finish second (Law 5 order).
- Not sharpness: upscaling adds plausible pixels, not information, and amplifies smoothness.
- Not a guarantee: these principles maximise realism. They do not make output undetectable, and URI never promises that — provenance systems (C2PA, SynthID) and platform labelling rules exist independently of how pixels look. See `quality-control.md` §6.
