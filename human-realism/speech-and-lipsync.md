# Speech and Lip-Sync

> Purpose: make mouths say the words that are actually heard — phoneme-accurate visemes, real jaw and breath behaviour, and the workflow order that decides lip-sync quality before animation starts.

## 1. The core fact: ~40 phonemes → only 10–15 visemes

English has roughly **40 phonemes** (distinct sounds) but only **~10–15 visemes** (distinct visible mouth shapes). Many sounds share one shape — that many-to-one mapping is what makes lip-sync achievable. You do not need a shape per sound; you need the RIGHT shape per group, hit on time.

## 2. The viseme map (prompt and QC reference)

| Sound group | Visible shape | Notes |
|---|---|---|
| **/p/ /b/ /m/** | **Lips FULLY closed** (bilabial) | The #1 QC point — see §3 |
| /f/ /v/ | Upper teeth resting on lower lip | Distinctive and easy to spot when missed |
| /iː/ ("ee") | Lips spread wide, teeth visible | Widest shape |
| /uː/ /w/ ("oo") | Lips rounded, pushed forward | Smallest opening, most protrusion |
| /ɑː/ ("ah") | Jaw dropped, mouth wide open | Largest jaw movement |
| /e/ /æ/ ("eh/ah") | Open, lips neutral-spread | Mid-open |
| /oʊ/ ("oh") | Rounded, mid-open | Between /ɑː/ and /uː/ |
| /t/ /d/ /n/ /l/ /s/ /z/ | Near-neutral — tongue moves at the ridge, lips barely change | Do NOT give these big mouth shapes |
| /θ/ /ð/ ("th") | Tongue tip visible between teeth | Brief; often subtle |
| /ʃ/ /tʃ/ /dʒ/ ("sh/ch/j") | Lips slightly protruded, corners in | Rounded-ish, small |
| Silence / pause | Relaxed closed (NOT pressed shut) | Resting mouth, lips touching lightly |

Animator's 9-shape shorthand (Rhubarb): A = closed (P/B/M) · B = slightly open, teeth together (most consonants, EE) · C = open (EH/AE) · D = wide open (AA) · E = slightly rounded (AO) · F = rounded open (OO/UH) · G = teeth-on-lip (F/V) · H = tongue raised (long L) · X = relaxed closed (pauses).

## 3. Bilabial closures — the #1 lip-sync QC point

- **Every /p/, /b/ and /m/ must show the lips fully closing** — "people", "but", "mom" all pass through a sealed mouth.
- Audiences may not know phonetics, but a missed closure is the mismatch they CAN clearly see. A mouth that stays open through "maybe" reads as dubbed instantly.
- Frame-step QC: step through the worst words (any P/B/M word) and check for at least one fully-closed frame at each closure.
- Prompt language: `lips close fully on P, B and M sounds; natural lip-sync with visible bilabial closures`.

## 4. Timing and blending — how shapes move

- **Shapes land slightly AHEAD of the sound.** The mouth prepares the shape just before the phoneme is heard; shapes trailing the audio feel late and dubbed.
- **Coarticulation:** real mouths **blend** — each shape smears into its neighbours, anticipating the next sound while finishing the last. Shapes that SNAP from one pose to the next = flappy-puppet tell.
- **Amplitude scales with delivery:** loud/projected speech = bigger jaw and lip movement; quiet/intimate speech = small movements, some sounds barely visible. Mumbling with full theatrical shapes is as wrong as shouting with a still mouth.
- Consonant clusters compress: in fast speech, minor shapes are skipped or merged — real mouths undershoot. Perfection on every phoneme at speed reads robotic.

## 5. Jaw, tongue, and the rest of the speech machine

- **Jaw:** opens most for /ɑː/ and stressed open vowels; barely moves for consonant runs. Jaw motion is smooth and gravity-assisted on opening (drops), muscular on closing.
- **Tongue:** visible mainly for /θ/ /ð/ and long /l/; otherwise it works behind the teeth — a tongue constantly visible in the mouth = cartoon tell.
- **Cheeks and chin move with the mouth:** cheeks compress on rounded shapes, the chin skin wrinkles on /f/ /v/. A mouth animating on an otherwise frozen lower face = sticker tell.
- **Head micro-motion while speaking:** small nods and tilts land on stressed syllables; the head is never locked during natural speech.

## 6. Speaking rhythm — pauses, hesitations, breaths

- Real speech is not a continuous stream: **pauses at clause boundaries**, a breath inhale (quick, through the mouth) before long sentences, micro-hesitations ("uh", "um") before hard words — mouth slightly open, gaze often breaking away while searching (see interaction.md).
- **Breath powers the sentence:** exhale across the phrase, shoulders falling slightly; running out of air shortens the last words.
- Emphasis changes the face: stressed words get brow movement, a head beat, wider mouth shapes.
- Script-level rule: write the pauses IN — `she pauses, breathes in, then continues more quietly` — generators perform what is written.
- Blink placement ties to speech: blinks cluster at sentence ends (see facial-expressions.md §2).

## 7. Workflow — lip-sync is decided upstream

Order matters more than any single setting:

1. **Lock the FINAL audio first.** Never animate speech to a draft voice and swap later — timing, closures and breaths are built on the real track.
2. **Realism pass on the still:** build the starting frame with real camera physics, skin behaviour (§anatomy.md §5) and facial structure. If the still lacks them, no animation model can add them mid-motion.
3. **Animate the speech** with the viseme/closure/blending rules above.
4. **Finish:** de-flicker → grain/CA/vignette pass → QC frame-step on P/B/M words (§3).

## 8. Model notes

- **Veo 3.x:** co-generates dialogue + ambient audio + **phoneme-accurate lip-sync in one pass** — the strongest single-pass route for talking-to-camera and spoken UGC. Ingredients-to-Video (face + wardrobe + setting references) holds identity while speaking.
- **Runway Gen-4:** **silent** — generate picture, then build audio and lip-sync in post (dedicated lip-sync tools or performance capture such as Act-Two, which drives full-body + face from a performed reference).
- **Kling:** native dialogue/lip-sync cited as a strength; state all constraints positively in the main prompt (negatives are partially ignored).
- **Pika-class:** fast lip-sync suitable for short social clips.
- **Any model:** if native lip-sync is weak, the fallback is the §7 pipeline — locked audio + a dedicated lip-sync pass on a realism-graded still beats re-rolling whole generations.

## 9. 2026-12-03 additions — spell names the way they sound

*Source: NOLGIA, "How to make realistic AI videos" (read in full 2026-12-03). Extends §7's upstream workflow — it does not replace it.*

- **Spell brand and proper names phonetically in dialogue.** Write the name the way it is said, so the model knows how to pronounce it: NOLGIA's street prompt writes *"That's the nol-jia workflow"* — the brand spelled as it sounds. A misread name means another take, and a line that runs past the end of the shot means another take: keep lines short enough for the seconds you picked, and put the phonetic spelling in the dialogue block itself, not in a note the model may ignore.

## 10. 2026-12-05 additions — the voice-first talking-ad workflow

*Source: Creatify, "Why AI Generated Ads Look Fake and 7 Fixes That Work" (Dec 2, 2026 — read in full 2026-12-05). Vendor-tested on Creatify's own Aurora 2.0 / Boreal-H3 models; the workflow principles transfer to any audio-driven avatar pipeline. Extends §7 (lip-sync decided upstream) and §9 (phonetic spelling) — it does not replace them.*

In a talking ad the giveaway is usually the sound, not the picture: lips a beat late, a stiff read over a smiling face, an accent that doesn't fit the face, a voice cut off before the call to action. Viewers hear the fake before they see it. The fixes all come down to **the order you build the ad in**:

- **Lock the voice first, then build the video around it.** Start from the final, approved voiceover and let the face follow it — mouth, eyes, breathing, head and hands follow the audio. The failure mode this kills: video models that generate the voice along with the picture return your uploaded audio *changed* (an extra word, a shifted tone, a mispronounced brand name), which is fatal for a legal-checked script. On Creatify's Aurora 2.0 the uploaded audio comes back unchanged (vendor validation: 99.97% waveform correlation, 0 ms offset; SyncNet LSE-C 9.14 — vendor's own numbers, treat as their claim, not an independent benchmark). The general rule: **treat the voice track like the final cut** — get it approved before any video exists, and every version after that, in any format or language, starts from the same read.
- **Write the script the way it is spoken.** Voice models read exactly what you type, symbols included: write numbers and brand names as a person says them — *"twelve ninety-nine"*, not *"$12.99"* — and spell unusual brand names phonetically in the script (extends §9), then check that one word on playback. A price written as digits is a pronunciation the model has to guess.
- **Match the portrait to the voice.** A calm portrait paired with a loud, excited voice looks wrong even when the lips are perfect. Pick a spokesperson whose mood fits the read: a relaxed, smiling creator for a warm testimonial, a sharper look for a fast product pitch. Face and voice are one casting decision, not two.
- **Name the accent for each speaker.** Write the accent into the prompt instead of leaving it to chance — *"Speaker 1, warm Texas accent."* A Texas face with a London voice breaks the spell on the first line. For two-person dialogue, name each speaker, their accent, and who talks on which lines; the model picks a fitting accent from the reference and the prompt.
- **Use one portrait for the whole ad.** The same portrait from the first line to the last, so the face stays consistent start to finish — switching faces between scenes is one of the fastest ways to make a talking ad look stitched together (cross-ref: video-generation §8 consistency rules).
- **Run the script in one take — do not chunk and stitch.** Cutting the script into short pieces and stitching the clips makes the energy reset at every join and risks clipping the call to action. Generate the whole read in one take (Aurora 2.0 holds up to 59 seconds of speech in one take; Boreal-H3 takes reference-audio clips up to 15 seconds each for two-speaker/product/camera-move shots). **Direct the performance in one line** while you are at it: gaze, gestures and pace in a sentence — *"warm, eye contact with the lens, one gesture per sentence."*
- **Three-spot export check.** Before exporting, check the three spots that separate talking ads that look real from the rest: (1) the **hard consonants** — lips must close on every p, b and m (cross-ref §3, bilabial closures); (2) the **first line** — the accent must match the speaker; (3) the **last second** — clipped audio shows up there first. And the two workarounds that do *not* work: dubbing a new voiceover over a clip whose lips were timed to a different voice (the mismatch is visible), and regenerating until it lands (each try costs credits and the next take can drift again).

---

## 11. 2026-12-10 additions — review lip-sync at slow speed; dialogue-in-prompt models

*Sources: Flova, "How to Create Realistic AI Videos: The Complete 2026 Workflow" (Dec 9, 2026, read in full 2026-12-10); Artlist, "Happy Horse 1.1" help page (published Jun 21, 2026, read in full 2026-12-10). These extend §§3, 7 and 10 — they do not replace them.*

- **Review the mouth against the audio at slower playback.** At full speed a half-beat lip-sync slip hides inside the motion; at 0.5× it is visible on every syllable. Before approving a speaking clip, play it back slow and watch the mouth against the audio — the check costs seconds and catches the slip that full-speed review misses. (Flova. Pairs with §10's three-spot export check: slow playback is how you *run* the hard-consonant spot-check.)
- **On joint audio-video models, write the dialogue in the prompt — the mouth follows the words.** HappyHorse 1.1 (Alibaba, Jun 2026) generates dialogue, ambient sound, music and Foley in the same pass as the picture, with phoneme-level lip-sync in seven languages; for talking-head shots, put the spoken lines directly in the prompt and the audio and lip-sync are generated to match them. The same rule applies to any model in this class (Veo 3.1, Seedance 2.5): the lines are prompt content, not a post-production dub. (Artlist help page; cross-ref video-generation §7 HappyHorse row.)
- **Lip-sync only activates when the face is visible — in image-to-video, the source image must show a face.** On HappyHorse 1.1, image-to-video lip-sync does nothing if the start frame has no visible face; the model cannot sync a mouth it cannot see. Before generating a speaking shot from a still, check the start frame: face readable, mouth unobstructed, eyes open. A back-of-head or profile start frame is a silent shot whatever the prompt says. (Artlist help page — a model-specific precondition worth checking on any lip-sync model, not just HappyHorse.)

## 12. 2026-12-14 additions — dialogue markup is a grammar now; chunk-level direction

*Sources: NVIDIA SANA-Video 2.5 model card (read in full 2026-12-14); SenseTime SenseNova Realita press release (read in full 2026-12-14) + repo via search results. These extend §§7, 10 and 11 — they do not replace them.*

- **Write dialogue as tagged markup, not quoted prose.** On SANA-Video 2.5 (and the MiniMax-H3 prompt format it follows), each line is `<d>[English] …</d>` attached to a speaker ID and voice description — "the head chef with a deep, gravelly voice (S1) says: <d>[English] Almost there.</d>" — and the prompt explicitly forbids rendering the lines as subtitles while allowing text naturally present in the scene. The tag does three jobs at once: it binds the line to one mouth, sets the language, and separates spoken words from scene description so the model does not paint them on screen. On any joint audio-video model, adopt the same discipline even without literal tags: speaker + voice + exact line, one line per speaker turn, and an explicit no-subtitles clause.
- **Match the mode to who owns the voice.** SenseNova Realita's three modes are the cleanest statement of the choice every talking-avatar workflow now offers: Ref2VA (model invents voice from a text description — fastest, least control), RefA2V (your finished audio drives the face — full control of words/timing, §10's voice-first workflow), RefA2VA (your text, a reference recording's timbre — voice cloning, with the consent/licensing duties that carries). Pick deliberately per job; do not drift into RefA2VA with someone else's voice reference.
- **Direct motion in sub-second beats on streaming models.** Realita accepts a new motion prompt every 17 frames (~0.71 s); expression changes, gestures and camera moves are cued per chunk, not baked into one long prompt. Keep each cue to one change ("smile", "turn to camera", "raise the cup") — stacked cues inside one chunk are the streaming equivalent of an overloaded shot prompt.


## 13. 2026-12-18 additions — Eleven Lipsync: dubbing gets a mouth; the script must keep its length

*Sources: DEV Community (Paul Lovelace), "ElevenLabs Eleven Lipsync Is Live" (Dec 17, 2026, read in full — limits checked against ElevenLabs' announcement and docs on Dec 18, 2026; affiliate disclosure in source). Search-result corroboration: Faceless AI Guide, Tested Intelligence, AdGraam (Dec 17–18). ElevenLabs' own pages were not fetched directly this pass — flagged. These extend §§7, 10 and 11 — they do not replace them.*

- **A dedicated re-mouthing stage now exists: source video + replacement audio → same footage, new mouth.** ElevenLabs launched **Eleven Lipsync** on Dec 17, 2026, its first lip-sync model, live in ElevenAPI, ElevenCreative and its hosted MCP, pairing with Dubbing v2.5 (90+ languages). It changes **only the mouth and lower face of each active speaker**; listeners in a two-shot and faces in reaction shots keep their original expressions while speech plays. That listener-preservation is the realism point (§§3–5): the classic dub failure is not only the speaker's mouth, it is everyone else mouthing along. QC a dubbed two-shot by watching the listener first.
- **The model redraws the mouth, not the timing — line length is a script constraint.** Each speaker's new lines must keep close to their original length; a translation running ~20% longer is a script problem before it is a model problem. Audio must not exceed the video (up to 1 s overrun is trimmed, longer fails). Write/trim the dub script to the original line durations *before* generating audio (§10's voice-first discipline, now with a hard clock), and re-voice fixes (an ad hook, one replaced line) work only inside the original line's slot.
- **Shoot/choose footage the model can hold.** Vendor-documented weak shots: faces in profile, hands or microphones in front of the mouth, fast motion, quick cuts, unclear who is speaking. Best: longer, steady, mostly front-facing shots in good light. There is **no speaker selection** in a multi-person scene, and it is pre-recorded only — no real-time, no still-image animation, no avatar generation. For a catalogue: up to **60 min at ≤1080p / 15 min up to 4K**, 3 GiB per file, MP4 out at source duration/resolution, **2 concurrent jobs (5 Enterprise)**, processing typically several times the runtime — localisation is an overnight queue, not a batch button. Failed jobs are not charged, so test the hardest shot first.
- **Unpublished price = unbudgetable catalogue.** Billing is by source-video duration (4K higher than ≤1080p) but ElevenLabs published **no per-minute rate** at launch; anyone quoting one is ahead of the docs (one search-result source quoted $3.30/$4.95 per minute — unverified against docs, not briefed from). Budget the known half (Dubbing v2.5 reported $2.20/source-minute/language: a 10-min video × 3 languages = $66 dubbing alone) and confirm the Lipsync rate inside your workspace before committing a catalogue. Compliance gate: the API is **not available to zero-retention workspaces**; HIPAA, EU and India data residency are not supported.

---

## 14. 2026-12-20 additions — The muted lip-read test: measure articulation, but never trust the meter alone

*Source: Chernev (Aifnet), "Lip Readers Are Good Teachers but Blind Critics" (Dec 2026, arXiv:2612.05183, read 2026-12-20). One MetaHuman character, one TTS voice, one non-blind viewer, no human study — a protocol to borrow, not a benchmark to quote as general. Extends §§3, 7 and 13.*

- **QC technique — mute it and make a lip reader score it.** Automatic lip readers (e.g. auto_avsr, AV-HuBERT) reading the muted clip give a measurable articulation score where eyeballing gives vibes. In the study, on 60 unseen Harvard sentences, word error fell from 75%/78% (plain engine render) and 54%/67% (stock LatentSync 1.6) to 22%/32% after lip-reader-supervised fine-tuning; the no-lip-reader control stayed at 68%/77%, isolating the gain. Practical version for any talking-head pipeline: fixed held-out sentence set, muted scoring before/after each change, paired per-clip comparison — and retire each test set after one read so you never tune to your own test.
- **Blind-critic warning (the important half).** Defects a human spotted immediately — flicker, an alignment twitch, flat expression, smudged mouth interior — moved reader scores by at most 0.03 nats at first-noticed size, against a >1 nat training gain; blurring the mouth even made it *more* readable. A metric can certify articulation while the face still looks wrong. Rule: lip-read score gates articulation; a human watching at full size gates believability. Never ship on the number alone (same shape as the independent-reviewer rule).
- **Fixes that measured clean, for diffusion lip-sync stages:** temporal smoothing of per-frame face alignment (the twitch source), temporal co-denoising of overlapping windows (seams/stutter), rendering at native frame rate, and a mouth-reconstruction term trained on renders lit to show teeth (mouth interior) — each with no net readability loss. Budget anchor: the full documented recipe used ~$73 of rented GPU time.

## 15. 2026-12-29 additions — Full-duplex avatars: listening-while-speaking is a realism dimension; four stills prove nothing (Duo 1.2)

*Added 2026-12-29 (daily update v1.6.15). Source read in full: alfw.ai, "Duo 1.2 Claims Indefinite Video Generation" (Dec 28, 2026), itself based on first-hand reads of the inclusionAI Duo-1.2-distill Hugging Face model card and the Duo streaming-branch README (both Dec 28, 2026). Vendor claims, no independent benchmark read; not run by URI. Extends §13–14: those judge a finished dub; an interactive avatar must also be judged while the conversation is still happening.*

- **The new realism surface is turn-taking, not just lip-sync.** Duo is a full-duplex avatar: it perceives audiovisual input while responding in real time, takes turns and can be interrupted (Intent decides when to speak; Realization renders audio+video). QC for any interactive avatar must therefore test behaviour a lip-sync pass never sees: interruption mid-sentence (does it stop, listen, and resume sensibly?), backchannel timing, silence handling, and answers about what the camera currently sees (a v1.2 claim, published without scores).
- **"Infinite length without degradation" needs a degradation test, not hero frames.** The v1.2 claim is illustrated by four frames from one three-hour session (00:00:17, 00:57:51, 02:23:54, 03:00:05) with face and background consistent — but four stills cannot show drift-and-recovery or motion decay between them, no degradation metric/failure rate/second session is published, and the frames are not attributed to a specific checkpoint. URI test for any long-session claim: sample frames densely (not four), include motion segments at start/middle/end, score identity + background + lip-sync at each sample, name the exact checkpoint, and run at least a second session before repeating the claim.
- **Step count is a configuration, not a result.** The distilled/quantized packages specify 4 sampling steps vs 50 for the causal base (92% fewer), but the distill card lists no benchmark scores and no latency figure — quality preserved vs quality traded is unstated. Also note the packaging trap: the distilled package is a Realization overlay, not a standalone model; it requires the causal-base bundle (Intent, codecs, speech models, backbone). Never quote "4 steps" as speed or quality evidence, and check overlay-vs-base dependencies before budgeting a download or a render plan.
- **Access honesty:** the supplied streaming profile specifies eight NVIDIA GPUs (Intent TP4, Realization TP8, four Codec lanes), one active session per replica by default, and the launcher enables `trust_remote_code` — the repo itself warns to use only trusted checkpoints. Code is Apache 2.0; weights carry their own LICENSE/NOTICE terms (initialized from MiniMax H3) — read them before planning commercial use. Treat Duo 1.2 as a research/interactive-avatar route to evaluate, not a production talking-head replacement.
