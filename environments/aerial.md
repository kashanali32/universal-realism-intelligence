# Aerial & Drone Environments — URI Module

> Purpose: Make generated aerials move and look like a real aircraft flew them — inertia, haze, one sun, and a ground that was built by people over time — never the weightless perfect-grid city render.

## Core physics of real drone footage

A drone is a light aircraft in moving air. Every aerial shot must obey:

- **Inertia.** The drone has mass: it accelerates into a move and decelerates out of it. Speed changes are curves, never step changes. Prompt: `drone accelerates gradually into the move and eases out, no instant starts or stops`.
- **Banking.** Turns are banked — the horizon tilts into the turn and the frame yaws around a curved path, not a pivot. Orbit shots keep the subject centred by continuous small corrections, not a mathematically perfect circle.
- **Acceleration curves.** Forward flight pitches the camera platform nose-down slightly; climbing/descending changes the pitch and the parallax rate. Vertical reveals (rising to expose a skyline) slow as they rise.
- **Wind buffeting.** Small, irregular disturbances ride on top of the smooth path — strongest in gusts, near buildings (rotor wash off facades), and at ridge lines. Prompt: `smooth flight path with small irregular wind buffeting, occasional micro-corrections in yaw`.
- **Gimbal grammar.** The gimbal stabilises pitch/roll but not perfectly: fast pans show slight lag and overshoot; tilt moves are slower than the flight and often chase the subject a beat late.
- **No instant reversals.** A real drone never flips direction 180° in a frame. Direction changes are wide arcs with speed bleed.

**Motion ban-list for aerials:** floating through walls/roofs · pivot turns on the spot at speed · constant speed from frame one · perfectly level horizon through a hard turn · zooming like a lens while also dollying (pick one — most drones have fixed focal length; apparent zoom = flying closer).

## The look of the real ground from the air

- **Haze increases with distance.** Atmosphere sits between camera and ground: contrast, saturation and sharpness fall with range; distant terrain shifts blue-grey. At altitude this applies *within* the frame — far side of a city is paler than the near side. Prompt: `atmospheric haze thickening with distance, far side of the city paler and lower contrast`.
- **One sun angle for every shadow.** All shadows in frame — buildings, trees, vehicles, clouds' shadows — fall in one direction with one length set by time of day. Long shadows at morning/evening; near-invisible at noon. A single inconsistent shadow breaks the whole aerial.
- **Varied roofscapes.** Roofs are the city's real face from above: plant rooms, lift overruns, water tanks, vents, ducts, AC units, antennae, patched roofing in different materials, solar panels at varied angles, gravel ballast, puddles in low corners, occasional rooftop gardens/terraces. No two adjacent roofs identical. (Detail in urban.md §7.)
- **No repeating identical blocks.** Real districts accrete: buildings of different eras, heights, footprints and roof states occlude and interrupt each other; streets curve, kink and dead-end. A perfect grid of identical towers = render. Even in genuinely gridded cities, rooftops and infill vary block by block.
- **Traffic behaves.** Vehicles move in lanes, in one direction per carriageway, with gaps and platoons; queues form at lights and junctions and discharge in waves; parked cars line kerbs in mixed colours/ages; a bus or truck is visibly larger and slower to accelerate. From altitude, traffic is streams with pulses — never evenly spaced identical dots.
- **Vegetation from above** clumps by water and soil (see natural.md): green follows drainage lines and parks, not a uniform carpet; tree canopies are irregular blobs of varied size/colour, with shadows.

## Altitude behaviour — pick an altitude and keep its consequences

| Altitude band | What it looks like | Camera behaviour |
|---|---|---|
| **Low (5–30 m)** | Rooftops and facades both visible; strong parallax between near/far objects; people and cars individually readable | Buffeting most visible; obstacle-avoidance path wobbles; fast ground passage — speed feels high |
| **Medium (30–120 m)** | District scale: streets, blocks, roofscapes readable; people become dots; traffic patterns visible | The classic drone band; banking and inertia read clearly; haze mild |
| **High (120–400 m+)** | City/landscape pattern scale: road networks, rivers, field patchwork; individual buildings merge into texture | Movement feels slow even at speed; haze strong; cloud shadows drift across the ground; curvature never visible at drone heights — horizon stays flat |

Rules: parallax rate must match altitude (low = fast near-ground streaking; high = slow drift). Detail falls off with altitude — at 300 m you cannot read shop signs or faces. Keep the stated altitude, subject size and detail level in agreement.

## Shot types

### 1. High-altitude city view
- Slow forward push or gentle arc over a district; skyline layered by haze — near towers detailed, far towers silhouettes in blue-grey.
- Traffic as pulsing streams on arterials; one sun angle; cloud shadows may drift across districts (and must agree with the sky's clouds).
- Prompt-ready: `high drone view over a mixed-era city district, varied roofscapes with tanks and plant, traffic pulsing in lanes below, haze thickening toward the far skyline, all shadows falling one way, slow forward drift with gentle banking`

### 2. Low-altitude architectural flyover
- Skims rooftops/parapets or slides along a facade: parapet details, plant, stained cladding pass close in the foreground (parallax anchor), subject building revealed by motion, not by a cut.
- Buffeting and micro yaw corrections most evident here; a gimbal tilt chases the subject.
- Keep clearance logic: the path curves around obstacles — never through a neighbouring tower.
- Prompt-ready: `low drone flyover along a tower facade, rooftop plant and parapets passing close in the foreground, slight wind buffeting and yaw micro-corrections, varied windows and stained cladding panels, neighbouring towers occluding the base`

### 3. Coastal aerial
- Shoreline geometry leads: the camera follows the coast's curve (banked), surf breaking in lines parallel to shore with irregular foam (see natural.md §4), wet sand darker than dry, headlands occluding bays.
- Water colour grades with depth — pale over sand, dark over reef/deep; boats leave V wakes that spread and fade; a harbour has moored boats in rows with varied headings in marinas, anchored boats all swung to the same wind/tide direction.
- Prompt-ready: `drone tracking a curved coastline, banked into the turn, surf lines breaking parallel to shore, wet sand dark below the waterline, water grading from pale over sand to deep blue offshore, one boat wake spreading and fading`

### 4. Landscape exploration
- Terrain-following: the drone rises and falls with the land's contours (or holds altitude and lets the ground fall away — pick one and keep it); rivers/valleys used as leading lines; reveal moves crest a ridge slowly, exposing the next valley with haze layering.
- Vegetation and geology obey natural.md rules from above: clumped green along water, scree fans, snow in shaded gullies.
- Prompt-ready: `drone following a river valley, rising gradually with the terrain, forest clumped along the water and thinning on the ridges, scree fans below the cliffs, farther ranges fading into haze, one sun angle across the whole frame`

### 5. Urban traffic observation (top-down and oblique)
- Near-top-down is legitimate for traffic studies, but even here: vehicles vary in size/colour, gaps are uneven, shadows fall one way, lane markings are worn, and the frame edges cut buildings whose roofs differ.
- Oblique traffic shots: queues at lights, a bus pulling out, one lane faster than the other; brake-light clusters at the queue tail.
- Prompt-ready: `oblique aerial of a city junction, traffic queued in uneven platoons at the lights, mixed vehicle sizes and colours, worn lane markings, long shadows from one low sun, varied rooftops at the frame edges`

## Aerial QC checklist (run before shipping)

□ Movement has inertia: eased starts/stops, banked turns, no instant reversals
□ Small irregular buffeting/micro-corrections on the path (not robotic smoothness)
□ Haze increases with distance inside the frame
□ ONE sun angle — every shadow in frame agrees in direction and length
□ Roofscapes varied: plant, tanks, patches, panels at varied angles
□ No repeating identical blocks; mixed eras/heights occlude each other
□ Traffic in lanes with gaps, platoons and queues; mixed vehicle sizes
□ Altitude, subject size, detail level and parallax rate all agree
□ No through-wall flight paths; clearance around obstacles is plausible
