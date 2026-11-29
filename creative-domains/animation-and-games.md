# Animation and Games

Purpose: animation that holds one style with conviction instead of drifting toward photorealism, and game content that behaves like a played, simulated world — weight, collision, imperfect players — instead of a flawless render.

Depends on: `../core/realism-principles.md`, `video-generation.md` (shot formula, motion budget), `../human-realism/movement.md`, `../materials/physical-properties.md`, `../environments/` (world construction), `../core/quality-control.md`.

---

## PART A — ANIMATION

### A1. Chase style consistency, not photorealism

The failure mode is drift: shots sliding between illustration, 3D render and near-live-action. Realism here = the world obeying its own style rules in every frame. Route illustrated work to illustration-sympathetic models, not portrait/skin-realism models.

### A2. The 3-layer style lock (repeat on EVERY prompt, every shot)

1. **Style anchor in concrete texture words** — `hand-painted brushstroke texture, cel-shaded`, `clay stop-motion texture, visible fingerprints in the clay`, `flat vector shapes, grain overlay, limited palette`. Never `Pixar-style` / `anime-style` alone: name textures, shading model and palette behaviour.
2. **Explicit negative block** banning drift — for illustrated work: ban live-action/photorealism (`photorealistic, live action, skin pores, cinematic lens`). For realistic 3D: ban the reverse (`cartoon, cel-shaded, flat colours`).
3. **Style-reference frames loaded once** — 20–30 reference frames for a short (full productions use up to 64). Same reference set for every shot of the project; never re-roll references mid-project.

### A3. Character discipline

- One **hero character** with a **character sheet**: front/side/back views, expression set, palette swatches, signature props. Every generation references the sheet.
- Supporting characters get a one-page mini-sheet (silhouette + palette + one signature item) — silhouette alone must distinguish them.
- Ship **6–10 short consistent shots** rather than fewer long ones; consistency failures scale with shot length, same as live-action video (`video-generation.md` §3).

### A4. Motion: easing is the realism

- **Ease-out entrances, ease-in exits** — nothing starts or stops at full speed.
- **Spring overshoot** for UI elements, objects and squash-and-stretch beats: pass the target, settle back.
- **2–4 frame offsets** between elements (follow-through): body moves, then coat, then hair, then props — never everything on the same frame.
- **Never linear/constant speed** — constant velocity is the single clearest "cheap AI animation" tell.
- Weight still applies in stylised worlds: anticipation before a jump, compression on landing, secondary motion lagging the primary mass (see `../human-realism/movement.md`).

### A5. Animation tells to kill

Style drift between shots · close-ups that are just zoomed wide shots · line/colour variance in 2D · generic "3D look" with no lighting/colour control · procedural 3D of complex real objects where stylised 2D would be cleaner · motion at constant speed · every element moving in sync.

---

## PART B — GAMES AND GAMEPLAY

### B1. HUD / UI consistency

- HUD layout, fonts, iconography and colour language are **locked for the whole piece** — a health bar that changes design between shots breaks the world instantly.
- **UI text is rendered by the engine or composited in post — never generated in-image.** Generated HUD text morphs and garbles; it is the fastest gameplay tell.
- HUD state must obey game logic: ammo decreases when firing, minimap position matches the world, damage indicators come from the direction of the threat.

### B2. Camera: controller-plausible, not cinematic

A gameplay camera is driven by a player through a controller/mouse model:

- **Lag** — the camera follows slightly behind the input, it does not anticipate.
- **Overshoot** — fast turns pass the target and correct back.
- **Dead-zone** — small inputs produce no camera movement at all.
- Idle sway and micro-corrections when "standing still"; menu pauses where nothing moves but the world breathes.

Kill: flawless speedrun camera, perfectly centred tracking, cinematic dolly moves in "gameplay" footage.

### B3. Motion and rendering consistency

- **Motion blur consistent with the stated frame rate** — 30/60/120 fps footage each has a characteristic blur and judder; mixing them reads wrong.
- Frame-rate behaviour is part of the look: drops under load in busy scenes are authentic for captured footage; stream/capture compression artifacts apply if the piece is presented as recorded/streamed gameplay.
- Animation cycles obey the game's own rig: foot planting, no sliding, transitions between states (idle → walk → run) with blends, not pops.

### B4. Imperfect player behaviour (the player is a human)

- Missed inputs and corrected aim; overshooting a doorway and turning back.
- Idle moments: looking around, checking the map/menu, adjusting position.
- Suboptimal routes, hesitation before hard jumps, looting pauses.
- A perfect-input playthrough reads as a trailer render, not gameplay.

### B5. NPC behaviour

- NPCs follow routines and affordances: they walk paths, avoid obstacles, react to the player with gaze/head turns at plausible ranges, and idle with small varied actions — never statues that only animate when touched, never synchronised crowds.
- Crowd members vary in speed, spacing and attention; group behaviour emerges from individuals, not from a copied unit moving as one.
- Reactions are proportional and delayed like a person's: notice → orient → respond, with the 2–4 frame (or greater) offsets of Part A.

### B6. Physics: weight and collision consequence

- Objects have mass: falls accelerate, landings compress and displace (dust, water, debris), collisions stop or deflect motion — nothing passes through anything.
- Ragdolls and debris settle; they do not float, jitter forever or freeze mid-pose.
- Environmental storytelling carries the world's history (see `../environments/`): wear where traffic flows, damage where battles happened, clutter where people live — a pristine game world reads as a diorama.

### B7. Game tells to kill

Morphing HUD text · flawless camera · physics without weight or collision consequence · identical repeated NPCs in one frame · environment geometry changing between shots · UI that ignores game state.
