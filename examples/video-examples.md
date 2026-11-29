# Video Examples — URI Worked Shot Examples

Purpose: worked examples showing the URI video method in action — naive prompt vs URI shot prompt, with annotations — for a talking-to-camera vlog shot, a walking street scene, and a drone city shot.

> These are **prompt examples**, written to teach the method. They are not claimed generation results: no output videos are presented or scored here. For how real runs get tested and recorded, see `research/validation.md`.

The shot formula used throughout (from the video module):

```
[Cinematography: shot size + ONE camera move + lens] + [Subject + starting anchor]
+ [Chronological action: start → action → end state] + [Context / environment dynamics]
+ [Style & ambience: light source + film/sensor behaviour] + [Duration] + [Audio if native]
```

Standing rules behind every example: **one primary motion per shot** (subject OR camera); faces/emotion beats at **4–6 seconds**, edited together; anti-morphing constraints stated **positively**; physics named (weight, contact, lag, consequence).

---

## Example A — Talking-to-camera vlog shot

**Brief:** a creator opens a vlog from their kitchen, greeting viewers and starting one thought. Vertical, social-first.

### ❌ Naive prompt
```
young woman talking to camera in her kitchen, happy, vlog style, cinematic, 4k
```
Why it fails: "happy" is an emotion word models can't act; "cinematic" contradicts vlog register; nothing specifies the device, the gaze, the blink behaviour, or the room — so the model returns a polished ad with a dead stare.

### ✅ URI shot prompt
```
Handheld smartphone, vertical 9:16, medium close-up, camera held at arm's
length with very small continuous sway plus fine hand tremor driven by
breathing, not gimbal-stabilised; subject: a woman in her early 30s in a lived-in
kitchen, framed slightly off-centre, looking into the lens; action: she starts
mid-breath, gives a small awkward almost-smile, says her opening line with
natural pace and one hesitation, glances down-left briefly mid-thought as if
remembering something, returns to lens, and blinks once right after finishing
the sentence; lips fully close on the /p/, /b/ and /m/ sounds; shoulders rise
and fall with quiet breathing between phrases; environment: background slightly
underexposed and out of focus — fridge with magnets, a mug and notebook on the
counter, cables behind a small TV, one cabinet door not quite closed; single
light source: window light from camera-right, soft daylight, mixed with the
warm under-cabinet light visible in frame; sensor behaviour: deep focus, HDR
tone mapping, slight shadow noise, no beauty filter, no colour grade;
autofocus hunts once near the start (face → background → back); native
phone-mic audio with room tone and a faint fridge hum; duration 5 seconds;
abrupt end, no fade.
Positive constraints: her face remains identical in every frame; hands out of
frame; consistent lighting, no exposure jumps; no text overlays.
```

### Why each element is there
- **The device is named (handheld smartphone)** — activates the phone's whole artifact bundle (deep focus, HDR mapping, shadow noise, mic character) instead of describing effects one by one.
- **Performer–camera relationship is stated** — she knows she's filming: almost-smile, half-glances, a gaze break mid-thought. Gaze aversion while thinking is normal conversation behaviour; an unbroken lens stare is the dead-eye tell.
- **Blink tied to the beat** ("blinks once right after finishing the sentence") — blinks cluster at cognitive closure, not on a metronome.
- **Bilabial closures named** — /p b m/ lip closures are where audiences can clearly see lip-sync fail.
- **Background with logic, slightly underexposed** — lived-in clutter sells the room; showroom backgrounds sell the render.
- **5 seconds, abrupt end** — face beats live at 4–6 s; real vlog clips start and stop abruptly, ads fade.

### QC notes (frame-step the worst moments)
Identity identical first vs last frame · blink irregular and beat-tied, gaze jumps rather than drifts · P/B/M closures visibly hit · breathing visible at rest · one camera grammar throughout (handheld bands, no drift into gimbal smoothness) · no exposure steps except the single prompted focus hunt.

---

## Example B — Walking street scene

**Brief:** a man walks down a wet evening street toward a lit shopfront. One shot, cinematic register — but physically honest.

### ❌ Naive prompt
```
man walking down a rainy street at night, cinematic, dramatic, epic camera movement
```
Why it fails: "epic camera movement" plus a walking subject spends the entire motion budget twice — the classic recipe for morphing, sliding feet and flicker. "Rainy" with no consequences gives dry ground under rain.

### ✅ URI shot prompt
```
Locked-off tripod shot, wide, 35mm lens, camera completely still; subject: a
man in a dark coat walks from mid-frame distance toward a lit shopfront at
frame left, the ONLY primary motion; gait: heel-strike, weight shift, toe-off,
feet planting with contact shadows on the wet pavement, slight vertical bounce
synced to his steps, arms swinging opposite to his legs, coat hem and hair
lagging a fraction behind each movement; he slows with two shorter steps and
stops at the shop window, weight settling onto one leg, breath visible in the
cold air; environment dynamics (secondary only): steady rain falling in one
wind direction, each footstep displacing a small splash from the wet pavement,
the shop's neon sign reflecting in the puddles broken by ripples and rain
impacts, distant traffic passing one direction, out of focus; single light
logic: the shopfront's warm practical light is the key — it lights his front
as he approaches and does not light the far side of the street; the neon is in
frame, explaining its colour; ambience: CineStill 800T behaviour — tungsten
balance, teal-leaning shadows, red halation blooming around the neon and the
streetlamp highlights; 24 fps, motion blur consistent with a 180° shutter;
duration 6 seconds.
Positive constraints: the man's face and coat remain identical in every frame;
no other person moves; consistent lighting, no exposure jumps; feet never slide.
```

### Why each element is there
- **Camera locked, subject moves** — the motion budget is spent once. If a tracking move were wanted instead, the street would be simplified and the walk kept centred; never both at full complexity.
- **Gait written as phases + contact** — heel-strike → weight shift → toe-off, with splashes as the consequence. Models learned pixel statistics, not physics; explicit contact and displacement are what stop sliding.
- **Deceleration written in** — two shorter steps, weight settling. Constant speed with a dead stop is a core AI-motion tell; real bodies accelerate and settle.
- **Rain with consequences** — wet pavement, splashes, rippled reflections. Rain over dry ground is an environment cause-and-effect failure.
- **The key light is a practical in frame** — the shopfront explains its own light and its falloff; the neon explains the colour. One cause per effect.
- **800T behaviour** — tungsten balance + halation is the honest night-street film register, named as behaviour.

### QC notes
Feet contact in every step, no sliding · coat/hair lag consistent with walking direction · rain direction matches ripple and clothing behaviour · reflections broken, not mirror-clean · identity stable across the full 6 s · no flicker in the neon (a classic failure point — if it flickers, shorten the shot or lock the sign's brightness in the prompt and re-run).

---

## Example C — Drone city shot

**Brief:** an aerial establishing shot over a dense city district in the morning — must read as a real drone, not a game render.

### ❌ Naive prompt
```
stunning drone shot flying over a futuristic city skyline, ultra realistic, smooth cinematic movement
```
Why it fails: "futuristic" invents a city that doesn't exist; "smooth cinematic movement" with no physics gives the floating, weightless glide and instant direction changes that read as CGI; nothing varies the buildings, roofs or light.

### ✅ URI shot prompt
```
Aerial drone shot, forward flight only at roughly 60 metres altitude over a
dense mixed-era city district, early morning; camera movement: steady forward
motion with realistic inertia — a gentle bank as the flight path curves
slightly right, small wind buffets causing brief micro-corrections, no instant
direction changes, parallax increasing on nearer rooftops; the city: buildings
of different heights and eras occluding each other, towers with mixed setbacks
and mechanical/plant floors, windows varied — some lit, some curtained, some
with AC units, a few open; rooftops varied — water tanks, patched roofing,
solar panels at slightly different angles, a crane on one building under
construction with scaffolding; streets below: traffic moving in lanes with
gaps, a queue of vehicles stopped at one junction's lights, buses and cars of
mixed ages; single light logic: low sun from frame-left, every shadow in the
frame agreeing on that one angle, long morning shadows, atmospheric haze
increasing with distance so far districts lose contrast and saturation;
sensor behaviour: clean digital, slight rolling-shutter skew on the fastest
foreground rooftop edge during the bank; duration 6 seconds.
Positive constraints: no repeating identical building blocks; shadows keep one
consistent direction across the whole shot; traffic keeps to lanes; the camera
never stops, floats sideways, or reverses instantly.
```

### Why each element is there
- **Flight physics specified (inertia, banking, buffets)** — a drone is a physical aircraft; acceleration curves and wind response are what separate footage from a render flythrough.
- **Mixed eras + occlusion** — real districts accrete; identical repeating blocks are the aerial city tell.
- **Varied windows and rooftops** — from altitude, roofscape variety (tanks, patches, panels at varied angles) is the strongest realism signal available.
- **Traffic with gaps and a queue** — traffic that flows uniformly like a screensaver reads fake; lanes, gaps and a stopped queue are how real traffic behaves.
- **One sun angle + distance haze** — shadow consistency across a whole city frame, and aerial perspective (contrast/saturation loss with distance), are the two checks real aerials always pass and renders often fail.

### QC notes
Shadow direction consistent in every part of the frame · no repeated building blocks · traffic stays in lanes with plausible gaps · bank and buffet motion present but subtle · haze gradient increases with distance · no perfect top-down grid geometry.
