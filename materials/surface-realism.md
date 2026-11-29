# Surface Realism — How Real Materials Behave

*Purpose: give the agent a per-material behaviour block for every common surface — how it reflects, ages, and gets dirtied — plus the specific way AI generators fail each material, and a prompt-ready phrase that fixes it.*

**How to use:** find the material in the table, paste its behaviour phrase into the prompt, and check the output against its AI failure mode. Materials must never be uniform: real surfaces vary by zone, age, and exposure (see `physical-properties.md`).

## The behaviour blocks

### Glass
- **Real behaviour:** transparent AND reflective at once — reflection strength rises at grazing angles (Fresnel); shows what's behind it *dimmed*; edges catch light; accumulates fingerprints, smudges, dust film, and water spots; old glass has fine scratches and slightly wavy reflections.
- **AI failure:** either perfectly invisible (objects behind it un-dimmed) or a mirror; clean showroom glass in lived-in places; reflections that don't match the room.
- **Prompt phrase:** `glass with faint reflections of the room, slight smudges and fingerprints near the handle, what's behind it visible but dimmed, bright edge highlights`

### Metal
- **Real behaviour:** reflects its *environment*, not a generic shine — a kettle shows a stretched, warped room; brushed metal has directional grain; polished metal has sharp reflections; all metal dulls with oxidation, fingerprints, and water marks; edges wear brighter than faces.
- **AI failure:** one uniform chrome sheen on every metal object regardless of finish; reflections of nothing; plastic-looking "metal" with no environmental reflection.
- **Prompt phrase:** `brushed steel with fine directional grain, warped reflections of the actual room, fingerprints and water spots, edges worn slightly brighter`

### Wood
- **Real behaviour:** grain runs in one direction per piece and differs piece to piece; matte-to-satin sheen; darkens where hands touch it (door edges, railings), lightens in sun; scratches cross the grain visibly; joints, screws and end grain exist.
- **AI failure:** repeating wallpaper grain, grain flowing around corners impossibly, all boards identical, glossy plastic-wood.
- **Prompt phrase:** `wood with visible grain running along each board, every board slightly different, worn darker where hands touch, scratches across the grain, matte worn finish`

### Concrete
- **Real behaviour:** matte, porous, never uniform — formwork lines, tie holes, aggregate peeking through, water stains running down, patch repairs in different greys, cracks with dirt in them, efflorescence (white salt bloom) on damp walls.
- **AI failure:** smooth grey plastic, uniform texture, no staining, brutalist-postcard perfection.
- **Prompt phrase:** `weathered concrete, formwork lines and tie holes, water staining running down from ledges, patched repairs in mismatched grey, dirt settled in the cracks`

### Brick
- **Real behaviour:** every brick slightly different in size, colour and alignment; mortar recessed and eroded unevenly; bricks spall (faces flake off) with age; dark moisture band at ground level; white efflorescence patches.
- **AI failure:** perfect repeating brick wallpaper, identical bricks, mortar as printed lines, bricks bending around corners.
- **Prompt phrase:** `hand-laid brick, every brick slightly different in tone and alignment, eroded recessed mortar, damp dark band near the ground, a few spalled faces`

### Stone
- **Real behaviour:** heavy, matte, micro-varied; polished stone (marble/granite) shows deep reflections plus veining that is unique per slab; rough stone holds dirt in its pits and moss in shade; cut edges are sharper than weathered faces.
- **AI failure:** marble veining that repeats or melts; stone with fabric-like smoothness; no weight cues (no contact shadow, thin-looking slabs).
- **Prompt phrase:** `rough stone holding dirt in its pits, moss in the shaded joints, unique non-repeating veining, heavy contact shadow at its base`

### Plastic
- **Real behaviour:** smooth but not perfect — mould lines, slight texture, scratches that go white, UV yellowing on sun-exposed pieces, static dust cling, flex marks; cheap plastic warps slightly.
- **AI failure:** everything looks like the same generic plastic (the default AI material); no mould lines, no ageing, impossible gloss.
- **Prompt phrase:** `injection-moulded plastic with a faint mould line, fine scratches showing white, slightly yellowed on the sun side, dust clinging to it`

### Fabric / cloth
- **Real behaviour:** drapes under gravity, creases at joints and folds with soft shadow inside each fold; weave visible at close range; sheen differs by fibre (cotton matte, polyester shiny); fades unevenly, pills, collects lint and pet hair; lags behind the body when moving.
- **AI failure:** fabric with no drape logic, creases painted on randomly, cloth merging into skin/objects, uniform CG smoothness.
- **Prompt phrase:** `cotton fabric draping under gravity, creases at the elbows and waist with soft shadow in the folds, visible weave, slightly faded, lint and a few hairs on the surface`

### Leather
- **Real behaviour:** fine grain and pores of its own; creases and cracks at flex points; shiny where polished by use (seat centres, bag handles), matte elsewhere; scratches show lighter; darkens with oils and age.
- **AI failure:** grain-less plastic leather, uniform gloss, no flex creasing.
- **Prompt phrase:** `worn leather with fine natural grain, creased and cracked at the flex points, polished shiny where hands and bodies rub, scratches showing lighter`

### Paper / cardboard
- **Real behaviour:** matte, fibrous edge, bends and curls at corners, yellows with age/sun, ink sits *on* it; cardboard shows corrugation at torn edges, crushes at corners, tape and labels sit proud of the surface.
- **AI failure:** paper rendered like plastic sheet; printed text melting (keep text minimal — see signage rule); perfectly flat, floating sheets.
- **Prompt phrase:** `matte paper with curled corners and a fibrous edge, slightly yellowed, creased where it was folded, resting with real weight on the desk`

### Water
- **Real behaviour:** reflects the sky/world (broken by ripples), refracts and distorts what's beneath, darkens everything it wets, moves with cause (wind, current, displacement); puddles are mirrors with dirt in them; wet ground is darker and more reflective than dry.
- **AI failure:** generic blue gel, reflections that ignore ripples, rain falling on dry ground, water with no effect on surroundings.
- **Prompt phrase:** `water reflecting the sky, reflections broken by ripples and oil streaks, everything it touches darker and glossier, displaced outward around the boots`

### Smoke / steam / fog
- **Real behaviour:** volumetric and layered — dense at source, thinning with distance; lit from behind it glows, lit from front it's flat grey; moves with air currents, not uniformly; fog eats contrast progressively with distance.
- **AI failure:** uniform particle fog pasted over the whole frame, smoke with hard CG edges, fog that doesn't reduce distant contrast.
- **Prompt phrase:** `thin smoke drifting with the air current, dense near the source and thinning out, backlit glow, distant background losing contrast in the haze`

### Fire
- **Real behaviour:** the light source of its scene — flickers and throws moving light/shadows on nearby surfaces; brightest (near-white/yellow) at the core, orange at edges; smoke rises from it; heat distorts air above it.
- **AI failure:** decorative flame shapes that light nothing, static symmetrical flames, no smoke or heat shimmer.
- **Prompt phrase:** `fire flickering as the scene's only light source, moving light and shadow on the nearby walls, white-yellow core with orange edges, smoke rising, heat shimmer above`

### Dust
- **Real behaviour:** settles on upward-facing surfaces, thickest where undisturbed, wiped clean in arcs where hands/cloths pass; visible as motes in light shafts; gathers in corners and along edges.
- **AI failure:** dust as random noise texture; clean undisturbed shelves in "abandoned" scenes.
- **Prompt phrase:** `dust settled thick on the undisturbed shelves, wiped clean in arcs where hands pass, motes drifting in the shaft of window light, corners grimiest`

### Skin
- **Real behaviour:** multi-scale and uneven — pores visible near nose/mouth, fading in shadow; T-zone shiny, cheeks matte; peach fuzz catching light; subsurface scattering (ears/nose glow when backlit); tonal variation, redness, age-appropriate lines that move with expression.
- **AI failure:** uniform wax/plastic, every pore equally sharp (etched), beauty-filter smoothness, tone with no variation.
- **Prompt phrase:** `natural visible pores fading in shadow, T-zone catching light while cheeks stay matte, peach fuzz, slight redness around nose and cheeks, subsurface scattering in the backlit ears, unretouched` (full block: human-realism modules)

### Hair
- **Real behaviour:** thousands of individual strands clumping into locks; flyaways catching light; grows from a scalp with a parting and direction; moves with lag behind the head; greys/frizz/texture vary by person and weather.
- **AI failure:** helmet-like solid mass, strands melting into shoulders/background, identical curls, no flyaways.
- **Prompt phrase:** `individual strands clumping into natural locks, flyaway hairs catching the light, a real parting at the scalp, hair lagging slightly behind head movement, a little frizz in the humidity`

### Vegetation
- **Real behaviour:** no two leaves alike; leaves layer, overlap, and shadow each other; colour varies (sun leaves lighter, shade leaves darker, some yellowing/dead); trunks have bark texture, moss on the shaded side; grass is patchy with bare earth.
- **AI failure:** repeating leaf wallpaper, uniform green, trees as green blobs, grass like carpet.
- **Prompt phrase:** `layered leaves no two alike, sunlit leaves lighter and a few yellowing, self-shadowing inside the canopy, moss on the shaded side of the trunk, patchy grass with bare earth`

### Painted surfaces
- **Real behaviour:** brush/roller texture at close range; edges and corners wear to the substrate; colours fade unevenly (sun side first); repairs painted in a *slightly different* shade; drips, overspray lines, and peeling at moisture points.
- **AI failure:** flat CG colour fields, perfect edges, one uniform shade across a whole "old" building.
- **Prompt phrase:** `painted wall with faint roller texture, paint worn at the corners, a patched repair in a slightly different shade, peeling where the moisture gets in, sun side faded more`

## Cross-material rules

1. **No material is uniform.** Vary by zone: exposure, touch, age, moisture.
2. **Touch points polish, sheltered points dirty.** Handles shine; recesses grime (see `physical-properties.md`).
3. **Materials touch each other honestly:** rust bleeds onto concrete below it, water darkens wood, dust sits on the leather, not in it.
4. **One deliberate imperfection per surface is enough.** Stacking every flaw makes a ruin, not a room.
