# Color Science — Film Behaviour, Sensors, and Temperature Discipline

*Purpose: teach the agent to specify colour as physical behaviour — a film stock's response curve, a sensor's processing, a white-balance decision — instead of adjectives like "vibrant" or "cinematic" that push output toward the AI look.*

## The governing rule: name + behaviour

A film-stock or camera **name alone is a weak instruction.** In controlled comparison tests, name-only prompts for two different stocks produced near-interchangeable results under the same light; writing out the full **behaviour recipe** (how highlights roll off, how skin renders, where grain lives, what to negate) is what separated them. Always pair the name with its behaviour, every time.

## Film mechanics — name these explicitly

- **Rolloff** — film highlights fade softly into white instead of clipping to a hard edge. Digital sensors clip; film (and good cinema cameras) roll off. `soft highlight roll-off, highlights fade, never clip`.
- **Grain** — organic, random, and **scales with ISO**: fine at low ISO, coarse and clumpy at high ISO. Grain lives strongest in **midtones and shadows**; highlights stay comparatively clean. Uniform grain pasted over everything (including bright skies) is a filter look, not film.
- **Halation** — bright highlights bleed a red/orange glow into surrounding areas (strongest in CineStill 800T). Visible from subtle levels; a motivated effect around practical lights, neon, headlights.
- **Colour response** — each stock bends hues its own way (Portra protects skin and mutes greens; Velvia explodes greens/blues). The recipe below states the bend; write it out.
- **Contrast curve** — negative film holds shadow and highlight detail with low midtone contrast; slide film is contrasty and unforgiving; consumer film crushes shadows warmly.

## Film stock recipes (name + behaviour — copy the behaviour into the prompt)

| Stock | Behaviour recipe to write out | Negate | Best for |
|---|---|---|---|
| **Kodak Portra 400** (portrait default) | Warm natural skin tones, creamy highlights, soft/low contrast, slightly muted greens, fine grain, soft highlight roll-off | cold blue, high contrast, oversaturated, clean digital, HDR | Portraits, weddings, editorial people |
| **Kodak Portra 160** | Like 400 but finer grain, cleaner skin in bright light | harsh contrast, heavy grain | Bright-light portraits, beauty-adjacent editorial |
| **Kodak Portra 800** | More visible grain, warm low-light rendering, soft contrast | clean digital noise reduction | Evening, interiors, available-light people |
| **Kodak Ektar 100** | Very saturated punchy colour, vivid reds and blues, crisp detail, very fine grain | pastel, muted | Landscape/product colour — **avoid close skin (goes ruddy)** |
| **Kodak Gold 200** | Consumer warm golden tones, saturated warm reds/yellows, slightly muddy shadows, moderate grain | clinical, neutral, cool | Nostalgia, family snapshot, everyday warmth |
| **Fuji Pro 400H** | Airy pastel, minty greens, cool soft highlights, low contrast, green-blue shadow tint, fine grain | warm saturation, heavy contrast | Weddings, airy editorial, pale palettes |
| **Fuji Superia 400** | Slight green cast in shadows, cool tones, punchy greens, moderate grain | warm golden | Consumer street, travel snapshots |
| **Fuji Velvia 50** | Slide film: high saturation and contrast, vivid greens/blues, deep blacks | skin close-ups, softness | Landscape only |
| **CineStill 800T** | Tungsten-balanced (~3200K): neutral under tungsten light, blue cast in daylight, teal night tones, **red halation around bright highlights** | daylight-neutral, clean highlights | Night streets, neon, gas-station-noir |
| **Kodak Vision3 500T** | Tungsten cinema negative (the base stock of CineStill): low-light cinematic, gentle halation, rich shadows | punchy contrast, video sharpness | Night cinematography looks |
| **Kodak Tri-X 400** | B&W: visible gritty grain, broad tonal range, high contrast | smooth, clean, low grain | Documentary, photojournalism B&W |
| **Ilford HP5** | B&W: softer contrast than Tri-X, forgiving midtones, classic grain | clinical digital B&W | Gentler documentary B&W |
| **Polaroid / expired film** | Warm faded colour, soft focus, lifted (milky) shadows, slight overexposure, colour shifts with age | accuracy, sharpness | Memory, nostalgia, decay — only when the story calls for it |

## Digital sensor behaviours (when film is the wrong brief)

Name the sensor's *processing*, not just the camera:

- **Clean full-frame digital** (R5/A7R class): accurate colour, low noise, smooth roll-off — commercial and editorial truth.
- **Phone computational photography:** HDR tone-mapping (flattened contrast, lifted shadows, everything visible), oversharpening halos, noise in shadow areas, aggressive white-balance correction. `shot on iPhone, deep focus, HDR tone mapping, noise in shadows, slight oversharpening`.
- **Cheap sensor / webcam / CCTV:** crushed blacks, blown highlights, smeared detail, colour that shifts with exposure changes.
- **Camcorder (mini DV):** saturated consumer colour, auto white-balance *drifting* warm/cool as the scene changes, gain noise in low light.

## White balance — a decision, not an accident

- White balance neutralises ONE light source; everything else keeps its cast. State which source wins: `white balance set for the window daylight, so the tungsten lamp stays warm orange`.
- Mixed-source scenes (cool window + warm lamp + greenish tube) should show all three casts in their zones. Uniformly balanced interiors read AI.
- Auto white balance on consumer devices **wanders** — a slow warm/cool drift across a camcorder clip is authentic behaviour, not an error to remove.

## Why oversaturation and HDR read as "AI"

- Post-training preference tuning rewards saturated, high-contrast, bright images — the generator's default grade is already pushed past reality. Counter it in the prompt: `muted, true-to-life colour, no saturation boost, natural contrast`.
- **HDR tone-mapping** (everything visible, no true blacks, no blown whites) is a phone-processing behaviour. It is correct *for a phone brief* and wrong for film/cinema briefs. Pick per device, never by default.
- Real scenes have a limited palette: weather, dust, paint choices and one light source constrain colour. A frame where every object is a different saturated colour is a render.
- Skin is the canary: oversaturation hits skin first (orange/ruddy). If skin colour is implausible, the grade is wrong regardless of how good everything else looks.

## Colour-temperature consistency rules

1. One scene = one stated light plan (see `lighting.md`): sources, their Kelvins, which one white balance favours.
2. Shadows lean toward the ambient/sky colour; highlights lean toward the key source. Warm key + cool shadows is daylight physics, not a "teal and orange grade."
3. Across a sequence (video, multi-image), the palette and temperature plan must not drift shot to shot — continuity of colour is continuity of world.
4. The orange-and-teal blockbuster grade is a *choice for specific fiction*, never a default. Documentary, UGC, news, corporate and family content graded orange-teal reads instantly artificial.
