# Quality Control — Multi-Stage Realism Evaluation

**Purpose:** The scoring framework and checklists used to evaluate any URI output before it ships — and to decide what to fix, in what order, when it fails.
**Used by:** The Realism Decision Engine (`realism-decision-engine.md`, Q10) to select the QC route; every creative-domain module as its final gate; human reviewers benchmarking URI vs non-URI output (see `../examples/evaluation-examples.md`).

---

> **Evidence (module):** confidence: medium · source: practitioner + URI benchmark runs 001–004 · status: partially-tested (single-rater, non-blind to date) · limits: scores are judgement aids, not measurements; executable pre-screen in `tools/qc/` covers technical properties only. Schema: `research/evidence-policy.md`.

## 1. The framework

Evaluate in three stages:

1. **Stage A — Finish (media only).** Apply camera error in the fixed order of §5 below. Never score an unfinished generation as if it were final, and never finish before de-flickering.
2. **Stage B — Dimension scoring.** Score the 12 dimensions in §2, 0–100 each, against the band definitions. Record the score per dimension — never report only a total.
3. **Stage C — Checklist pass.** Run the per-medium checklist in §4 literally, item by item. A checklist failure feeds back into the matching dimension's score.

**The critical-failure rule (absolute):** a high average must not hide a critical failure. **Any single dimension scored below 50 = the output FAILS, regardless of the total or average.** Fix the failing dimension's *cause* (see `anti-ai-slop.md`) and re-evaluate; do not compensate by polishing other dimensions.

## 2. The 12 dimensions

Score what the dimension *means* below; use the bands in §3.

| # | Dimension | What is being judged |
|---|---|---|
| 1 | **Physical plausibility** | Weight, contact, momentum, cause-and-effect: objects compress/displace what they touch; motion accelerates and decelerates; nothing floats, slides or passes through anything else. |
| 2 | **Environmental authenticity** | The place has a history: wear, repair, clutter with logic, varied windows/signage, boring areas. Passes the "could this place exist and age like this?" test. |
| 3 | **Human realism** | Skin behaviour (uneven, multi-scale), gaze/blink behaviour, physical emotion tells, hand anatomy, breathing, age-appropriate detail. |
| 4 | **Camera authenticity** | One capture device, consistently expressed: focal behaviour, depth of field, noise, motion grammar (handheld bands / locked / gimbal / drone inertia), shutter-consistent blur. |
| 5 | **Material realism** | Each material behaves as itself under this light: metal sheen varies, leather has grain, fabric creases at joints, glass reflects/refracts plausibly. No "materials without memory." |
| 6 | **Lighting consistency** | ONE source explains all shadows, highlights and catchlights; shadow directions agree; mixed sources are motivated and visible in frame. |
| 7 | **Spatial coherence** | Layered depth (foreground anchor / midground / background fade), correct perspective and scale, objects occluding each other correctly, no plane bleeding. |
| 8 | **Temporal consistency** *(video/sequences)* | Identity identical first vs last frame; no flicker, exposure jumps, morphing, disappearing objects or changing architecture across time/cuts. |
| 9 | **Color authenticity** | Colour follows a named film/sensor behaviour or a motivated grade; skin tones plausible for the stated light; no default saturation/teal-orange cast. |
| 10 | **Contextual accuracy** | Place, era, culture and use are right: signage logic, vehicle ages, dress, business types, design content that fits the actual subject and audience. |
| 11 | **Design quality** *(web/slides/UI)* | Hierarchy from contrast and spacing; a real type scale; layout chosen from content; every flourish passes the motivated-move test; data is real and sourced. |
| 12 | **Absence of artifacts** | No melting edges, garbled near-readable text, extra/malformed fingers, warped jewellery/glasses, spectral smoothness or other generation fingerprints visible at delivery size — and at 100%. |

## 3. Scoring bands

Apply the same bands to every dimension:

- **90–100 — Convincing.** Survives inspection at 100% / frame-stepping by a reviewer who knows the medium. Only nitpicks remain; causes are consistent throughout.
- **75–89 — Usable.** Reads real at delivery size and normal viewing; flaws appear only on deliberate close inspection (a slightly uniform skin zone, one soft background object). Ship after checklist pass.
- **50–74 — Suspect.** A casual viewer may not name it, but the "something's off" feeling is present: one cluster of tells (see `anti-ai-slop.md`) is visible — e.g. light mostly consistent but one shadow disagrees; hands fine in most frames, unstable in one.
- **Below 50 — Fail.** A visible tell cluster, a physical impossibility, identity drift, or a broken cause. Output does not ship in this state, whatever the other scores are.

**Scoring discipline**
- Score the *worst sustained moment*, not the best frame. For video, frame-step the hardest 2 seconds (hands, speech closures, cuts).
- Score at two sizes: delivery size and 100%. A dimension must hold at both to reach 90+.
- When dimensions conflict (e.g. raising sharpness helps Material but hurts Camera authenticity), record both scores honestly; never average the conflict away.
- A score is a diagnosis, not a grade: every score below 75 must name the cause and the fix from `anti-ai-slop.md`.

## 4. Per-medium checklists (run literally, after scoring)

### Photo
□ One light source explains all shadows/highlights/catchlights □ Skin texture uneven (pores fade in shadow; T-zone ≠ cheeks) □ No uniform pore/freckle pattern □ Hands: finger count, joints, contact □ Teeth individually varied, not uniform white □ Eyes: single consistent catchlight; gaze target makes sense □ Text/signage legible-or-blurred, never almost-readable □ Jewellery/glasses/fabric edges don't melt □ Background objects make functional sense □ Frame edges carry chromatic aberration/softness/grain — not perfect to the corner □ Passes at thumbnail AND at 100%.

*Why both sizes:* a generated portrait can pass at thumbnail size and fall apart at full screen; real phone photos win on small consistencies — inconsistent pores, uneven highlight falloff, plausible creasing (https://medium.com/@azhan77168/why-ai-portraits-still-look-fake-and-what-actually-helps-ec44e7168b4b). Skin uniformity is the most documented single tell (https://getimg.ai/blog/why-ai-skin-looks-fake-how-to-make-it-real).

### Video (watch at 1×, then frame-step the worst moments)
□ Identity identical in first vs last frame □ No exposure/flicker jumps □ One primary motion only □ Feet contact, no sliding □ Hands stable in every appearance □ Blinks irregular and tied to beats; gaze fixates/jumps, never drifts □ Bilabial closures hit on P/B/M words □ Breathing visible at rest □ One camera grammar throughout □ Wind/light direction consistent across hair, cloth, trees, shadows □ Cuts hide the joins — short shots, never one stretched generation.

*Reference numbers for the performance items:* blinks ~15–20/min, closing ~80 ms and opening ~150 ms, ~1 in 8 a double blink (https://abratabia.com/ai-talking-characters/facial-animation.php); gaze fixations ~0.2–1 s separated by saccades (https://domer.io/blog/lifelike-gaze-behavior-ai-video-workflow); ~40 phonemes map to ~10–15 visible mouth shapes, and the bilabial closures are where mismatch is visible (https://interactiveprimer.com/concepts/computer-science/computer-animation/facial-and-learning/lip-sync).

### Web / slides
□ Run the ban-list in `anti-ai-slop.md` §Web/UI and §Slides literally □ Search the copy for filler words (seamless, unlock, elevate, delve) □ Every number has a source □ No invented testimonials, logos or claims □ Titles on slides are full-sentence action titles, not labels □ Charts are native/editable with real data, one claim per data slide with a source line (https://plusai.com/blog/how-to-make-ai-slides-that-dont-look-like-ai-slop/) □ Text sits on plain backgrounds with contrast ≥ 4.5:1 (3:1 large text).

## 5. Finishing order (Stage A procedure — order matters more than settings)

1. **Clean + de-flicker first** — later steps amplify shimmer; 24–30 fps generations tend to be steadier than the same prompt at 60 fps.
2. **Step resolution** — clean → 1080p → 4K only if needed; jumping small → 4K amplifies artifacts; check stills after live-action-tuned upscalers, which can invent detail.
3. **Add camera error, subtly, in physical amounts** — grain that varies with ISO and lives in shadows/lower midtones; gradual vignette (~0.15 as a starting value); chromatic aberration on high-contrast edges near corners (~0.3–0.8) plus corner softness; halation (~0.2+) around bright sources; flare/veiling glare ONLY when a bright source is in or just out of frame; motion blur consistent with the stated shutter; slight lens distortion appropriate to the stated focal length. (Reference values from the ComfyUI PhotoFilmGrain node: gaussian grain intensity ~0.022–0.025; luminance-dependent grain ~0.1–1.0 and more realistic because it derives from image luminance like real sensor noise; adaptive grain 0.8–1.5 for portraits — https://comfy.icu/node/PhotoFilmGrain.)
4. **Compression realism LAST** — export through the actual delivery pipeline (platform upload, target codec/bitrate) and QC *that* file.
5. **Stills:** apply grain/aberration/vignette as a deterministic post pass rather than re-rolling generations (https://www.versely.studio/blog/grain-flare-and-vignette-against-the-ai-sheen).

## 6. Honesty limits of QC

- QC measures *perceived realism against real-world causes*. It does not measure, target or defeat detection systems. Detector science is documented factually in the research base (frequency-domain artifacts, pixel statistics, EXIF/provenance — https://afip.org/guides/ai-image-detection/) so reviewers understand the landscape; URI scores must never be reported as "detector-proof" or "indistinguishable" claims.
- Where a platform or jurisdiction requires labelling synthetic media, apply the label. A QC pass is about quality, not concealment.

---

## 7. 2026-11-30 additions — six separate video checks; the human baseline

*Source: Superdirector, "How Do You Make an AI Video Look Real?" (citing Revid's quality-check framework and a 2024 CSIS study), read 2026-11-30.*

- **Judge a clip on six separate checks, not one overall impression:** (1) subject consistency, (2) background consistency, (3) temporal flicker, (4) motion smoothness, (5) imaging quality, (6) prompt adherence. Each has its own failure sign and its own fix — match the fix to the actual failure. A higher-resolution render will not repair an impossible grip, and a grade cannot restore an identity that changes across frames. This sharpens Stage B/C: score and fix per check, never by "overall feel."
- **Pause at four points, not just the worst moments:** watch at normal speed, then pause at the **opening, midpoint, ending, and any suspicious transition** — the pause is where you catch the failures smooth playback hides. (Supplements §4's "frame-step the worst moments" with fixed inspection points.)
- **Why consistency is the hard part:** a survey of generative-video evaluation methods found leading models above **97% on motion smoothness** while overall consistency stays around **26–28%**. Smooth movement is the part models already do well; everything that has to stay the same is what still fails. Weight QC time toward consistency checks (1), (2) and (3) accordingly.
- **The human baseline (do not over-claim):** in a 2024 CSIS study, adults told synthetic from authentic media apart correctly **51.2% of the time — barely above chance**. A polished clip cannot be treated as proof that an event happened. Realistic does not mean deceptive: decide what the clip claims before polishing it, and label AI content where a platform requires it.

---

## 8. 2026-12-01 additions — repair vs regenerate; viewing-size test; variation batches

*Sources: Media.io, "How to Make AI Video Look Real" (read 2026-12-01); Luma, "How to Prompt Realistic AI Videos" (read 2026-12-01).*

- **Repair vs regenerate — decide by defect, not by hope.** Enhancement can fix a stable-but-soft render; it cannot fix structure. Use this table at the Stage B/C decision point:

  | Defect | Repair | Regenerate |
  |---|---|---|
  | Soft but stable image | Enhance after approval | Not usually necessary |
  | One weak cut point | Trim, or cover with B-roll | Only if the action itself is essential |
  | Minor colour mismatch | Grade and match | No |
  | Temporary background distraction | Mask, crop, local cleanup | If geometry collapses |
  | Face or body morphing | Only for a very short isolated frame | Usually yes |
  | Incorrect hand contact | Cut before contact, or composite | Yes, when central to the shot |
  | Impossible camera path | Rarely | Yes — and simplify the camera prompt |
  | Character identity drift | Replace the affected shot | Yes — and improve the references |

- **Test at the intended viewing size AND at full resolution.** A small social clip hides minor background errors but makes faces and on-screen text central; a cinema or desktop frame reveals texture crawl and geometry defects. A clip that passes at phone size and fails at full frame has not passed — run both checks before approving.
- **Generate in batches of 3–5 variations per prompt; comparison is the workflow, not a workaround.** Pick the best 1–2 takes, note what made them successful, and refine the prompt for the next round from that note — do not re-roll the same prompt hoping for a better draw. (Luma's production workflow; applies to every model, and pairs with prompt-discipline §8's one-change-at-a-time iteration.)

## 9. 2026-12-03 additions — the take-budget rule

*Source: NOLGIA, "How to make realistic AI videos" (read in full 2026-12-03) — a tested Seedance 2.5 short, three shots, take counts recorded. Extends §8's variation batches — it does not replace them.*

- **Retakes scale with actions per shot — budget takes by action count, not by optimism.** In NOLGIA's tested short, a 2-action shot took **3 takes**, a 4-action shot took **4**, and a 6-action shot (walk, line, hail a taxi, two people getting in, second line, car driving away) took **10**. The 3–5 variation batch in §8 is the floor for simple shots; a busy shot needs a bigger budget. When scoping a sequence, count the actions per shot first and price the takes accordingly — a shot with six actions is not a one-roll shot.
- **Change one thing per take; check the big four before judging the rest.** Watch each take for the face, the hands, the wardrobe and the era before judging anything else — a take that fails one of those is a failed take whatever else it got right. When a shot keeps missing its framing or its place, add a locked still first: it is cheaper to fix a picture than a video (see video-generation.md §14, plan-first pipeline).

## 10. 2026-12-04 additions — the video post pass; yield budget; the 10-second test

*Sources: invideo, "Make AI-Generated Video Look More Realistic" (read in full 2026-12-04); Predis.ai, "How to Make a Realistic AI Video: 5 Tells to Fix First" (published Nov 4, 2026, updated Nov 11; read in full 2026-12-04, citing Runway's January 2026 perception study and T2VPhysBench — see movement.md §11). These extend §5 (finishing order) and §8 (repair-vs-regenerate) to video — they do not replace them.*

- **The video post pass — upscale first, then soften, grain, grade, in that order.** Raw generations are over-sharp, over-saturated and too clean on skin and motion (Seedance 2.0 named as the worst offender for waxy skin). Run every kept clip through this order: (1) **upscale first, before any grading** — a video-tuned upscaler (Topaz Astra in invideo's pipeline) cleans temporal artifacts and restores detail without exaggerating the AI sharpness the way generic upscalers do; (2) a **very light gaussian blur**, just enough to take the digital edge off; (3) a **35mm-style grain overlay at roughly 20–40% opacity** — the grain breaks the smoothness on skin and gradients; (4) a **grade that pulls saturation down 10–15%, lifts the blacks slightly, and pushes a warm or teal cast** depending on the scene. This is the video counterpart of §5's stills finishing order — same principle (order matters more than settings), different numbers.
- **Sound is half the pass, not an afterthought.** A silent or music-only clip reads as fake even when the image is solid. Layer a **room-tone bed under every shot** (traffic hum, wind, refrigerator buzz, distant chatter) plus diegetic detail (footsteps, fabric, the exact sound a prop makes when it hits the floor). Perception studies cited by Predis: viewers rated silent video lower on visual quality and engagement with the picture unchanged, and on small screens better audio raised perceived video quality while better video had no significant effect on perceived audio. Extends video-generation §10.4/§13 sound guidance into the post pass: if the model gave you no room tone, add it in the edit.
- **Yield is a budget line, not a failure — ~25% of generated clips are editorially usable.** In invideo's documented productions, **41 of 164 clips** made the final cut of one 3-minute episode, with an average of just **5 seconds used per 15-second generation**. Plan for roughly **3 generations per usable shot** and run the post pass only on the cleanest takes — do not try to rescue every clip. Pairs with §9's take-budget rule (retakes scale with actions per shot) and §8's 3–5 variation batches: the batch is the floor, the 25% yield is the planning number for a whole sequence.
- **The 10-second test — the field check before budget goes behind an ad.** Runway showed 1,043 people 5-second clips in January 2026 and asked real-or-AI: viewers were right only **57.1% of the time** — barely above chance — but clips of **people were judged correctly 58–65% of the time**, while AI animals and buildings fooled viewers *more often than real footage did*. People shots are where QC time goes. Before publishing, watch the ad on your phone, once with sound and once without, and answer five questions: (1) Do faces and hands hold their shape the whole time? (2) Does everything move like it has weight? (3) Do all the shadows agree on where the light is? (4) Does the sound match the room and the action? (5) Do the product, logo and clothes look the same in every shot? A "no" on any question points at the matching fix (people / motion / light / sound / drift). Then show it to one person who hasn't seen it and say nothing: if their first comment is about the product, you're close; if it's about a hand or a weird shadow, you know where to look.
- **Disclosure is part of the finish, not a footnote.** Realistic does not mean unlabeled: YouTube labels photorealistic AI content automatically when creators don't disclose it; TikTok's policy asks creators to label realistic AI content and can apply a label itself; Meta may require its "AI info" label; EU labeling rules for AI-generated material took effect in August 2026. Turn the label on and let the ad do its job — the fixes above remove distractions so viewers judge the product, not the pixels. (Predis, Nov 2026; policies change — check each platform's current rules before publishing. This is not legal advice.) Extends §7's "label AI content where a platform requires it" with the actual platform mechanics.

---

## 11. 2026-12-07 additions — the ordered QA checklist; the 20-attempt rule; the five-word failure log

*Sources: Orelon, "Photorealistic AI Video: A Practical Workflow Guide" and "Photorealistic AI Video: A Cinematic Workflow Guide" (both published Dec 3, 2026, read in full 2026-12-07). These extend §§4, 8 and 10 — they do not replace them.*

- **The ordered QA checklist — run it on every clip before it enters the edit.** (1) Play at full speed once without pausing — tells that vanish in stills appear instantly in motion. (2) Check hands, then eyes, then feet, in that order. (3) Look for texture drift — a surface that changes pattern mid-clip. (4) Verify shutter and blur consistency with the neighbouring shots. (5) Confirm the grade matches across the sequence, not just within the clip. (6) Watch with sound off, then with sound on — problems hide in whichever mode you skip. (7) Check the first and last frame; cuts land on them. The recurring mistakes are predictable: prompting with style words instead of physical description, asking one generation to do too much, ignoring sound until the end, grading each clip separately, and chasing a perfect single take instead of cutting around an imperfect one. Editors solve in the timeline what generators cannot: two mediocre clips joined by a motivated cut will always beat one ambitious clip that falls apart at second four.
- **The 20-attempt rule — past roughly twenty attempts on a simple shot with no improvement, the problem is not the seed.** Change one variable per generation, batch three to five variations of the same brief, compare them side by side at the same playback size, and log what you changed. Past ~20 attempts with no improvement, stop rerolling and rewrite the brief — the description, the reference, or the duration is wrong. Plan for five to fifteen attempts per usable shot on complex subjects, fewer on simple ones. (Pairs with §9's take-budget rule and §8's variation batches: the batch is the floor, the take budget prices the shot, the 20-attempt rule is the stop condition.)
- **The five-word failure log.** Log why a clip failed in five words or fewer — "soft hands", "sliding feet", "plastic skin", "wrong shutter", "dead eyes". That log becomes more valuable than any tutorial, because it describes your subjects and your taste rather than someone else's demo reel. Keep the seeds and settings of anything that nearly worked alongside the log.
- **Cut on motion; deliver soft, not sharp.** Trim a frame or two into a movement to hide imperfections at the clip boundary and make the edit feel intentional. Deliver at a sensible bitrate with normal compression: a slightly soft, grainy export reads as footage, while a crisp, over-sharpened one reads as a render. (Extends §5's finishing order: compression last, and the delivery choice is part of the finish, not an afterthought.)

---

## 12. 2026-12-10 additions — interpolation ghosting; the high-density display rule; texture-boiling and background remediations

*Sources: Flova, "How to Create Realistic AI Videos: The Complete 2026 Workflow" (Dec 9, 2026, read in full 2026-12-10); therankmasters, "How to Create Realistic AI Videos? (2026)" (updated Dec 2026, read in full 2026-12-10, citing an arXiv eye-tracking study on how people watch AI-generated physical scenes). These extend §§8, 10 and 11 — they do not replace them.*

- **Frame interpolation: check for ghosting around moving subjects.** When motion looks choppy and you turn on high-quality frame interpolation, review the result specifically for ghosting — faint double edges trailing anything that moves. Interpolation invents in-between frames, and the invented frames smear exactly where motion is fastest. If ghosting appears, the interpolation is worse than the choppiness: turn it off and cut around the choppy beat instead. (Flova.)
- **Review on a high-density display — a laptop screen is a low-pass filter that lies to you.** Lower-resolution monitors smooth over micro-flicker and texture swimming, creating false confidence: a clip that looks polished on a laptop can break down on a 4K audience screen. Before shipping, review the finished footage frame by frame at full resolution on the densest display you have. (therankmasters. Extends §8's viewing-size test — phone size *and* full resolution — with the mechanism: the phone check catches what reads wrong small, the high-density check catches what the laptop hid.)
- **Texture boiling: enhance contextually, never sharpen.** When skin, hair, fabric or grass "boils" (high-frequency detail regenerated frame by frame without temporal locking), do not sharpen — sharpening worsens the swimming. Regenerate the detail in post with a context-aware enhancement, or regenerate the shot with a simpler prompt and pick the stable take. (therankmasters' remediation table; pairs with §10's upscale-first post pass — the upscaler must be video-tuned, not a sharpening pass.)
- **Background instability: separate the subject from the background.** When the background churns while the subject holds, stop regenerating the whole shot: generate or composite the subject over a stable plate instead. A locked background plate removes the model's hardest job (holding a whole scene still) and leaves it the one it does best (moving the subject). (therankmasters.)
- **The eye hunts for the seams — check motion boundaries first.** An eye-tracking study on how people watch AI-generated videos of physical scenes found gaze concentrates on **motion boundaries and interacting objects** — exactly where temporal and physics errors surface. In practice: spend your first QC seconds on the places where things touch, cross, or change direction (hands meeting objects, feet meeting ground, one body passing another), not on the middle of a static frame. (therankmasters citing the arXiv eye-tracking study; research note, not a technique — it tells you where to look, and it is why §11's checklist starts with hands, eyes, feet.)

---

## v1.1 Addendum (2026-11-30) — Acceptance gates and the regression rule

A URI version may claim it improves output only when all of these gates pass on the *same brief, same model, same settings class*, A/B against the unprocessed baseline:

1. **No critical failure:** no dimension under 50 in the URI output (the standing rule), **and** the camera relationship (Decision Engine Q0) is correct — a wrong camera relationship is an automatic critical failure even if it is not one of the 12 scored dimensions.
2. **Net win:** the URI output's weighted total is **≥ baseline** overall, and it does not lose any *critical-for-the-brief* dimension (declared in advance, per Q10) by more than 5 points.
3. **Replication:** the result repeats in **≥ 3 trials** of the same brief (generation is stochastic; one trial is an anecdote — Run 001 Trial 1 vs Trial 2 is the standing example).
4. **Regression rule:** if a URI version loses a gated A/B, the loss is recorded in the benchmark scorecard with the same prominence as a win, the failing mechanism is named, and the next version must address that mechanism before any new technique is added. Wins may not be cherry-picked across briefs.

**On pass rates:** URI does not publish a universal pass percentage. A "pass" exists only per benchmark, per model, under this protocol. Any aggregate claim requires ≥ 5 completed gated runs of the same task/model class (per `research/validation.md` §5). Claims of near-total reliability (e.g. "99.9%") for generative output are not made by this project, because no prompt system controls the model's sampling — URI controls the *inputs and the evaluation*, and reports measured results.

## 13. 2026-12-18 additions — three-tier quality gates (Floor / Reflex / Finish)

*Source: competitor landscape review 2026-12-18 (gate-tier concept observed in anti-slop design systems; rewritten in URI terms). Not every rule deserves the same force. Classify every QC finding into one tier before deciding whether output ships.*

- **Floor — hard blockers.** Physical impossibility, broken anatomy (extra/missing fingers, melted hands), identity drift, accessibility failure (contrast below 4.5:1 body text, unreadable type), invented claims/data, garbled near-readable text. A Floor failure = output does not ship, regardless of scores. This tier operationalises the critical-failure rule (§1): any dimension below 50 is automatically Floor.
- **Reflex — default rules, documented exceptions allowed.** One light source, uneven skin texture, motivated motion, real data in charts, ban-list patterns (`anti-ai-slop.md`). Breaking a Reflex rule is permitted only with a written reason tied to the brief (e.g. deliberate flat illustration style, beauty-brief retouching) recorded in the QC report.
- **Finish — polish checks.** Grain amount, vignette strength, corner softness, micro-contrast, spacing refinements. Finish items never block shipping alone and never compensate for Floor/Reflex failures; fix them last, in the §5 finishing order.

**Mapping the 12 dimensions (§2) to tiers** — a dimension's tier depends on severity: score <50 → Floor; 50–74 → Reflex (fix or document exception); 75+ with only nitpicks → Finish.

| Dimension | Typical Floor trigger | Typical Reflex trigger |
|---|---|---|
| 1 Physical plausibility | floating/interpenetrating objects | weak contact shadows |
| 2 Environmental authenticity | impossible place logic | too-clean, no history |
| 3 Human realism | malformed hands/eyes | uniform skin, dead gaze |
| 4 Camera authenticity | mixed capture devices | missing optical imperfection |
| 5 Material realism | material behaving as another | uniform wear |
| 6 Lighting consistency | shadow directions disagree | unmotivated fill |
| 7 Spatial coherence | wrong scale/perspective | flat depth layering |
| 8 Temporal consistency | identity morph/flicker | minor exposure drift |
| 9 Color authenticity | implausible skin under stated light | default saturation cast |
| 10 Contextual accuracy | wrong era/culture facts | generic signage logic |
| 11 Design quality | accessibility failure, fake data | template layout, filler copy |
| 12 Absence of artifacts | visible melting/garbled text | faint generation fingerprints |

**Gate order:** clear Floor → clear or document Reflex → Finish polish. Never polish Finish while a Floor item is open.

## 14. 2026-12-23 additions — upscale mode arithmetic: the headline jump belongs to the mode that can change faces (FLUX Video Upscaler V2)

*Source read in full: alfw.ai, "FLUX Video Upscale V2: 480p to 4K Is Creative-Only" (Dec 22, 2026), reporting BFL's Dec 22 announcement + Replicate/OpenRouter/Runware partner listings read first-hand by that author; BFL's own product/API docs still showed V1 limits on Dec 22. Extends §10's upscale-first post pass — it does not replace the order (upscale → soften → grain → grade).*

Black Forest Labs' **FLUX Video Upscaler V2** (Dec 22, 2026) splits upscaling into two jobs, not two quality tiers. **Precise** (≤3×) stays faithful to the source and sharpens it — BFL's directed mode for faces, products, brand assets and real people. **Creative** (≤5×) restores *and invents* fine detail, and BFL's own listing warns faces and products can drift. The advertised "480p to 4K in one pass" is a 4.5× short-side jump (480 → 2,160), so it fits only Creative's ceiling; Precise from 480p tops out at 1440p.

- **Do the mode arithmetic before buying the headline.** Faithful 4K needs a **720p-or-better source** (720 × 3 = 2,160). Below 720p, a 4K deliverable means accepting invented detail — treat that output as a regeneration, not a sharpening pass, and re-run identity/product/text QC on it (§11 checklist) before it ships. This is §26's exact-parts warning in post form: the mode that can reach the number is the mode allowed to change what was in the frame.
- **Route by what must not change.** Real person, product, logo, packaging text → Precise, and if the source is under 720p, deliver 1440p or re-generate at higher native resolution instead of forcing Creative to 4K. Generated scenery, landscapes, textures with no identity to protect → Creative is legitimate, with an optional steering prompt (a very short prompt is ignored in that mode).
- **Budget on output, not input.** Billing is per megapixel-second of *delivered* output (Precise $0.035, Creative $0.05, V1 pricing): ~$0.28/s Precise / ~$0.40/s Creative at 4K, so a 60 s 4K upscale is ≈$17 / ≈$24 before platform markup. Frame rate does not change the price. Quote the upscale in the shot budget the same way §9 budgets takes.
- **Limits that bite in a pipeline:** clips ≤60 s (up from 20 s), input ≤50 MB and ≤2560×1440, output frame capped at 13.75 MP (a 720p source reaches ~3.9×, not whatever factor was requested), source frame rate kept only up to 30 fps (60 fps returns at 30, 50 fps at 25 — check cadence after, §12 ghosting rule applies to any re-interpolation). Precise up to 2× faster than V1 (~20 s processing for a 20 s 4K clip, vendor figure).
- **Verify on the surface you pay through.** On Dec 22 BFL's own docs still described V1 (20 s, 1.5–3×) while partner listings carried V2 specs; BFL's "experts preferred Creative over Topaz Astra 2 / Magnific Natural" blind-test claim arrived with no expert count, clip count or margin — vendor claim, unweighed. Until the maker's docs move, the partner listing is the spec of record for that integration, and the preference claim is not evidence for switching §10's upscaler.

## 15. 2026-12-24 additions — Two-pass QC: prompt compliance ≠ photo plausibility; mirror, stray-print and set-level checks

*Added 2026-12-24 (daily update v1.6.10). Source read in full: Novoads, "Most Realistic AI Image Generator: One Product Photo and One Face Through Four Models" (test Dec 23, 2026) — two prompts × four models (GPT Image 2.6 Sunburst Medium, Nano Banana 3/Pro 2K, Seedream 5.5 1.5K), first try kept, two blind AI readers, pre-written checklist; vendor sells all four, sizes unmatched, n=1 per cell. Extends §11's ordered checklist.*

- **Score the two questions separately.** Following the prompt and passing for a photo are different verdicts: both Nano Banana bottles were plausible photos but lit from the wrong side (shadow right = sun left, opposite of brief) — invisible alone, obvious beside the next image on the product page; the two checklist-perfect bottles each had one shopper-visible giveaway. QC sheet needs a *compliance* column (light side, label lines, finger count as briefed) and a *plausibility* column (what a stranger points at), and a fail in either blocks ship for series/product work.
- **Mirror check is geometric, not vibes.** In the passing GPT Image bottle, the pump spout points right on the bottle and left in the mirror behind it — a mirror behind an object shows it pointing the same way. For every reflective surface: object vs reflection must agree on direction, handedness and count; also name every reflective shape (Seedream's round mirror merged into an unidentifiable straight-edged sheet). If the mirror adds no information, crop/skip it rather than QC it.
- **Read the print you didn't ask for.** Stray text appeared on a background jar, a fleece logo and down a label edge despite "no other text" — while every requested label line was spelled correctly in all eight images. Scan edges/backgrounds/garments for unrequested print at full size; requested text is no longer the weak point, unrequested text is.
- **Set-level light check.** Hold the candidate beside its series siblings before shipping: light direction, colour temperature and shadow side must match across the set (§11 viewing-size test, applied to the set, not the single frame). Also count fingers *and* contact — 3 of 4 hands came up short of "all five fingers visible" and one hand wasn't touching the product at all (product floating).
- **Model routing from this test (first-try, vendor-run):** product still → GPT Image 2.6 Sunburst first (5/5, cheapest); person holding product → Seedream 5.5 first (only five-finger grip), or 3 Sunburst tries for the same credits and keep the best hand. Re-run your own product through two models before settling — a rival hands test got 5/5 fingers everywhere, so first-try results bounce.
