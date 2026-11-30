# Lighting — Motivated Light Only

*Purpose: enforce the one-source rule — every shadow, highlight and catchlight in the frame must be explainable by a light that physically exists in or near the scene.*

## The one-source rule

**One light source explains everything.** Before writing any lighting language, answer: *where is the light, physically?* Every shadow direction, every highlight, every catchlight in the eyes, every bright edge must agree with that answer. The fastest human tell-spot for AI imagery is light that cannot coexist: front fill + rim light + warm bounce arriving from nowhere at once, every surface perfectly lit, shadows too clean or pointing in different directions — "CGI glow."

Corollary: never combine front fill + rim + bounce unless the scene genuinely contains three sources (e.g. window + desk lamp + hallway light), and if it does, name all three and let each own its shadows.

## The lighting format

Write every key light in this four-part format:

```
[where the key comes from] + [hard or soft] + [colour temperature] + [what the shadows do]
```

Worked examples:
- `key light from upper-left, soft fill from the right, 5500K daylight, gentle shadows under the chin`
- `single hard light camera-right, deep shadows, 3200K tungsten`
- `soft window light from camera-left, 5600K overcast daylight, shadows fall off gradually, far side of the face in soft shadow`

## Colour temperature reference

| Source | Approx. Kelvin | Character |
|---|---|---|
| Candle / firelight | ~1800–2000K | Deep orange, extreme falloff |
| Household tungsten bulb | ~2700–3000K | Warm domestic |
| Tungsten studio / CineStill 800T balance point | ~3200K | Warm professional |
| Fluorescent / cheap LED office | ~4000–5000K | Green-leaning risk, flat, institutional |
| Midday daylight | ~5500–5600K | Neutral reference |
| Overcast daylight | ~6000–7000K | Cool, soft, even |
| Open shade / blue hour | ~7000K+ | Blue-dominant, low contrast |

**Mixed temperatures are the indoor norm.** Real interiors combine a cool window (6500K) with a warm lamp (2800K) and maybe a greenish tube — and the white balance can only neutralise one of them, so the others keep their cast. A uniformly colour-balanced interior reads AI. State the mix and let it show: `mixed lighting: cool daylight from the window, warm tungsten desk lamp, slight green cast from the ceiling tube`.

## Reliable realism lights (use these first)

| Light | Behaviour | Why it reads real |
|---|---|---|
| **Window light from one side** | Soft directional falloff, bright near the window, room falls to shadow away from it | The most common real portrait/interior light on earth; motivated by architecture |
| **Overcast daylight** | Even, shadowless-ish, true colour, low contrast | Kills glamour; skin and colours tell the truth; default for documentary/street |
| **Practicals only** | Lamps, screens, neon, TV glow *visible in frame* explain all colour and direction | The source is provable — the viewer can see where light comes from |
| **Harsh on-camera flash** | Hard frontal blast, dark background falloff, red-eye risk, flat faces | Party/social/family-snapshot truth; impossible to confuse with studio |
| **Single hard source** (bare bulb, direct sun) | Deep shadows, hard edges, blown highlights | Unforgiving and physical; shadows have one clear direction |
| **Mixed-temperature interior** | Cool window + warm lamp (+ maybe fluorescent) | How real rooms actually look after dark |

## Banned language (sourceless light)

Never write these without immediately naming a physical source — and prefer not to write them at all:

- ❌ `studio lighting` (which studio? which light? where?)
- ❌ `beautiful lighting` / `perfect lighting`
- ❌ `cinematic lighting` as a complete instruction
- ❌ `soft glowing light` with no emitter in the scene
- ❌ `dramatic rim light` on an overcast street portrait (nothing is rimming anything)

Replace with the format above: source → hardness → Kelvin → shadow behaviour.

## Shadow behaviour — the details that sell it

- **Shadows have one direction per source.** Check every shadow in the frame against the key.
- **Contact shadows** anchor objects: darkest exactly where surfaces meet (see `materials/physical-properties.md`). Floating-looking objects usually lack them.
- **Catchlights** in eyes are a picture of the light source: one window-shaped catchlight for window light, one round catchlight for a bulb. Two mismatched catchlights = two unmotivated sources = AI tell.
- **Falloff is real:** a lamp lights the near sofa strongly and the far wall barely. Brightness that ignores distance is a render, not a room.
- **Shadow softness scales with source size and distance:** big soft window → soft shadow edges; small hard bulb/sun → hard edges. Name it consistently with the source you chose.

## Golden hour — cliché warning

Golden hour (low sun, long shadows, warm everything) is beautiful and *heavily* overused by generators — it has become an AI-era cliché and a travel-content tell. Rules:

- Use it when the story's time of day actually is golden hour — one segment of a travel video, not every shot.
- Real days are mostly **overcast, midday-harsh, or mixed** — default to those.
- When you do use it: long shadows in ONE direction, warm light on one side of faces, cool shadow fill from the sky, dust/haze in the air if present. Golden light with no long shadows is fake.

## Quick self-check before shipping any image/video

1. Can I point at the light source (in frame or just out of it)?
2. Does every shadow agree with it?
3. Do the catchlights match it?
4. Does brightness fall off with distance from it?
5. Is the colour temperature consistent — or deliberately, plausibly mixed?
If any answer is no, fix the light before anything else.

---

## v1.1.1 (2026-11-30) — Key-to-fill ratio as a stated parameter; mid-shot light changes (Cinematic Video Skill)

- Specify lighting contrast numerically, in stops: **1:1** = flat, overcast, honest · **2:1** = gentle modelling, editorial · **4:1** = dramatic, shadow side still reads · **8:1+** = low-key, falls to black. A ratio is one short phrase that replaces a paragraph of mood words — and it survives prompt discipline's budget.
- When light changes **during** a shot, name the mechanism — a passing cloud, a practical switching on, the subject crossing into a shaft of light — rather than letting the model improvise exposure drift.
