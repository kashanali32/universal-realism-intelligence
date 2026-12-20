# Lenses — Focal Length, Aperture, and Optical Behaviour

*Purpose: give the agent the optical language of real photography — what each focal length and aperture actually does to an image — so lens choices are physical decisions, not decoration.*

## Focal lengths — what each one does

| Focal length | Field / feel | Physical behaviour to expect | Use for |
|---|---|---|---|
| **24mm** | Very wide | Noticeable edge stretch, exaggerated near–far scale difference, converging verticals if tilted | Tight interiors, architecture with context, dramatic environments |
| **28mm** | Wide | Phone-main-camera territory; deep focus, slight face distortion at selfie distance | Selfie/POV, casual documentation |
| **35mm** | Wide-normal — the reportage default | Environmental storytelling: subject + place in balance, mild edge stretch | Street, documentary, environmental portraits, everyday scenes |
| **50mm** | "Normal" — closest to human-eye perspective | Minimal distortion, honest proportions | Snapshots, street, environmental portraits, "this is just what it looked like" |
| **85mm** | Short telephoto — the portrait standard | Flattering compression, natural facial proportions, background melts at wide apertures | Faces, portraits, interviews, product-with-person |
| **100mm macro** | Extreme close-up | Razor-thin depth of field, texture at full frame | Eyes, skin texture, jewellery, product detail, insects/food detail |
| **135–200mm** | Telephoto | Heavy background compression (background looks pulled close and huge), subject isolated at distance, visible heat-haze/compression at extremes | Candid-at-a-distance, wildlife, sports, compressed city layers |

**Compression is real geometry, not a filter:** at 200mm, a mountain behind a person genuinely appears enormous relative to them because of camera distance. At 24mm the same mountain shrinks. Prompt the *distance* the look implies: `shot from across the street on a long lens, background compressed` vs `shot close with a wide lens, background receding`.

## Aperture and depth of field

| Aperture | Depth of field | Reads as |
|---|---|---|
| **f/1.4 – f/1.8** | Razor-thin; one eye sharp, the other soft | Intimate portrait, night, deliberate isolation |
| **f/2.8** | Soft background, subject fully sharp, context still readable | Professional portrait/interview default |
| **f/4 – f/5.6** | Subject + near environment sharp | Groups, lifestyle, editorial |
| **f/8** | Most of the scene sharp | Street, travel, documentary |
| **f/11 – f/16** | Deep focus front-to-back | Landscape, architecture |

Rules:
- **Depth of field must match the claimed device.** A phone cannot produce f/1.4 bokeh natively — phone "portrait mode" blur has hard, cut-out edges and errors around hair/glasses; if the brief is a phone, either accept deep focus or name portrait-mode behaviour explicitly.
- **Shallow DoF everywhere is an AI tell.** Real photographers stop down when the environment matters. Reserve wide apertures for faces, night, and isolation.
- **Bokeh is optical, not Gaussian blur:** highlights become discs (cat-eye toward corners on fast lenses), edges of discs can be bright-ringed, and blur increases with distance from the focus plane — never a uniform background smear.

## Optical imperfections — the realism layer

Real lenses are flawed in specific, repeatable ways. Naming one or two (never all at once) is a strong anti-AI lever:

- **Corner softness** — edges resolve less detail than the centre, especially wide open. AI images are suspiciously perfect corner-to-corner.
- **Chromatic aberration** — purple/green fringing on high-contrast edges, strongest near frame corners. Typical finishing value ~0.3–0.8 (subtle). Absent CA on a "fast lens at f/1.8" claim reads digital-clean/AI.
- **Vignetting** — gradual corner darkening, strongest wide open on fast/wide lenses. Subtle (~0.15 as a starting point in post). 
- **Barrel / pincushion distortion** — straight lines bow outward (wide) or inward (long tele). Doorbell/action cams: extreme barrel (fisheye).
- **Perspective distortion** — from *camera distance*, not the lens itself: close wide shots stretch noses and foreheads; distant tele shots flatten faces. A "big nose" selfie is a 28mm-at-arm's-length fact.
- **Focus breathing** — framing subtly zooms as focus changes (many stills lenses; cinema lenses are corrected). Relevant in video focus pulls.
- **Focus transitions** — real autofocus hunts: overshoots, settles, sometimes locks on the wrong plane (background instead of eyes) before correcting. Manual focus creeps. A focus pull that is instant and perfect reads synthetic.
- **Lens flare** — only when a bright source is in or just out of frame; veiling glare lifts blacks near the source. Unmotivated flare is decoration, not realism.
- **Rolling shutter** (sensor behaviour, lens-adjacent): verticals lean/skew on fast pans, propellers and fast hand motion bend. Specify when it matters.

## Body anchors — what naming a body buys you

| Body | Behaviour bundle it activates |
|---|---|
| **Canon EOS R5** | Clean modern full-frame digital, accurate colour, smooth roll-off, high-resolution detail |
| **Sony A7R** | Clinical sharpness, high-resolution editorial detail, clean digital rendering |
| **Leica M11 + 35mm Summilux** | Rangefinder street aesthetic: 35mm framing discipline, characterful rendering, manual-focus zone discipline |
| **Hasselblad (medium format)** | Slower, deliberate editorial look: richer tonal roll-off, shallower DoF at equivalent framing, fine detail |
| **"shot on iPhone [model]"** | Small-sensor bundle: deep focus, HDR tone-mapping, oversharpening, shadow noise — the UGC/social realism anchor |

Naming gear "tells the AI what physical tool captured the image" instead of asking it to "make it realistic."

## Prompt-ready fragments

```
85mm lens at f/1.8, one eye in focus, background highlights as soft discs,
slight corner softness
```
```
35mm lens at f/8, deep focus, mild edge stretch, subject small in a real place
```
```
200mm telephoto from across the street, background compressed and looming,
heat shimmer in the far distance
```
```
28mm phone lens, everything in focus, near-edge facial distortion at arm's length,
oversharpened edges, noise in the shadows
```
```
100mm macro, razor-thin focus plane across the iris, every lash and pore resolved,
focus falling off within millimetres
```

## Anti-patterns

- ❌ Lens named, aperture and light missing — flat AI light with a fancy caption.
- ❌ f/1.4 blur on a phone/CCTV/doorbell claim.
- ❌ Uniform background blur with no distance falloff and no highlight discs.
- ❌ Perfect sharpness to all four corners on a fast wide-open lens.
- ❌ Wide lens used from far away (nothing happens — wide must be close) or telephoto claimed from two metres (impossible framing).
- ❌ Flare, CA, vignette and distortion all stacked — pick the one or two the device/aperture actually produces.

---

## v1.1.1 (2026-11-30) — The geometry coherence check (nigo-studio R10)

Lens, shot size, subject distance and subject spacing form ONE geometry and must be mutually possible: a 40mm lens cannot hold two people 4 m apart in a waist-up two-shot. **Pre-flight test:** for any prompt naming a focal length plus a multi-subject framing, check the geometry can physically exist. When it doesn't work, change the shot size — not the adjectives.

---

## 2026-12-20 additions — Name + visible traits: the bare millimetre number does not steer the model

*Source: Angarum Media, "Cinematic AI Video Prompts: Why Yours Look Like TV" (checked Dec 19, 2026, read in full 2026-12-20), citing Yuan et al., "Generative Photography" (CVPR 2025) and Google's Veo 3.1 prompting guide. The arXiv paper itself was not read directly this pass — flagged. Extends the focal-length and prompt-fragment sections above; consistent with image-generation §3 (film stock name + recipe).*

- **Evidence for the rule:** researchers testing image models found they cannot reliably tell a 24mm request from a 70mm one when given the number alone; Google's own Veo guide therefore specifies lens *types* (wide-angle, macro, shallow depth of field) rather than millimetres. So write every gear term as **name + what it looks like**: `long-lens look, background compressed and soft behind him` or `wide-angle look, close to her face, the room bending at the edges`. Millimetres may ride along, never alone.
- **Same rule for film stock — trait table (write the traits next to the name):** Kodak VISION3 500T = tungsten-balanced (3200K), fast, night interiors, warm lamps in frame, cool shadows, fine visible grain, red glow around bulbs. 250D = daylight-balanced, daylight exterior, natural colour, subtle grain. 50D = daylight-balanced, finest grain, bright sun, very fine grain, rich saturated colour. The traits are what the model can render; the name is only an anchor.
- **Halation is a named, promptable trait:** the red-orange glow around bright lights when light bounces back through film — prompt `fine 35mm grain, soft red halation around the bulbs`; if the model ignores it, add grain + halation in the edit where the amount is controllable. Pair with 24fps + 180-degree-shutter motion blur for the film (not TV) motion signature.
- **Honest limit:** no published same-seed test was found proving "Kodak 500T" wording alone changes output; the source's own A/B (gear name vs traits vs both) was still running. Until that lands, traits-first is the evidence-backed default, not a proven prompt hack.
