# Cameras — Camera Classes and Their Authentic Behaviour

*Purpose: teach the agent to choose a capture device for every scene and reproduce that device's real artifact bundle, movement grammar, and audio character — because "shot on what" is the single fastest realism decision.*

## The master rule

**Name the hardware, get its artifact bundle.** A camera name is not decoration — it is a compressed instruction set. `shot on iPhone` activates deep focus, HDR tone-mapping, oversharpening, shadow noise, autofocus behaviour and rolling shutter in one phrase, because the model has seen millions of real examples of that device's output. The inverse is also true: if you do not name a device, the model defaults to a generic, sourceless "cinema" look that belongs to no real camera — the AI look.

Always specify, together:
1. **Device class** (this file)
2. **Lens + aperture** (see `lenses.md`)
3. **One motivated light source** (see `lighting.md`)

A device name alone, without motivated light, still produces flat AI light.

---

## Camera classes and their authentic behaviour

| Class | Signature look | Characteristic artifacts / behaviour | Audio | Use when |
|---|---|---|---|---|
| **DSLR / mirrorless** (Canon EOS R5, Sony A7R) | Clean full-frame digital, true shallow depth of field, accurate colour, smooth highlight roll-off | Real optical bokeh (not blur filter), focus breathing on some lenses, slight high-ISO luminance noise in shadows, mechanical shutter feel in stills | External mic quality if stated; otherwise quiet, clean | Editorial, commercial, portrait, wedding, product — "a professional photographed this" |
| **Smartphone** (iPhone, Pixel) | Small-sensor look: everything in focus, aggressive computational processing | Deep focus (background almost as sharp as subject), HDR tone-mapping (flattened contrast, lifted shadows), oversharpening halos on edges, noise in shadow areas, autofocus hunt, auto-exposure steps, rolling-shutter skew on fast pans, digital (not optical) zoom softness | Native phone mic: thin, roomy, picks up handling noise and the filmer's voice louder than the subject | UGC, vlogs, social content, "caught on phone" moments, anything that must feel unproduced |
| **Cinema camera** (ARRI Alexa, RED) | Wide dynamic range, gentle highlight roll-off, dense colour, controlled everything | Deliberate shallow DoF, anamorphic traits if specified (oval bokeh, horizontal flare), motivated camera moves only — nothing accidental | Production sound, designed mix | Narrative film, ads, music video — scenes that are *supposed* to look produced |
| **Action camera** (GoPro) | Ultra-wide fisheye, hyper-deep focus, high frame rate feel | Strong barrel distortion, horizon curvature, vibration/jello on mounts, waterproof-housing droplets, crushed blacks in low light, everything equidistant-sharp | Wind noise, muffled underwater audio, handling thumps | POV sports, mounting-on-body/vehicle shots, first-person action |
| **Security / CCTV** | Fixed high-corner viewpoint, low resolution, washed colour | Low fps feel (motion steps), heavy compression blocks, IR night mode (monochrome, glowing eyes, blown-out near subjects), timestamp overlay if era-appropriate, no camera movement ever except PTZ jumps | Usually none, or tinny single-channel | Surveillance beats, found-footage, "recorded incident" scenes |
| **Doorbell cam** | Very wide fisheye from chest height at a door, fixed | Barrel distortion, faces loom large when close, IR night glow, motion-triggered start (clip begins *after* movement starts, mid-action), aggressive compression, fisheye-straightened edges smear | Distorted, clipped, loud-near/quiet-far mic | Porch/delivery/visitor moments, neighbourhood UGC |
| **Mini DV / camcorder** (2000s) | Standard-definition softness, interlaced feel, saturated consumer colour | Date/time stamp aesthetic, zoom rocker overshoot (zoom punches in too far, corrects back), auto white-balance drifting warm/cool, tape dropouts, low-light gain noise, harsh built-in light | On-camera mic: hiss, zoom motor whir, handling noise | Nostalgia, home-video, family-archive, horror found-footage |

### Smartphone bundle — write it out for video

For phone footage, naming the phone is the start; for video, spell out the behaviours the model most often omits:

```
handheld smartphone, vertical 9:16, visible tilt and tremor, not gimbal-stabilised,
autofocus hunts once mid-clip (eyes → background → back), auto-exposure steps once,
rolling-shutter warp on the one fast motion, deep focus, no beauty filter,
no colour grade, abrupt cut to black, native phone-mic audio
```

Real phone behaviour to direct explicitly:
- **Walking bob** synced to the filmer's steps.
- **Late, overshooting pans** — the camera reacts *after* the action and corrects.
- **Exposure blow-out** when swinging toward a window or bright sky, then recovery.
- **The filmer is audible** — laugh, breath, commentary louder than the subject.
- **Abrupt starts and ends** — real clips begin mid-moment, not on a composed frame.

---

## Shooting grammars (how the camera moves)

One grammar per shot. Mixing grammars inside one shot is an AI tell.

| Grammar | Authentic behaviour | Prompt language | Wrong version (AI tell) |
|---|---|---|---|
| **Handheld** | Two frequency bands: slow body sway **~0.3 Hz** (breathing-rate, a few px drift — carries *weight*) + fine physiological tremor **8–12 Hz** (carries *effort*, grows with fatigue and longer lenses). At 24 fps / 180° shutter the tremor reads as sharp displacement, not blur. | `very small continuous sway plus fine hand tremor, driven by breathing, no sudden jerks` | Random jitter, floating drift, or sway-only (reads as a vibrating machine) |
| **Tripod / locked-off** | Genuinely locked. Nothing moves except the action inside the frame. | `locked-off tripod shot, camera completely still, action moves through frame` | Slow unconscious drift the prompt never asked for |
| **Gimbal** | Smooth translation, but with subtle operator bob and a *motivated path* — the operator is walking somewhere | `gimbal shot following the subject down the corridor, subtle walking bob, steady horizon` | Floating through walls, impossible paths, drone-smooth movement in a "phone" clip |
| **Drone** | Inertia: banking into turns, acceleration and deceleration curves, wind buffeting, parallax by altitude, **no instant direction reversals** | `drone shot with forward momentum, banking gently into the turn, slight wind buffet, altitude ~40 m` | Instant stops/reverses, video-game camera, perfect-grid top-down city |

### POV grammar
- The camera *is* a body: hands enter frame from below/sides, head-turn pans are fast with a settle, looking down shows the body's own feet/clothing.
- Movement has gait: bob, sway, and speed changes of a walking/running person.
- Interaction is physical: objects are pushed, grasped, displaced — with contact and weight.

### Selfie grammar
- Arm's-length framing (~28mm equivalent): face large, near-edge distortion on the face, background deep-focused and busy.
- Front-camera quality is worse than rear: softer, noisier, beauty-filter OFF must be stated.
- Gaze is at the lens or at the phone screen (slightly off-lens) — pick one; real selfie video alternates.
- Mixing front-camera selfie + rear-camera scene footage in one sequence is a strong live-event realism signal.

---

## Choosing the device — decision rules

1. **Who captured this, in the fiction of the scene?** A parent → phone or camcorder. A news crew → cinema/mirrorless. Nobody (fixed) → CCTV/doorbell. The participant → action cam/selfie.
2. **What would the budget of the moment be?** A birthday is not shot on an ARRI. A car commercial is not shot on a doorbell cam.
3. **Match era.** 2004 home video = mini DV behaviour, not 4K phone. 2026 street clip = phone bundle, not DSLR.
4. **Match the platform.** TikTok/Reels natives expect the phone bundle; polish reads as an ad. YouTube documentaries expect mirrorless/cinema grammar.
5. **One device per scene** unless the scene itself is about multiple captures (event covered by guests' phones + one camera).

## Anti-patterns

- ❌ "Cinematic camera" with no device, lens, or light — sourceless default look.
- ❌ Gimbal-smooth movement in footage labelled as phone/handheld.
- ❌ CCTV that pans smoothly to follow the subject.
- ❌ Drone shots with instant direction changes or no inertia.
- ❌ Perfectly clean phone footage at night (real phones get noisy, smeary, focus-hunting).
- ❌ Specifying the device but contradicting it ("shot on iPhone, shallow depth of field, creamy bokeh").

---

## v1.1.1 (2026-11-30) — Operator reaction delay; caused-artifact triggers (RealShot Director; HiAPI camera-aesthetics)

**Operator reaction delay.** Build handheld timelines beat by beat with three lines per beat: subject action + CAMERA RESPONSE + environment response (max one realism detail per beat). The camera response is scripted *latency*, not just shake: "she turns unexpectedly; the operator reacts late, reframes after half a second, and autofocus briefly lands on the wall behind her before returning to her face." QC question: *is the camera operator described as a participant, rather than an invisible perfect camera?*

**Caused-artifact triggers (lookup form of URI's founding law).** Imperfections must be *caused by events* in the shot — reuse a few causal artifacts rather than decorating randomly:

| Event in the shot | Artifact it causes |
|---|---|
| Subject crosses a bright doorway | Exposure correction (brief over/under-exposure) |
| Foreground object crosses the lens | Focus displacement / focus hunt |
| Operator runs or climbs | Handling vibration, frame bounce |
| Weak-network / webcam context | Block breakup, bitrate smearing |
| Subject turns fast | Motion blur on the turn, stabilisation lag |
