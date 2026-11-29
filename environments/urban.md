# Urban Environments — URI Module

> Purpose: Make generated cities, streets and towers obey real urban geometry, materials, light and entropy — never the clean, uniform, empty "AI city."

## The method (applies to every setting below)

- **Three planes, always.** Foreground obstruction that puts the camera *inside* the scene (dark lamp post edge, building corner, out-of-focus passing silhouette, rain-specked glass) → midground where the subject interacts → background losing contrast, detail and saturation progressively into haze. Separate planes by contrast and colour; grey-on-grey planes bleed together and read fake.
- **Physical contact.** Everything with weight compresses, displaces and casts a contact shadow: tyres flatten slightly at the contact patch, pedestrians' feet meet the pavement (no floating, no sliding), a parked car's shadow darkens the kerb beneath it.
- **Cause and effect.** Every light and weather element must change surfaces: sun casts one consistent shadow direction; neon reflects in wet asphalt broken by ripples; a lit shop window spills light onto the pavement in front of it only.
- **Entropy pass.** Add **3–5 specific mundane traces** to every location (checklists below). Models never volunteer them; prompt them.
- **Signage rule.** Models garble text. Keep signage small, distant, blurred, or a single short verified word. Never hero-frame invented long text; if text matters, composite it in post.

---

## 1. Modern cities (contemporary downtown / business districts)

- **Geometry:** Towers of *different* heights, eras and setbacks occluding each other; street walls are not continuous — gaps for side streets, plazas, loading bays. Podium + tower massing is common. Glass curtain walls interrupted by spandrel bands and mechanical floors.
- **Materials:** Glass with varied reflectivity (some panels mirror-bright, some matte, some replaced panels a slightly different tint), aluminium composite panels, stone cladding at street level, concrete with formwork lines.
- **Lighting:** Mixed sources at street level — daylight from one sun direction + shopfront spill + office windows lit in a *random subset* of floors. Night: sodium/LED streetlights (state one colour temperature per source type), lit windows in irregular patches, never every window.
- **Spatial organisation:** Wide pavements with furniture zones (bins, bike racks, planters) along the kerb line, building entrances recessed, service access hidden at rear lanes.
- **Entropy checklist:** □ replaced glass panel in a different tint □ one tower floor dark while neighbours are lit □ banner/flag faded on one side □ chewing-gum speckle and staining on pavement near entrances □ delivery scooter parked half on the pavement □ window-cleaning cradle parked on one roof.

Prompt-ready: `downtown street canyon, towers of different eras and heights occluding each other, one replaced glass panel a different tint, random subset of office windows lit, pavement stained near the entrance, delivery scooter parked at the kerb`

## 2. Old / historical cities and streets

- **Geometry:** Narrow, non-parallel streets; buildings lean into slightly different verticals; rooflines step and sag; street widths vary along their length; additions and infill from different centuries side by side.
- **Materials:** Stone and brick with mortar erosion, limewash remnants, timber shutters, roof tiles in mixed batches (repairs in newer tile), cobbles/setts worn smooth in the wheel tracks and rough between them.
- **Lighting:** Deep shadow in narrow lanes even at midday; warm light from small windows; single hanging lanterns; light pools rather than even coverage.
- **Spatial organisation:** Ground floors given to small shops and workshops with goods spilling out; upper floors residential — shutters, plants, laundry; street furniture accumulated, not designed as a set.
- **Entropy checklist:** □ patched plaster in mismatched paint □ shutters in three different states of repair □ cables stapled along a facade and sagging between buildings □ a doorway step worn concave in the middle □ weeds in the gutter and at wall bases □ satellite dishes and AC units added at random heights.

Prompt-ready: `old town lane, buildings of different centuries leaning at slightly different verticals, cobbles worn smooth in the wheel tracks, patched plaster in mismatched paint, laundry and shutters on upper floors, cables sagging between facades`

## 3. Roads, highways, intersections and traffic

- **Geometry:** Lanes have real widths and worn markings; intersections accumulate stop lines, turning pockets, pedestrian refuges, signal gantries. Highways: barriers, gantries, exit ramps with gore markings, hard shoulders with debris lines.
- **Materials:** Asphalt in patches of different ages (rectangular utility patches are darker/lighter than the surrounding surface), concrete expansion joints, faded thermoplastic markings, cat's eyes, oil staining in lane centres.
- **Lighting:** One sun angle across the whole frame — every vehicle shadow agrees. Night: headlight pools, streetlight spacing creates alternating bright/dark bands; brake lights cluster at queues.
- **Spatial organisation / traffic behaviour:** Vehicles travel **in lanes, with gaps** — platoons behind a slow vehicle, queues at red lights, one car mid-lane-change, a bus pulling out. Mixed vehicle ages, types and colours; never a uniform fleet of identical new cars.
- **Entropy checklist:** □ road markings worn away at the crossing where tyres scrub them □ rectangular patched asphalt □ litter and grit collected along the central reservation and gutters □ one vehicle with a mismatched replacement door/panel □ tyre marks near the junction □ a traffic cone left behind after roadworks.

Prompt-ready: `multi-lane intersection at rush hour, vehicles queued in lanes with uneven gaps, one older hatchback with a mismatched door, rectangular patched asphalt, lane markings worn at the crossing, all shadows falling the same direction`

## 4. Residential neighbourhoods

- **Geometry:** Repetition WITH variation — same house type, different states. Front setbacks vary slightly; extensions, porches and loft conversions break rooflines; fences and hedges at different heights.
- **Materials:** Brick/render/roof tile palettes shared across a street but aged differently per house; uPVC windows replacing originals on some houses only.
- **Lighting:** Quiet streets: few lit windows in the evening, porch lights on some houses, streetlights at wide spacing. Daytime: gardens and cars dominate the light behaviour (gloss paint, glass).
- **Spatial organisation:** Cars parked on street and driveways (some drives converted from front gardens), bins out on collection day, children's bikes, satellite dishes.
- **Entropy checklist:** □ one garden overgrown, the next manicured □ wheelie bins at the kerb □ a skip or building materials on one driveway □ net curtains in some windows, blinds in others □ moss on north-facing roofs □ a car under a cover.

Prompt-ready: `quiet residential street, same house type in different states of repair, one overgrown garden beside a manicured one, wheelie bins at the kerb, cars of mixed ages on driveways, moss on the north-facing roofs`

## 5. Commercial districts, markets and shopping streets

- **Geometry:** Ground-floor retail with signage bands at multiple heights and ages; upper floors older and quieter; arcades and side alleys breaking the frontage; A-boards and displays narrowing the pavement.
- **Materials:** Shopfronts in every material era — Victorian timber, 1960s tile, modern aluminium/glass; market stalls: tarpaulin, crates, folding tables, handwritten price cards (keep text small/blurred per signage rule).
- **Lighting:** Each shop spills its own colour temperature onto the pavement — warm bakery, cold phone shop, neon takeaway — creating a patchwork, not a uniform glow.
- **Spatial organisation:** Crowds flow in streams with eddies around stalls and buskers; queues form at popular stalls; goods stacked in front of shops; delivery trolleys mid-aisle.
- **Entropy checklist:** □ one shuttered unit with a faded sign among open shops □ cardboard flattened and stacked behind a stall □ crates and a hand-truck by a service door □ posters layered and half-torn on a hoarding □ puddle reflecting one neon sign, broken by ripples □ prices/cards at stalls kept small and out of focus.

Prompt-ready: `busy shopping street, shopfronts from different decades side by side, each spilling its own colour of light onto the pavement, one shuttered unit with a faded sign, crowds flowing around stalls, half-torn posters on a hoarding`

## 6. Skyscrapers and towers — the varied-windows rule

**The single biggest skyscraper tell is uniform windows.** A real tower is a record of hundreds of independent occupants:

- **Windows must vary:** some lit, some dark, some curtained, some with blinds half-down, some open, some with AC units or plants visible, a few with objects against the glass. Prompt: `windows all different — some lit warm, some dark, some curtained, blinds at different heights, a few open, AC units and plants visible in some`.
- **Geometry:** Mixed setbacks and step-backs; a distinct mechanical/plant floor band (louvred, windowless or differently glazed) roughly every 20–30 floors; crown/lighting feature on some towers only; podium at the base.
- **Materials:** Curtain-wall glass with per-panel reflectivity variation; stone/metal cladding panels with weathering streaks running DOWN from ledges and fixings; sheltered areas under overhangs stay dirtier (rain-washed areas cleaner).
- **Lighting:** Day — one sun, reflections consistent across the facade, neighbouring towers reflected in glass. Night — lit windows in irregular clusters (whole floors dark, single offices lit late), aviation warning lights on the tallest structures only.
- **Context:** A tower never stands alone in a render-void — neighbouring buildings of different eras and heights occlude its base; streets, traffic and smaller buildings give scale at the bottom.
- **Entropy checklist:** □ pollution streaks below sills and ledges □ one floor's windows replaced with a different tint □ window-cleaning gondola or parked cradle □ a banner or flag on one facade □ rooftop plant: vents, tanks, antennae, railing (see §7).

## 7. Rooftops and balconies

- **Geometry:** Roofs are working surfaces, not clean caps: parapets, plant rooms, lift overruns, vents, ducts, water tanks, antennae, solar panels at *varied* angles, safety rails, access hatches.
- **Materials:** Felt/bitumen with patched repairs, gravel ballast, stained concrete, rust streaks below metal plant, puddling in low spots after rain.
- **Balconies:** Each one different — plants, drying laundry, stored boxes, a bicycle, outdoor furniture, privacy screens; some bare. Railings cast real shadows; undersides stained.
- **Lighting:** Rooftops catch the sky's light first/last; plant casts long shadows at low sun; balcony interiors are in shade when the facade is sunlit.
- **Entropy checklist:** □ patched roofing in a different material □ puddle in a roof low spot □ rust streak under a vent □ one balcony crowded with plants, the next empty □ satellite dishes clustered at varied angles.

Prompt-ready: `rooftop with water tank, vents and ducts, patched felt roofing, a puddle in the low corner, rust streaks below the plant housing, solar panels at slightly different angles`

## 8. Construction sites

- **Geometry:** Scaffolding with debris netting, tower cranes (jib direction consistent with wind/load logic), hoarding at the boundary, partially built structure showing floor plates, columns and formwork at different stages per floor.
- **Materials:** Raw concrete with tie holes and pour lines, exposed rebar capped or rusting, stacked blocks and pallets wrapped in plastic, plywood hoarding with layered posters.
- **Lighting:** Harsh work lights on stands after dark, dust in light beams; daytime — raw materials read flat and dusty, nothing is clean.
- **Spatial organisation:** Material stacks near the crane's reach, site cabins, a mud track from gate to work area, wheel-wash or mud carried onto the road outside the gate.
- **Entropy checklist:** □ mud tracked out of the gate onto the road □ torn debris netting flapping on one scaffold bay □ puddles in excavations □ one crane working, one parked and weathervaned □ stacked pallets, some broken □ dust coating on neighbouring parked cars.

Prompt-ready: `active construction site, scaffolding with torn debris netting, tower crane mid-slew, raw concrete floor plates with formwork tie holes, mud tracked out of the site gate, puddles in the excavation`

## 9. Parking areas

- **Geometry:** Bay markings worn unevenly; ramps, speed bumps, kerbs with tyre scuffs; surface parking has drainage falls and puddle spots; multi-storey: low ceilings, columns, ramp spirals, painted level colours.
- **Materials:** Asphalt/concrete with oil stains concentrated in bay centres, tyre-polish arcs at turning points, faded line paint, patched potholes.
- **Lighting:** Multi-storey — fluorescent/LED strips with one tube flickering or dead, daylight only at the open edges; surface — streetlight pools with dark gaps between.
- **Spatial organisation:** Cars of mixed age/colour parked with varied alignment (one reversed in, one over the line); a shopping trolley abandoned; a motorcycle section; EV chargers on a few bays only.
- **Entropy checklist:** □ oil stain in the centre of empty bays □ one car with a flat tyre or on a jack □ leaves and litter collected in the corners □ a trolley left between cars □ faded bay numbers (keep text small/blurred).

Prompt-ready: `multi-storey car park, mixed-age cars parked at slightly varied angles, oil stains in the empty bays, one fluorescent tube dead, daylight only at the open edges, a shopping trolley left between cars`

## 10. Public transport

- **Geometry:** Bus stops (pole, shelter, timetable case), tram/light-rail tracks embedded with worn road surface around them, metro entrances with stairs/escalators descending, taxi ranks, bike-share docks with uneven occupancy.
- **Materials:** Shelter glass scratched and poster-covered, bench metal worn shiny at seat edges, platform tactile paving, track ballast or embedded rail with polished rail heads.
- **Lighting:** Station canopies create a hard light boundary — bright under the canopy, dark beyond; vehicle interiors lit warmer/cooler than the street, visible through windows.
- **Behaviour:** Queues form at the stop's front marker; a bus pulls in at an angle and kneels; passengers cluster at doors; one person running for a departing bus. Vehicles show route wear — dirty lower panels, advert panels of different ages.
- **Entropy checklist:** □ timetable case with a faded, curling notice □ shelter glass etched with scratches □ litter trapped behind the bench □ one bike-share dock empty, neighbours full □ bus with dirt gradient up its lower panels.

Prompt-ready: `city bus stop at dusk, small queue at the front marker, shelter glass scratched with a faded curling timetable, bus pulling in with dirt along its lower panels, warm interior light through its windows`

## 11. Urban infrastructure

- **Elements:** Substations behind fencing, ventilation grilles, telecom cabinets (often stickered/graffitied), CCTV poles, traffic signal boxes, drain covers and gullies, utility markers, lamp posts of successive generations on the same street, overhead wires in older districts.
- **Geometry/materials:** Galvanised metal weathering to dull grey, rust weep at bolts and bases, concrete plinths stained, access covers in mismatched ironwork patterns.
- **Lighting:** Infrastructure is mostly unlit and reads as silhouette at night except signal aspects (red/amber/green — one state at a time, consistent for all approaches in frame).
- **Entropy checklist:** □ cabinet door stickered and peeling □ rust streak from a pole base □ one lamp post of a newer design among older ones □ weeds around a substation fence □ a drain cover pattern different from its neighbour.

## Urban QC checklist (run before shipping)

□ Foreground obstruction present; three planes separated by contrast/colour
□ Tower windows varied (lit/dark/curtained/open/AC) — zero uniform grids
□ One sun direction; every shadow in frame agrees
□ Traffic in lanes with gaps and queues; mixed vehicle ages
□ Signage small/distant/blurred — no hero-frame invented text
□ 3–5 entropy traces placed (checklists above), none centre-frame staged
□ Buildings of different eras/heights occlude each other; no tower alone in a void
□ Feet, tyres and furniture all make contact with contact shadows
