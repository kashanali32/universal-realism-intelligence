# Documentary and Vlogging

Purpose: footage that feels found, not manufactured — unmanaged subjects, available light, real rooms and real phones — across documentary, vlogs/UGC, travel and news-style work.

Depends on: `video-generation.md` (shot formula, motion budget, camera grammar), `image-generation.md` §3 (era texture), `../human-realism/interaction.md` (podcasts, speeches, listening behaviour), `../environments/` (real places), `../core/quality-control.md`.

---

## 1. Documentary

### Camera and light

- **Handheld grammar** (`video-generation.md` §6): two-band shake — slow ~0.3 Hz sway + 8–12 Hz tremor — with reframing that reacts to events slightly late, like an operator who does not know what happens next.
- **Available / practical light only.** The lamp, window or streetlight in frame is the light source. Mixed colour temperatures are correct here, not a defect.
- **Locked-off interviews in real rooms:** tripod shot, subject against their actual environment (clutter with logic, mixed light — see `../environments/indoor.md`), foreground obstruction and imperfect framing allowed. The subject must feel **unmanaged**: no posed stillness, no beauty light.

### Texture and era

- Match archival texture to the era being evoked: grain, halation and rolloff recipes in `image-generation.md` §3 (Tri-X/HP5 for B&W reportage eras, CineStill 800T behaviour for tungsten night, consumer stocks for home-movie eras).
- Era consistency is total: vehicles, signage, clothing, screen technology and film behaviour all from the same period — one anachronism breaks the archive illusion.

### Kill list

Re-enactment gloss · camera moves motivated by nothing · clean studio light labelled as "found" footage · subjects performing awareness of a script.

---

## 2. Vlogs and UGC

### The phone bundle — name the hardware, get its artifacts

```
handheld smartphone, vertical 9:16, visible tilt and tremor, not
gimbal-stabilised, autofocus hunts once mid-clip (eyes → background → back),
auto-exposure steps once, rolling-shutter warp on the one fast motion, deep
focus, no beauty filter, no colour grade, abrupt cut to black, native
phone-mic audio
```

Naming a device (iPhone, mini DV, doorbell cam) activates its whole artifact bundle at once — more reliable than describing effects one by one. Real phone behaviour to add: walking bob, camera reacting AFTER the action (late, overshooting pan), exposure blow-out when swinging toward a window, the filmer's laugh louder than the subject.

Explicit exclusion lists work well here: `no tripod, no cinematic camera work, no subtitles/text overlays, no beauty filter`.

### Performance and place

- **Performer–camera relationship — pick one and hold it:** the performer knows they are filmed (awkward almost-smile, half-glances at the lens) OR pointedly ignores the camera. Drifting between the two reads acted.
- **Cluttered real background:** the room from `../environments/indoor.md`, slightly out of focus / underexposed relative to the subject, recognisable but not showroom.
- **Native audio:** room tone, off-mic sounds, no score; speech at natural pace with pauses, breaths and gaze breaks mid-thought (gaze aversion while thinking is normal conversation behaviour).
- **Abrupt start/end** — real clips begin mid-moment and cut, they do not fade in from a title.
- Polish reads as an ad in social feeds: centred rule-of-thirds framing, beauty-filter skin and floating gimbal moves inside a "phone" clip are the tells.
- GRWM/lifestyle variant: gimbal + warm natural light is acceptable, but keep one environment arc and a character lock across locations (identity/wardrobe continuity per `video-generation.md` §8).

---

## 3. Travel and discovery

- **Mixed registers are the realism signal:** phone selfie + rear-camera scene + occasional drone — a real trip is shot on whatever was in hand. One register for the whole piece (all drone, all gimbal) reads produced.
- **Weather consistency:** the stated weather affects clothing, hair, ground and light in every shot of the segment; rain in shot 1 means wet streets in shot 3.
- **Local logic:** signage language, vehicle types, number plates, driving side, architecture and dress specific to the named place — generic "exotic" dressing with no specific place details is the tell.
- **Golden-hour rationing:** golden hour for ONE segment only. Real trips are mostly overcast and midday harsh light; an all-golden-hour video is a tourism ad.
- Landmarks have queues, crowds, scaffolding and weather. Empty pristine landmarks read rendered.
- Drone shots follow `../environments/aerial.md`: inertia, banking, haze with distance, one sun angle.

---

## 4. News-style footage

- **Camera:** shoulder-mounted or tripod broadcast grammar — stable, reactive zooms (a real news zoom hunts and settles), pans that follow events rather than choreograph them. No gimbal float, no drone unless the story would actually have one.
- **Light and colour:** available light, broadcast colour (honest, slightly flat), mixed temperatures uncorrected.
- **Sound:** nat sound forward — crowd, traffic, weather — under any voice; live-cross energy: slight delays, glances off-camera, ambient interruptions.
- **Graphics:** lower-thirds and straps are composited in post with the channel's real template (never generated in-image, same rule as game HUDs in `animation-and-games.md` §B1); time/location bugs consistent across the package.
- **Vox pops and pressers:** unmanaged subjects, imperfect framing, microphone in frame is normal; podium shots locked-off with flash bursts from press photographers.
- Kill: cinematic grading, scored emotion, re-enacted "moments", pristine empty scenes at a breaking-news location.

---

## 5. Podcasts, interviews and speeches — pointers

Performance rules for these formats live in `../human-realism/interaction.md` — apply them, do not restate them:

- **Podcasts:** realism lives in listening behaviour (fixation on the speaker, nods/blinks at clause boundaries, gaze drop when formulating a reply, imperfect turn-taking); locked/wide cameras and real rooms; audio realism (room tone, mic proximity, plosives, chair/clothing rustle) carries more than video detail. Kill: both speakers staring at the lens, loop-nodding, identical treatment for remote guests.
- **Speeches / talking heads:** one gaze target (lens OR off-camera interviewer, never both), blinks at sentence ends, breath/pause structure written into the script, head mostly still with small emphasis nods. Kill: unbroken lens stare, continuous smiling, head bobbing to every word.
- **Lip-sync mechanics** for all spoken formats: `../human-realism/speech-and-lipsync.md` (bilabial closures on P/B/M are the visible test).
