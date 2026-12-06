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

---

## 7. 2026-12-06 additions — faceless channels: the seams, not the model

*Source: VidMachine, "How to Make Faceless AI Videos Look Real (2026 Guide)" (read in full 2026-12-06). A vendor guide (VidMachine sells a faceless-video tool) — the techniques below are model-agnostic practitioner fixes, not product features, and the vendor-specific claims are flagged where they appear. This extends §6's short-form evidence and `../human-realism/speech-and-lipsync.md` §6 (pauses/breaths) — it does not replace them.*

Faceless AI video does not get caught because of the model — Veo 3.1, Kling and the rest hold up fine at 2–4 seconds. It gets caught in the seams: the voice that never breathes, the hands that melt, the caption timing that is *too* perfect, the upload pattern that screams "content farm." Fix the seams and most viewers never ask whether a person made it.

- **Generate short clips, not long ones.** Models hold coherence best over **3–5 seconds**; past 10 s, geometry shifts, limbs bend wrong, objects quietly change shape. A 12-second shot should be four 3-second clips cut between different framings — wide, medium, close, detail. (Consistent with video-generation §2's short-shot rule; the 3–5 s number is the faceless-channel version of it.)
- **Lock your look before you scale.** One colour grade, one or two lenses (a 35mm look, a 50mm look), one lighting setup (golden hour, overcast, interior tungsten), one aspect ratio for Shorts — consistently. When every clip shares a grade and a lens character, the eye stops noticing the seams; one sunny-afternoon shot next to a fluorescent-office shot flags the cut immediately.
- **Mix AI footage with real footage — roughly 50–70% AI, 30–50% real.** Public-domain archives, Creative Commons footage and free stock libraries give real-world b-roll with actual physics in it. Use the real footage for anything involving **hands, crowds, or complex motion**. Then unify the two: a light grain overlay, a slight vignette and a subtle colour pass across the whole timeline — the goal is to make everything look like it came off the same camera, not to make the real footage look AI-generated.
- **Keep hands out of frame.** Frame chest-up; put hands behind a desk, in pockets, or out of shot; use real b-roll for anything that requires manipulation. If a gesture is needed, make it fast and partially obscured: **a 0.3-second hand movement at the edge of frame is invisible; a two-second close-up of someone typing is a giveaway.**
- **Add camera movement and imperfection in post.** A subtle handheld shake (**amplitude under 2% of frame size**), slight zoom drift over 2–3 seconds, an occasional focus rack between two planes. Small amounts — if the shake becomes visible, it has gone too far.
- **The melting pass.** Before export, scrub through every AI clip frame by frame at **2× speed** and look for: objects changing size or shape mid-clip, text turning to gibberish, reflections that don't match the subject, background people morphing. Any of these means regenerate or cut around it — a one-second melt ruins trust in the whole video. (The QC-side companion to quality-control §7's six video checks: this is the frame-level scrub, run on the edit, not the generation.)
- **Audio is where AI gets caught — the numbers.** TTS delivers continuous, even speech; humans breathe, hesitate, and slow down at the end of a sentence. In the editor: split the voiceover at natural phrase boundaries; insert **150–400 ms of silence** between some of them; leave most breath sounds in; **slow the last three words of important sentences by about 5%** — human narrators land on the end of a thought, TTS clips through it. Build a three-layer bed: voiceover normalised to roughly **−3 to −6 dB peak**; room tone or ambience at about **−35 dB**, running the whole time (complete silence between sentences sounds like a computer; a faint room hum sounds like a recording); music ducked under the voice. Keep music **12–18 dB below the narration** — loud music is a mask, and when a viewer can't hear the voice clearly they suspect something is wrong with it.
- **Use a lip-synced avatar sparingly.** Long close-ups of a talking avatar still read as synthetic to many viewers. Use avatars for **3–8 second hooks** at the top, transitions between sections, or niches where the audience already expects an AI host. B-roll over the rest — the narration carries the video; the face only establishes presence.
- **Write scripts for listening, not reading.** Kill the generic opener: *"In today's video, we're going to explore the fascinating history of the Roman aqueducts"* has a promise and no payoff; *"Rome's aqueducts moved about 1 million cubic meters of water a day. And the maintenance crews who kept them running were paid in salt"* has numbers, a weird detail and a reason to keep watching. Cut "Let's dive in," "In this video, you'll learn…" and a like-and-subscribe at the zero-second mark. Read the script out loud before recording — if you stumble, the narration voice will too: short sentences, one idea per line, contractions everywhere, no semicolons. Include **one thing that is slightly off** — a small aside, an odd comparison, a half-joke — a human fingerprint AI scripts rarely include unless asked. **Four-question checklist before you record:** does the first sentence contain a concrete fact, number or question? Is there a reason to keep watching at the 15-second mark? Does the script contain at least three specific names, dates or figures? Would a person say any of these sentences out loud, unprompted? If any answer is no, rewrite.
- **Edit so it reads as intentional.** Cut every **2–4 seconds** — not because attention spans are broken, but because AI footage doesn't hold up to long scrutiny; frequent cuts hide the imperfections of the shot before them. Vary the cut types (straight cut, J-cut with audio leading, hard cut on a beat, occasional text card) and the shot sizes (wide establishing → medium → close on a detail → screen recording/text → back to wide). Break the caption template: word-by-word karaoke captions have become a signature AI-channel look — use chunked captions (**3–5 words at a time**), left-aligned captions in a different colour, or selective captions only on the key line of each section. Every cut should have a sound effect, a music beat, or a shift in ambience — silent cuts feel cheap.
- **Account-level tells.** A perfect video still reads as a pipeline if the account gives it away: five uploads a day, every day, all at 9:00 AM, all 55–65 seconds, all the same thumbnail layout. Break the pattern — **1–3 posts a day, not five**; vary the times; vary video length (a 34-second video and a 4-minute video in the same week); skip a day occasionally. Vary thumbnails too: ten thumbnails with the same template, font, arrow and shocked-face-with-red-circle is an obvious signal. Disclosure: see §6 above — label realistic AI content where the platform requires it. **Monetization note (second-hand, flagged):** YouTube's rules exclude mass-produced or repetitive content from monetization — per an independent review of VidMachine cited in the source, a channel needs its own ideas, edits and voice and should avoid publishing near-identical videos at scale. The same variety that makes a channel look human is what keeps it eligible for the Partner Program.
