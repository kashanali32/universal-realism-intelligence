# Natural Environments — URI Module

> Purpose: Make generated nature obey physics and randomness — water that flows downhill, vegetation that grows in clumps and gaps, geology that explains the landform — never the uniform, repeating, wallpaper landscape.

## The method (applies to every environment below)

- **Randomness is structured, not uniform.** Real nature clumps: vegetation grows where water, soil and light allow — dense in hollows, absent on rock, thinning with altitude/exposure. AI's default (evenly spaced identical trees/rocks/blades) is the #1 nature tell. Prompt *distribution*: `trees clustered in the gully, sparse on the ridge, none on the rock face`.
- **Every landform has a cause.** Valleys are cut by water, dunes are built by wind from one direction, beaches sort pebbles by size. If the process isn't stated, the model invents a plausible-looking but causeless shape. Name the process.
- **Water always obeys gravity and reflects the sky.** It flows downhill, pools in lows, speeds up in narrows, foams where it strikes obstacles, and its colour is sky + depth + bottom — never a flat blue decal.
- **Scale needs cues.** Nature has no built-in ruler: add a figure, a tree of known size, a path, fence, or building at the right distance, and use atmospheric perspective (distant = lower contrast, bluer, softer) to sell depth.
- **Three planes outdoors too.** Foreground (grass heads, rock edge, branch) → midground subject terrain → background ranges fading into haze. Flat midday light gives no layering cues — prefer low sun, side light, or broken cloud.

---

## 1. Mountains

- **What AI gets wrong:** Identical jagged peaks in a row; snow on all faces equally; no treeline logic (trees to the summit or none at all); scree and rock texture repeated like wallpaper; scale-less "epic" ridges with nothing to measure against.
- **Physical rules:**
  - Vegetation thins with altitude in order: forest → stunted shrubs → alpine grass → bare rock → snow. State where the treeline sits.
  - Snow persists on shaded (pole-facing) slopes and in gullies; sun-facing slopes clear first. Snowline is ragged, not a straight band.
  - Rock strata tilt and fold consistently across a face; scree fans sit at the angle of repose (~30–35°) below cliffs, made of the same rock as the cliff above.
  - Valleys are V-shaped where rivers cut them, U-shaped where glaciers did; a stream or road in the valley floor gives scale.
  - Atmospheric perspective stacks ranges: nearest dark and detailed, each farther range paler and bluer.
- **Prompt-ready:** `mountain valley, treeline ending below stunted shrubs and bare rock, snow lingering only in shaded gullies, scree fan below the cliff, river and a small road in the valley floor for scale, farther ranges fading paler and bluer`

## 2. Forests

- **What AI gets wrong:** Trees as identical lollipops evenly spaced; a single green for all foliage; floor clean like a lawn; light evenly dappled everywhere; no dead wood.
- **Physical rules:**
  - Mixed ages and species: canopy trees, saplings in light gaps, standing dead trunks (snags), fallen logs in stages of decay.
  - Canopy is clumpy — crowns fill light gaps, so edges are irregular; trunks vary in girth and lean; some trees grow bent toward a past light gap.
  - Forest floor: leaf litter, ferns/moss where damp, bare earth on paths, fungi on dead wood; light reaches the floor in pools only where the canopy breaks.
  - Under-canopy light is green-shifted and dim; shafts of light only with mist/dust to reveal them, angled with the sun.
  - Edge behaviour: forest edge is denser and scrubbier than the interior (more light = more undergrowth).
- **Prompt-ready:** `mixed-age forest, canopy crowns irregular with light gaps, saplings and standing dead trunks, fallen log decaying on a leaf-litter floor, ferns in the damp hollow, pools of light only where the canopy breaks`

## 3. Deserts

- **What AI gets wrong:** Endless identical rippled dunes to the horizon; sand one flat orange; dunes with ripples on all faces regardless of wind; random cacti evenly spaced (in deserts that have none).
- **Physical rules:**
  - Dunes have a gentle windward slope and a steep slip face (~32–34°) on the lee side; ripple patterns run perpendicular to the wind on windward faces only. One wind = one consistent dune orientation across the whole scene.
  - Sand colour varies with mineral content and moisture — damp sand darker in hollows after rain; desert pavement (stone fields), dry lake beds (cracked polygonal mud) and rocky hamada are as common as sand seas.
  - Vegetation clings to drainage lines and rare water: shrubs in wadis, none on open dune fields; each shrub has a sand shadow tail on its lee side.
  - Heat shimmer distorts the horizon at midday; shadows are hard and short; the sky grades from pale at horizon to deep blue overhead.
- **Prompt-ready:** `sand sea with one consistent dune orientation, gentle windward slopes and steep slip faces, ripples only on windward sides, shrubs clustered along a dry wadi with sand tails behind them, cracked mud flat in the foreground`

## 4. Oceans and beaches

- **What AI gets wrong:** Waves as identical repeating scallops; foam patterns that tile; water one uniform turquoise; waves breaking in deep water or not breaking in the shallows; wet/dry sand boundary missing.
- **Physical rules:**
  - Waves shoal and break as depth decreases: swell lines approach roughly parallel to shore, steepen, break, and run up the beach as swash that then drains back — the swash zone is where foam lives, in irregular lace patterns that never repeat.
  - Water colour = sky reflection + depth + bottom: pale over sand in shallows, dark over rock/weed, green-grey under overcast. Whitecaps appear offshore only when wind is strong — and then flags, hair and trees must agree with that wind.
  - Beaches sort their material: coarse pebbles at the top of the beach, fine sand lower; a berm ridge at the high-tide line with a debris line (seaweed, driftwood, shells) along it.
  - Rocks in the surf zone are wet and dark below the splash line, with white water bursting on the windward side and a calmer lee.
  - Tides matter: exposed rock pools and wide wet sand at low tide; waves at the cliff base at high tide. Pick one state and keep everything consistent with it.
- **Prompt-ready:** `surf beach at low tide, swell lines breaking in the shallows with irregular foam lace in the swash zone, wet sand mirror-dark below the waterline, debris line of seaweed and driftwood at the high-tide berm, pale water over sand darkening over the reef`

## 5. Rivers and waterfalls

- **What AI gets wrong:** Water flowing uphill or across slopes; waterfalls as smooth glass sheets; rivers the same width and speed everywhere; foam appearing randomly instead of at obstacles.
- **Physical rules:**
  - Rivers narrow and speed up at constrictions, widen and slow in pools; the outside of a bend is deep and eroded, the inside deposits a point bar of gravel. Banks show the waterline: wet band, debris line at flood height.
  - Rapids and white water form where the bed is shallow/rocky; smooth glassy tongues where water accelerates into a drop; foam collects in eddies behind boulders and along banks.
  - Waterfalls: water leaves the lip as a coherent sheet, breaks into strands and spray as it falls (more drop = more breakup), lands in a plunge pool with outward-flowing foam and mist that wets the surrounding rock and vegetation. Rock behind the falls is dark and algae-stained.
  - Reflections only in slow water; fast water shows broken, streaked highlights aligned with flow.
  - Colour follows the catchment: peat-brown in moorland, milky turquoise with glacial flour, clear over gravel in lowland streams.
- **Prompt-ready:** `river bending through a gorge, deep eroded outer bank and gravel point bar inside the bend, white water over the shallow rocky section, foam collecting in the eddy behind a boulder, debris line marking flood height on the bank`

## 6. Lakes

- **What AI gets wrong:** Mirror reflections in wind; reflections that don't match the shoreline objects; uniform depth colour to the shore's edge.
- **Physical rules:**
  - Calm water reflects accurately but *slightly darkened and softened* vs the real object; any breeze breaks the reflection into vertical streaks first (reflections smear vertically, never horizontally).
  - Shoreline has a waterline band: wet rock/sand, algae line, lapping marks; shallow edges show the bottom (weed beds, stones) grading to opaque depth colour.
  - Distant shore shows atmospheric perspective; floating matter (leaves, pollen film) collects on the lee shore.
- **Prompt-ready:** `mountain lake in light breeze, reflections smeared vertically and darkened, bottom visible through the shallows at the edge, algae waterline on the rocks, pollen film collected along the lee shore`

## 7. Grasslands

- **What AI gets wrong:** Grass as a uniform green carpet of identical blades; meadows with no bare ground, paths or variation; flowers evenly sprinkled like confetti.
- **Physical rules:**
  - Grass grows in tussocks and patches with bare or shorter ground between; colour varies with moisture — green in dips and along drainage lines, dry gold on rises in summer.
  - Flowers cluster by species in drifts where conditions suit them, not evenly; grazed areas are short, ungrazed rank and tall, often side by side across a fence line.
  - Wind moves grass in travelling waves from one direction; animal paths and vehicle tracks cut visible lines; scattered trees/bushes dot savanna with browse lines at animal head height.
  - Distant grassland reads as texture, not individual blades — detail must fall off with distance.
- **Prompt-ready:** `open grassland, tussocky patches with bare ground between, green along the drainage line and dry gold on the rise, flowers in species drifts, wind moving the grass in waves from one direction, a single animal path crossing the frame`

## 8. Agricultural environments

- **What AI gets wrong:** Crops as uniform texture to the horizon; fields without headlands, tracks or machinery logic; every field the same crop at the same stage.
- **Physical rules:**
  - Crops grow in rows with drill lines, tramlines (sprayer tracks) at regular intervals, and a headland (turning strip) at the field edge; growth varies with soil — weak patches on thin/dry ground, lush in hollows.
  - Neighbouring fields are at different stages: ploughed earth, emerging crop, full canopy, harvested stubble — a patchwork, with hedgerows/fences/ditches as boundaries.
  - Irrigation leaves evidence: pivot circles, wheel ruts, darker wet soil bands; livestock fields have gate-area mud, troughs, and grass worn near them.
  - Buildings are functional clusters: barn, silo, machinery shed, stacked bales (wrapped bales dotted in the field after harvest, not arranged in patterns).
- **Prompt-ready:** `farmland patchwork, drilled crop rows with tramlines and a bare headland, one weak patch on the thin soil, neighbouring field in stubble, hedgerow boundary, wrapped bales scattered in the harvested field`

## 9. Caves

- **What AI gets wrong:** Caves lit evenly like rooms; stalactites/stalagmites as identical cones evenly spaced; dry gleaming rock everywhere.
- **Physical rules:**
  - Light exists only from the entrance (falling off fast) or from carried/artificial sources with hard falloff — most of a cave is true black. Prompt the light source and let the rest go dark.
  - Formations grow where water drips: stalactites above, stalagmites below, columns where they meet; sizes vary with age and drip rate; flowstone sheets on walls along water paths. Floors have breakdown blocks, sediment banks, and pools with drip rings.
  - Surfaces near water are wet and reflective; dry passages are dusty matte. Cave air often carries visible mist in torch beams near entrances (temperature difference).
- **Prompt-ready:** `cave interior lit only by a single torch beam, formations clustered where water drips from the ceiling, wet reflective flowstone, breakdown blocks on the floor, darkness beyond the beam's falloff`

## 10. Snow and ice landscapes

- **What AI gets wrong:** Snow as flat white with blue shadows everywhere regardless of sky; identical sparkle texture; snow lying on steep faces and verticals where it can't rest; no tracks or disturbance.
- **Physical rules:**
  - Snow rests on horizontal/upward surfaces only; steep rock and vertical walls shed it. Wind strips exposed ridges (sastrugi — wind-carved ripples aligned to one wind direction) and loads lee slopes, building cornices overhanging lee edges.
  - Snow colour is sky colour: white in sun, blue-grey in shade under blue sky, grey under overcast; shadows on snow are soft and luminous (bounce light fills them).
  - Ice: lake ice shows cracks, trapped bubbles, pressure ridges; glacier ice is crevassed (crevasses run across flow direction), blue in depth, debris-covered near edges and the terminus (moraine).
  - Disturbance records everything: tracks, ski lines, sledge ruts persist; old snow is dirty near roads/settlements; fresh snowfall softens all edges and sits on branches, wires and fence tops.
- **Prompt-ready:** `snowfield after wind, sastrugi ripples aligned one way, snow stripped from the exposed ridge and loaded on the lee slope, an overhanging cornice, old tracks crossing the frame, rock faces bare where too steep for snow`

## 11. Tropical environments

- **What AI gets wrong:** Jungle as evenly dense green wall; palm trees evenly spaced on beaches; saturated postcard colour in all weather; no rot, mud or insects' evidence.
- **Physical rules:**
  - Rainforest is layered: emergent giants above a broken canopy, understorey palms and saplings in gaps, lianas and epiphytes ON other plants; the floor is dim, leaf-littered, with buttress roots and fungal decay — things grow on things.
  - Growth is opportunistic: a fallen tree creates a light gap filled with dense young growth; riverbanks and clearings are scrubbier and brighter.
  - Humidity shows: mist in valleys at dawn, condensation, wet-looking foliage after rain, mud on paths, mould/mildew on walls and wood near the forest edge.
  - Beaches: palms lean toward the light over the water (not evenly upright), coconuts and debris on the sand, vegetation line starts abruptly where salt spray allows.
- **Prompt-ready:** `rainforest interior, emergent trees above a broken canopy, lianas and epiphytes growing on trunks, buttress roots and decaying logs on a dim leaf-litter floor, dense young growth filling one light gap, dawn mist in the valley behind`

## Natural QC checklist (run before shipping)

□ Vegetation distributed by logic (water/soil/light), never evenly spaced
□ Water flows downhill, pools in lows, foams at obstacles, reflects the sky
□ Landform has a visible cause (river valley, wind dune, glacial trough)
□ Snow/vegetation/treeline respect altitude, aspect and steepness
□ One wind direction agreed by dunes, grass, trees, water surface
□ Scale cue present (figure, path, known-size tree, building)
□ Atmospheric perspective: distance = paler, bluer, softer, less contrast
□ Detail falls off with distance — no wallpaper texture to the horizon
