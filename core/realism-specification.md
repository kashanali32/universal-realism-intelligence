# Realism Specification — The Universal Translation Layer

Purpose: one shared, medium-neutral description of a scene's realism requirements, which can be **translated** into an image prompt, a video prompt, Blender scene settings, or UI design tokens — so the same visual intent survives across domains instead of being re-invented per tool.

This is URI's central loop made concrete:

**Understand** real-world principles → **translate** them into domain-specific instructions → **evaluate** the output (`quality-control.md`, `tools/qc/`) → **identify** realism failures (`anti-ai-slop.md`) → **improve** through measurable feedback (benchmarks, evidence tags).

> **Honesty note:** the Specification is a schema and translation discipline, not a guarantee. Translation loses information in every direction; the tables below state what each target can and cannot express. Blender/UI mappings are documented conventions, not yet benchmark-tested (`status: untested`, see `research/evidence-policy.md`).

---

## 1. The schema

A Realism Specification is a short structured block. Every field names a **cause**, not an adjective.

```yaml
realism_spec:
  scene:            # one line: place, moment, subject
  capture:          # how it is recorded (or rendered)
    device:         # camera class / phone / render engine
    lens_mm:        # focal length equivalent
    aperture:       # f-number or depth behaviour
    motion:         # locked | handheld | gimbal | drone | dolly...
    finish:         # grain, colour, compression, imperfections
  lighting:
    key_source:     # ONE motivated source, named and placed
    direction:      # camera-left/right, back, top...
    colour_temp_k:  # Kelvin of the key
    fill:           # what fills shadows, and why it exists in-scene
    time_weather:   # time of day + atmosphere
  human:            # omit if no people
    subject:        # age band, build, grooming, wardrobe state
    skin:           # texture behaviour, shine, age marks
    hands_face:     # anatomy risks to check (fingers, gaze, teeth)
    behaviour:      # action, posture, micro-behaviour, gaze target
  environment:
    place_history:  # wear, repair, clutter logic, signage state
    depth_layers:   # foreground anchor / midground / background fade
    background_life:# what else is happening, plausibly
  materials:        # per hero material: name + behaviour under this light
    - name:
      behaviour:    # sheen, wear, stains, creasing, reflections
  motion:           # video/animation only
    subject_motion: # what moves, speed, easing, weight
    camera_motion:  # grammar + inertia
    temporal_rules: # what must NOT change between frames
  ui:               # website/UI/slides only
    tokens:         # colour, type scale, spacing, radius, shadow
    imagery:        # photo treatment consistent with capture/lighting above
    imperfections:  # deliberate non-uniformity (rotation, overlap, wear)
  failure_checks:   # the 3–5 tells most likely in THIS scene (from anti-ai-slop.md)
  evidence:         # confidence / source / tested status of the spec's key choices
```

Rules: (1) one key light source; (2) every material named with behaviour; (3) failure checks written **before** generation; (4) no intensifier adjectives — replace with causes.

## 2. Translation tables

### 2.1 Capture + lighting

| Spec field | Image prompt | Video prompt | Blender | UI tokens |
|---|---|---|---|---|
| device/lens/aperture | "35mm lens, f/4, documentary photo" | same + shot size | Camera focal length, f-stop, depth of field on | Photo crop/aspect token; blur radius for depth |
| key_source + direction | "late sun from camera-left, soft shadows" | same + "light direction locked across clip" | Sun/area light position + angle; HDRI matched to time | Shadow direction token (one direction site-wide) |
| colour_temp_k | "warm 3200K practicals vs cool window" | same, no drift | Light colour / blackbody node | Warm/cool palette split tokens |
| finish | "subtle grain, muted colour, not retouched" | grain + compression behaviour | Film emulation / compositor grain | Image filter token (grain overlay, saturation cap) |

### 2.2 Human + environment + materials

| Spec field | Image prompt | Video prompt | Blender | UI tokens |
|---|---|---|---|---|
| skin/hands_face | texture + anatomy instructions, check list | same + temporal identity lock | Subsurface scattering, roughness maps; rig limits | Portrait treatment: no beauty filter token |
| behaviour | candid moment, gaze target | action beats + micro-behaviour timing | Animation curves with weight/easing | — |
| place_history | wear/repair/clutter specifics | same, persistent across frames | Decals, roughness variation, scatter clutter | Texture/background tokens with wear |
| materials | per-material behaviour sentences | same + reflection consistency | Principled BSDF values per material | Surface tokens (paper, metal, glass) with sheen values |

### 2.3 Motion + UI

| Spec field | Image prompt | Video prompt | Blender | UI tokens |
|---|---|---|---|---|
| subject/camera motion | implied motion only (blur direction) | grammar + inertia + duration budget | Keyframes, motion blur shutter | Transition duration/easing tokens |
| temporal_rules | n/a | identity, wardrobe, signage, light locked | Constraints, shape keys | State consistency across screens |
| ui.tokens | n/a (or screenshot brief) | screen-recording brief | n/a | The tokens themselves |

What translation cannot carry: image prompts cannot enforce exact Kelvin or focal length (they bias, not set); Blender cannot express "candid moment" without animation work; UI tokens cannot fix a fake-looking hero photo — the photo must be specified with the capture/lighting fields above.

## 3. Worked example — chai stall (the A/B test scene)

```yaml
realism_spec:
  scene: Roadside chai stall, Pakistani city, late afternoon; man drinking chai
  capture: {device: documentary camera, lens_mm: 35, aperture: f/4, motion: locked, finish: subtle grain, muted colour}
  lighting: {key_source: late-afternoon sun, direction: camera-left, colour_temp_k: 4500, fill: bounce off dusty ground, time_weather: clear, dust in air}
  human:
    subject: 32, short black hair, trimmed beard, light-blue check shirt, dark jeans
    skin: uneven pores, slight forehead shine, individual beard hairs
    hands_face: natural finger wrap on glass; gaze off-camera, not at lens
    behaviour: seated on red plastic stool, glass raised mid-sip, candid
  environment:
    place_history: chipped blue counter paint, tea stains, worn stool, weathered Urdu signage
    depth_layers: counter foreground / subject midground / street + motorcycles background
    background_life: passing motorcycles, distant pedestrians, trees
  materials:
    - {name: steel kettle, behaviour: dents, tea staining, varied sheen}
    - {name: painted metal counter, behaviour: chipped to bare metal at edges}
    - {name: plastic stool, behaviour: scuffs, sun fade}
  failure_checks: [extra fingers, garbled signage, sourceless shadows, waxy skin, floating objects]
  evidence: {confidence: medium, source: practitioner, status: partially-tested}
```

**→ Image prompt:** the spec flattened into cause sentences (this is exactly how the 2026-12-18 controlled A/B Version B prompt was built). **→ Video prompt:** add motion block — subject sips once, steam drifts left-to-right with the light, camera locked with micro handheld; temporal rules lock identity, shirt pattern, signage, light direction. **→ Blender:** 35mm camera f/4, sun light from camera-left at late-afternoon angle, kettle/counter materials from the materials block, scatter dust/clutter. **→ UI:** hero photo specified by capture+lighting; shadow token direction matches camera-left key; warm/cool palette from 4500K key vs shade.

## 4. How to use it

1. Write the spec before any prompt (Decision Engine answers fill most fields).
2. Translate to the target medium using §2; keep the spec with the output.
3. Evaluate against `failure_checks` first, then the 12 QC dimensions.
4. Record what failed and which spec field caused it — that feedback updates the spec, not just the prompt.

## 5. Boundaries of the specification (read before calling it "universal")

The Specification is a shared **intent** format, not a universal control surface. Its boundaries:

- **No target supports every field.** Image prompts bias lens/Kelvin values rather than set them; video models may ignore temporal rules; Blender needs explicit scene construction for behaviour fields; UI tokens cannot express capture fields except through imagery. Each adapter (`adapters/`) must classify every field group as `supported`, `approximated` or `unsupported` for its model, with what is lost — that table, not this schema, defines what actually transfers.
- **A JSON serialisation (`realism-brief.json`) changes nothing about support.** Writing the spec as JSON makes it machine-readable and diffable; it does not make unsupported fields supported, and a generator that accepts JSON input may still ignore most of it. The JSON form is a transport format for the same intent, with the same per-model boundaries.
- **Fields are causes, not guarantees.** `lens_mm: 35` records intent; whether the output behaves like a 35mm capture is an empirical question answered by validation (`research/validation.md`), not by the presence of the field.
- **Omission is information.** A field group left out (e.g. no `human` block) means "not applicable / not specified", never "model default is fine". Adapters and run records must not silently fill omitted fields with defaults and present them as spec compliance.
- **Version the spec with the run.** Benchmark records (§8 of `research/validation.md`) preserve the exact spec/prompt used; a spec edited after generation is a new spec, not a correction of the record.
