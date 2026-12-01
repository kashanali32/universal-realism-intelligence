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

---

## 6. 2026-12-01 additions — what short-form data actually rewards (Revid TikTok studies)

*Source: Revid, "How to Make AI Videos" (read 2026-12-01), reporting two Revid studies: a TikTok index of 2,377,477 TikToks (snapshot Sep 15, 2026) and an analysis of 176,367 TikToks with 1,000+ likes (Oct 2025–Oct 2026, 61,203 creators). These are platform-performance findings, not realism scores — they tell you which camera relationship and how much speech the audience rewards, so a realistic clip also gets watched. Treat the medians as comparisons between groups, not absolute promises (the index leans toward search-surfaced videos).*

- **POV beats selfie — by roughly 2×.** Median views by shooting style: drone 173.9K, steady cam 162.7K, screen recording 159.9K, handheld 140.9K, **POV 139.9K (26% passed 1M views)**, tripod 117K, **selfie 67K (16.3% passed 1M)**. When the brief gives a free choice of camera relationship, POV is the stronger default than selfie — it also matches the phone-bundle grammar in §2 (the filmer is inside the scene, not performing at the lens). Drone and steady-cam medians are higher still, but they are not phone-UGC grammar; do not chase the number into the wrong camera relationship.
- **Say less — let the visuals carry the story.** Videos with under 40 characters of speech: **122.7K median, 20.2% passed 1M**; 40–120 chars: 97.2K / 17.6%; 120–300: 91.6K / 16.8%; **300+ chars (talking throughout): 67.7K / 11.9%**; silent: 73.3K / 14.3%. One or two spoken lines beat both silence and wall-to-wall narration. Caveat, stated in the source: the sample holds only videos that already reached 1,000+ likes, so this shows what top videos share, not a proven cause — but the direction is consistent: write a short hook line, then let close-up visuals and captions carry the rest. This is the performance-side twin of the speech module's pause/breath rule.
- **AI videos win reach and lose approval — the gap is the brief, not the model.** In Revid's May 2025–Sep 2026 study, AI-generated TikToks averaged **1.4M views vs 661.4K for real footage, but a 3.9% like rate vs 7.7%**. Reach without approval means the hook and format worked and the performance/pacing did not — fix the inputs (hook, shot type, pacing, the two findings above), not the model.
- **Label AI content where the platform requires it — the label does not cost distribution.** TikTok requires AI labelling for realistic AI images/audio/video; YouTube requires disclosure via the "AI use" setting for realistic scenes that didn't happen; Meta requires its AI disclosure tool for photorealistic video. Per Revid, TikTok and YouTube both state the label alone does not reduce a video's distribution. (Factual disclosure note, consistent with `../core/quality-control.md` §7 — label, do not hide.)
