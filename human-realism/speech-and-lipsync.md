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
