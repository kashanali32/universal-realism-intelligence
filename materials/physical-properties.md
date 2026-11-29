# Physical Properties — How Matter Behaves

*Purpose: give the agent the physics underneath surface realism — reflection, refraction, wear, dirt and weathering patterns, contact and weight — so objects don't just look textured, they behave like they exist.*

## Light–matter interactions

| Property | Real behaviour | What to specify / check |
|---|---|---|
| **Reflection** | Every surface reflects; roughness decides how. Smooth = sharp mirror image of the *actual environment*; rough = broad soft sheen. Reflection strength rises at grazing angles (Fresnel) — a matte floor still mirrors at a low viewing angle. | Reflections must depict the real surroundings, warped by the surface — never a generic shine or a stock sky. |
| **Refraction** | Transparent materials bend light: objects behind glass/water shift, magnify or shrink; thick glass edges tint green; water surfaces distort what's beneath. | `objects behind the glass shifted and slightly magnified, green tint at the thick edge` |
| **Transparency** | Almost nothing is perfectly transparent or perfectly opaque: glass dims and tints, plastic translucency varies, curtains glow with light behind them. | State the degree: `frosted glass, shapes visible but unreadable behind it` |
| **Roughness** | The master variable of realism. One object contains many roughnesses: a kettle's body is satin, its handle matte, its base scratched-bright. Uniform roughness across an object = render. | Vary roughness by part and by wear zone. |
| **Subsurface scattering** | Light enters translucent materials and exits nearby, softening colour: skin (ears, nose, fingers backlit glow red), wax, marble, leaves backlit glow green, milk, jade. | Name it where it belongs — backlit skin/leaves without SSS look dead and flat. |
| **Physical shadows** | Shadow softness scales with source size and distance (see `lighting.md`); shadow colour leans toward ambient light (blue-ish outdoors), never pure black in daylight. | One direction per source; shadows darken and *colour-shift*, not just grey-overlay. |
| **Contact shadows** | The darkest gradient sits exactly where surfaces meet: feet/ground, cup/table, body/chair. This is what grounds objects. Missing contact shadow = floating = top physical tell. | Always imply or request: `dark contact shadow where the boots meet the mud` |

## Wear, dirt, and weathering — where it actually happens

Dirt and wear are not random noise. They follow physics and use. Apply these patterns:

### Dirt accumulation
- **Gravity:** dust settles on **upward-facing** surfaces — shelves, tops of frames, ledges — and stays thinnest on verticals, absent on undersides.
- **Shelter:** areas protected from rain-washing stay **dirtier** than exposed ones — under ledges, under sills, behind pipes. Rain cleans what it hits and streaks what it runs off.
- **Flow:** water carries dirt **downward** — streaks run down from ledges, bolts, AC units, window sills. Dirt never streaks upward.
- **Touch:** high-touch points go the opposite way — polished clean and shiny (handles, rails, push-plates) while the untouched area around them grimes.
- **Corners and recesses:** grime concentrates in corners, seams, grout lines, and where two materials meet.
- **Ground level:** splashback dirties the bottom ~30 cm of walls; a dark moisture band lives at the base of brick/concrete.
- **Traffic patterns:** floors wear and darken along walking paths, not uniformly; mats and thresholds wear most.

### Wear and damage
- **Edges and corners wear first** — paint, leather, wood and stone all lose material where they protrude and get knocked.
- **Flex points crease and crack** — leather, fabric, painted metal at hinges.
- **Scratches follow use** — across wood grain from dragging, circular on records/polished surfaces, white in plastic.
- **Sun fades the sun side** — paint, fabric, plastic yellow/fade asymmetrically by exposure.
- **Moisture attacks low and hidden** — peeling paint, rust blooms, and rot start at bases, joints, and leaks, then spread.

### Weathering on buildings (facades)
- Streaking runs **down from every ledge, sill and fixture**, longest under water-shedding points.
- Sheltered zones (under eaves, recessed entries) accumulate more soiling than rain-washed faces.
- Mixed repairs: patched plaster/paint in **mismatched shades** is the norm, not the exception.
- Biological growth (algae/moss) appears on shaded, damp, usually north-facing or leak-fed areas — green-black, following moisture paths.

## Moisture behaviour

- Wet surfaces are **darker and more reflective** than dry ones — wet pavement, wet wood, wet cloth all darken visibly.
- Rain must wet the whole system: ground, clothing, hair, windows (fogged/dripping), and create puddles that mirror the scene broken by ripples.
- Condensation fogs glass from the warm side; breath fogs in cold air; mirrors steam from the top down in bathrooms.
- Drying is uneven: edges and sun/wind-exposed areas dry first, leaving tide-mark boundaries.

## Scale, weight, and proportion

- **Weight shows:** heavy objects compress what's under them (cushions dent, mud displaces, shelves bow microscopically), cast strong contact shadow, and are moved slowly with effort in video.
- **Scale anchors:** doors ~2 m, chair seats ~45 cm, ceiling heights, stair risers — one wrong-scale object breaks a whole room. State anchor dimensions when a scene feels off.
- **Proportions of the built world:** bricks, tiles, blocks and panels come in standard modules; windows in towers vary in *state* (lit/curtained/open/AC) but not randomly in size.
- **Thickness exists:** walls, slabs, glass and paper have edges with real thickness — paper-thin architecture is a render tell.

## Cause and effect — objects must affect each other

The deepest physical rule in this repository: **every element in a scene must leave evidence on the others.**

- A lamp lights the near sofa and not the far wall (falloff).
- Sun through leaves casts leaf-shaped shadows on the sofa *and* the subject's cheek.
- Neon reflects in the puddle, broken by ripples and oil streaks.
- A heavy boot sinks into mud and pushes water outward around the sole.
- A hand pressing moss flattens the moss under the fingers.
- Rust bleeds an orange stain onto the concrete below the bolt.
- A hot pan steams; a cold glass sweats onto the table and rings it.

Prompt template for any interaction:
```
[object A] + [physical action] + [visible effect on object B] + [contact shadow / displacement]
```
Example: `the gloved hand presses the moss-covered rock, flattening the moss under the fingers, knuckles whitening slightly with the effort`.

## Physical plausibility QC

□ Every object grounded by contact shadow □ Weight visible (compression, displacement, effort) □ Reflections show the actual environment □ Wet things darker and glossier □ Dirt where physics puts it (tops, corners, sheltered, ground band) and polish where hands go □ Streaks run down, never up □ Repairs mismatched □ Scale anchored by one known object □ Every light/weather element has left evidence on surfaces □ Nothing floats, merges, or passes through anything else
