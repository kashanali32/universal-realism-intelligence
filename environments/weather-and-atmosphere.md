# Weather & Atmosphere — URI Module

> Purpose: Make time, weather and air behave as one physical system — every element affecting every surface consistently — never weather as a decorative filter over a dry, still world.

## The master rule: cause must affect surfaces

Weather is not an overlay. If it rains, the ground is wet, clothes darken, windows fog and drip, puddles reflect, hair clings. If wind blows, hair, cloth, trees, dust and water all agree on one direction and one strength. If fog exists, distance disappears progressively, not uniformly. **State the cause, then list its effects on at least three surfaces.** One inconsistent element (dry pavement under rain, still trees in a storm) breaks the whole scene.

Master prompt pattern:
```
[weather cause] + [effect on ground] + [effect on people/clothing] + [effect on air/light] + [effect on distant background]
```
Example: `steady rain, asphalt dark and reflective with rippled puddles, coats darkened and hair clinging, drips falling from the awning edge, streetlights halating in the wet air, buildings across the street softened by rain haze`

---

## 1. Times of day

### Morning (sunrise → mid-morning)
- Light: low sun from the east, long shadows, warm on lit faces but ambient still cool — shadows read blue-grey; light strengthens and whitens noticeably across a single long scene.
- Air: mist in low ground and over water (cold air drainage), dew on grass/cars/benches, frost in winter.
- Behaviour cues: condensation on windows, breath visible in cold air, long wet-look shadows on damp ground.
- Prompt-ready: `early morning, low warm sun with long blue-grey shadows, mist sitting in the low ground, dew on the parked cars, breath visible in the cold air`

### Midday / afternoon
- Light: high sun, short shadows, hard contrast; overhead sun flattens faces (eye sockets shadow) — real midday footage looks *worse*, not cinematic. Overcast midday is the honest default for much real-world content: even, soft, shadowless-ish, true colours.
- Heat: shimmer above roads/roofs in hot climates, harsh specular on cars and glass.
- Prompt-ready: `harsh midday sun, short hard shadows, heat shimmer above the road, flat bright light with squinting subjects` / `overcast afternoon, soft even light, minimal shadows, true colours, flat grey sky`

### Evening (late afternoon → sunset)
- Light drops and warms progressively; shadows lengthen and soften; windows and streetlights begin to compete with daylight — the mixed-light hour: sky still lit, ground in shade, artificial lights on.
- Prompt-ready: `late evening, sun below the rooftops, sky still bright while the street is in shade, windows and streetlights switching on, long soft shadows`

### Golden hour
- The hour after sunrise / before sunset: low warm directional light, long shadows, rim light on hair/edges, sky gradient warm-to-cool opposite the sun.
- **Use sparingly** — it is becoming a cliché tell when every scene is golden. Real trips, vlogs and workdays are mostly NOT golden hour (see travel module). When used: keep the sun's position consistent across every shadow and reflection, and let unlit sides fall genuinely dark/cool.
- Prompt-ready: `golden hour, low sun from frame left raking across the scene, long shadows, warm rims on edges, shadow sides falling cool and dark`

### Blue hour
- The twilight window after sunset / before sunrise: sky deep blue, no direct sun, ambient soft and directionless-blue, while artificial lights (windows, streetlights, signs) glow warm and dominate. The warm/cool contrast is the whole look.
- Prompt-ready: `blue hour, deep blue ambient twilight, no direct sunlight, warm windows and streetlights glowing against the cool scene, sky darkest overhead fading at the horizon`

### Night
- Light exists only where sources are: streetlights make pools with dark gaps between; windows, signs, headlights are the scene's lights and must cast/reflect accordingly. Sky is rarely true black in cities (light pollution glow, orange-grey).
- Camera behaviour changes: higher ISO noise, slower shutter motion blur on moving people/cars, headlight streaks only with genuinely long exposures.
- Prompt-ready: `city night, pools of streetlight with dark gaps between, warm windows and lit signs as the only sources, light-pollution glow in the sky, grainy high-ISO look, motion blur on passing pedestrians`

## 2. Fog, mist and haze

- **Physics:** Fog scatters light — contrast and saturation fall with distance in a smooth gradient; near objects stay almost normal, mid-distance softens, far objects vanish into the fog colour (which is the light colour: white-grey in day, orange-tinted near city lights at night).
- Fog is not uniform: it layers in valleys and over water, thins over rises, drifts slowly; headlights and streetlights form visible cones/halos in it.
- Mist (thinner) reveals layered silhouettes — use it for depth: each ridge/row of buildings a paler step.
- **Ban:** uniform white overlay at one opacity across all depths; fog indoors-scale scenes with crisp distant detail.
- Prompt-ready: `ground fog lying in layers, near fence crisp, mid-distance trees softened, far ridge vanished into white-grey, fog thinner over the rise, streetlight halos glowing in the damp air`

## 3. Rain and thunderstorms

- **Ground effects (mandatory):** asphalt/pavement darkens several shades and turns reflective; puddles form in lows with rain-rippled surfaces; reflections of signs/lights appear in wet ground *broken by ripples and texture*; drips fall from roofs, awnings, umbrellas, chins; splashes where drops strike.
- **People effects:** coats darken where wet, hair clings and darkens, umbrellas tilt into the wind-driven rain angle, pedestrians hurry, collars up; wet shoes and trouser hems.
- **Air/light effects:** rain streaks visible against dark backgrounds and in light beams; distance softens (rain haze); storm light is grey-green and flat, with sudden lightning changes (a flash frame + everything's shadow direction from the strike) only in genuine storm scenes.
- **Thunderstorm specifics:** wind gusts arrive before rain; trees thrash in one gust direction; rain angle slants with the wind; debris moves along the ground; standing water flows toward drains.
- **After rain:** dripping continues from trees/roofs, ground stays mirror-wet while sky clears, low sun on wet surfaces = extreme glare and long reflections.
- Prompt-ready: `heavy rain slanting with the wind, asphalt mirror-dark with rippled puddles reflecting the signs, drips falling from the awning, coats soaked dark and hair clinging, grey-green storm light, far side of the street lost in rain haze`

## 4. Snowfall

- **Falling snow:** flakes vary in size, fall slower than rain with drifting/fluttering paths (never straight lines at uniform speed), accumulate on upward surfaces *while it falls* — shoulders, hats, parked cars, branches; visibility falls with distance like fog.
- **Air/light:** snowfall light is flat, bright, directionless (cloud + ground bounce); sound-damped world reads visually quieter — fewer people, slower movement.
- **Ground truth:** fresh snow on top of everything horizontal; footprints and tyre tracks compress to darker lines; ploughed edges and slush (grey-brown) at kerbs and crossings; icicles under eaves and drips at midday melt.
- Prompt-ready: `steady snowfall, flakes drifting and fluttering at varied sizes, snow accumulating on shoulders, cars and branches, flat bright directionless light, footprints compressed dark in the fresh cover, distance fading into white`

## 5. Dust and wind

- **One wind direction — the consistency law.** Hair, clothing, flags, trees, grass, dust, rain angle, smoke, water surface: ALL must agree on direction and relative strength. A flag flying left while hair blows right is an instant tell. Prompt the agreement explicitly: `strong wind from frame right — hair, coats, flags, tree crowns and dust all streaming the same way`.
- **Wind strength ladder:** light (hair strands, leaf flutter, flag hangs mostly) · moderate (clothes flap, small branches sway, flags extended) · strong (whole trees bend, people lean, dust sheets move along the ground, umbrellas fail) · storm (debris airborne, rain near-horizontal). Pick ONE rung; every element performs at that rung.
- **Dust behaviour:** dust lifts from dry ground in gusts, travels in sheets and eddies (swirls behind obstacles/buildings), coats surfaces on the windward side, hazes the air downwind; dust devils rotate. In sand/desert wind, see natural.md §3 (dune slip faces, sand tails).
- **Calm is also a state:** smoke rising vertically, mirror water, still flags — prompt stillness explicitly or models add random motion.
- Prompt-ready: `moderate wind from the west, flags extended, coat hems and hair streaming east, small branches swaying, dust sheets skimming the dry ground and eddying behind the wall`

## 6. Humidity

- **Signs:** condensation on windows/mirrors/cold drinks, fogged glasses when entering from cold, hazy soft distance even without fog (moisture in air), hair frizzing, clothes clinging, wet-look sheen on skin, mould/mildew traces in shaded corners of buildings, lush moss on walls and roofs in persistently humid climates.
- **Light:** humid air softens sunlight (a bright haze around the sun), sunsets diffuse; after rain in heat, steam/mist rises off hot ground and roofs.
- Prompt-ready: `humid evening, condensation fogging the shop windows, hair frizzing, shirts clinging, bright haze around the low sun, mist rising off the hot wet road`

## 7. Atmospheric perspective (the depth law)

- Distant objects lose **contrast first, then saturation, then sharpness**, and shift toward the colour of the air (blue-grey by day, warm near sunset haze, grey in rain/fog).
- Apply it as a gradient across the frame in every exterior: foreground full contrast/colour → midground slightly lifted blacks → background pale and merged with sky at the horizon.
- Altitude/aerial scenes: the same law operates inside the frame by range (see aerial.md).
- **Ban:** distant mountains as saturated and crisp as the foreground; cut-out skylines with hard contrast at 20 km.
- Prompt-ready: `atmospheric perspective, foreground rocks full contrast, midground ridge softer and greyer, far range pale blue and low contrast merging into the sky`

## 8. Seasonal change

- **Vegetation:** spring (fresh bright green, blossom on specific species for a short window, bare branches on late species) · summer (deep green, dense canopy, dry grass gold in hot climates) · autumn (colour change is species-by-species and patchy — one tree turned, neighbour still green; leaf fall accumulates under trees) · winter (bare deciduous, low sun all day, evergreen dark).
- **Light:** sun angle and day length change — winter noon looks like summer evening; summer dawn is early and bright.
- **Ground:** mud in spring/autumn wet seasons, dust in dry summer, leaf litter in autumn, frost patterns on shaded ground in winter mornings.
- **Human layer:** clothing weight, heating/cooling evidence (open windows vs condensation), seasonal goods in markets — the season must agree across vegetation, light, ground AND people.
- Prompt-ready: `late autumn, one maple fully turned orange beside a still-green oak, leaf litter banked under the trees, low sun at midday, people in coats, condensation on the café windows`

## 9. Environmental aging

- **The rule:** Everything outdoors is somewhere in a decay curve. New things are the exception and must look *deliberately* new (fresh paint edges, clean construction finish).
- **Processes to prompt:** UV fading (south-facing paint/signs fade fastest), rain streaking below ledges and fixings (runs DOWN), rust weep from bolts and railings, pollution soiling (sheltered areas dirtier, rain-washed areas cleaner), biological growth (algae in damp shade, moss on north faces, weeds in joints), mechanical wear (polish where hands/tyres pass, erosion at steps and thresholds).
- **Age must be uneven:** a building's sheltered corner ages differently from its washed face; one sign fades, its newer neighbour doesn't. Uniform "grunge overlay" = fake.
- See urban.md and indoor.md entropy checklists for per-location aging traces.

## Weather & atmosphere QC checklist (run before shipping)

□ Weather cause stated AND its effects listed on ground, people and air (≥3 surfaces)
□ ONE wind direction agreed by hair, cloth, flags, trees, dust, rain angle, smoke
□ Wind strength consistent — every element performs at the same rung
□ Wet world is wet everywhere (ground, clothes, windows) — no dry surfaces in rain
□ Fog/haze applied as a distance gradient, not a uniform overlay
□ Time of day: sun position, shadow length and sky colour all agree
□ Artificial lights switch on at the right hour (evening/blue hour/night)
□ Atmospheric perspective: distance = less contrast, less saturation, softer, air-coloured
□ Season agrees across vegetation, light angle, ground state and clothing
□ Aging uneven and process-driven (streaks run down, growth in damp shade, fade on sun faces)
