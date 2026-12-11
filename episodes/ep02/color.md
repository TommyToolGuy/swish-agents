# Episode 02: Gone · Color

Colorist notes for FCPX and the Seedance look words. Sources: `script.md` (FINAL), `locked-ep01-match-notes.md`, the locked Ep 1 frames in `ref-frames/` (0:56–0:83.5), `reference/new-assets/SUVBackSeat2018.md` (updated: side light, no backlight), `continuity.md` notes 5–6, and `bible/look-bible.md` (created on this pass).

## Where Ep 2 sits on the color arc

Ep 1 is the warmest Gardena gets until the finale: a golden-hour rooftop, then a soft, hazy, warm morning street. Ep 2 is **the first cold light in Swish.** Scene 1 puts us behind tinted glass: the warmth is still there, but it's outside, muted and receding, and the only light inside the car is a cold phone screen nobody picks up. Scene 2 is night: the warmth has shrunk to one floodlight pool on the court, with navy dark all around it. The grade says what the story says. The warm world is behind him; what's left for her is the court. That single warm pool is also the seed of Ep 40, the same court at night, at its warmest.

## Scene 1: The Back Seat · look: Tinted back seat 2018 (new)

### Seedance look words

First line (paste as is):
```
Vertical 9:16, photorealistic cinematic, 35mm film grain, soft hazy early-morning light through dark tinted glass.
```
Light sentence for the builder to place right after the location line (keep it in this order):
```
Inside, the cabin is cool, deep shadow with no lights on. Through the dark rear window, the street is a muted amber picture of the warm morning, a stop or two darker and less saturated: low warm sun from the side of the street lights the yellow house and the girl's face from the side, under a pale peach and lavender sky with soft haze; nothing outside is backlit or in silhouette. A faint sliver of warm sun falls through the closed side window. Rich, natural dark skin tones.
```
For the phone beats (16–30s), add:
```
The phone screen's cold white glow is the only light source inside the cabin; on the face-down phone it leaks out around the edges of the case as a thin halo across the black leather.
```
**Avoid these words in Scene 1 prompts:** "golden hour" (pushes it to orange sunset; the locked morning is pale peach), "backlit", "silhouette", "sun behind", "glare", "lens flare", "teal", "blue light", "neon", "moody blue". They either break the locked light direction or tint Dre's face.

### The layers (grade them separately)

FCPX build: one correction stack per shot. Use Shape Masks for the rear glass and the side glass, a Color Mask for skin, and adjustment order as below. Check every Scene 1 shot in the Comparison Viewer against the locked frames named.

**1. The street through the rear glass (0–16s)**
- **The rule: same hue as Ep 1, less of it.** The street must be Ep 1's street (match 0:69, 0:80.5, 0:83.5) seen through smoked glass: the same hues, lower luma and chroma.
- Exposure 1 to 1.5 stops under Ep 1 at 0s, drifting to about 2 stops by 16s as the haze and the distance take over. Saturation about 65–70% of Ep 1's.
- Hue: amber, not gray. The locked tint seen from outside (0:77) reads gray-neutral; from inside we hold more warmth on purpose, so the audience feels the morning they're leaving. Global white balance on the glass layer: a hair cooler than Ep 1 (look of about 5000–5300K against Ep 1's 4500–5000K) while the highlights keep their peach.
- **Watch for green.** Privacy tint often casts green-olive. If Seedance renders it, neutralize the magenta-green axis on the glass layer only (Color Wheels midtones toward magenta) before anything else.
- Light direction: side-lit. The yellow house front and Nia's face keep a lit side and a shade side. If a take reads as backlit (a bright sky behind a dark figure), it's a reject, not a grade fix.
- Contrast: low, soft, with the haze lifting the far end. Blacks through the glass est. 8–12 IRE (veiled by the glass), highlights est. 55–65, never above the cabin's brightest seam glint by much: the glass is a dim picture, not a light box.
- The sky at the top of the glass: pale peach low, lavender higher, as at 0:82. Don't let it go white.
- The red bike stays the strongest chroma in the glass, muted to about 70% like the rest.

**2. The cabin (all shots)**
- Cool, deep, unlit. Shadows (lift wheel) toward blue-cyan, gently: the leather reads black with a cool sheen, not blue. Midtones barely cooler than neutral. Gain neutral.
- Blacks est. 2–3 IRE. Leather seams, stitched panels and the hoodie's texture held at 4–8 IRE so the black hoodie separates from the black leather (a soft Luma Curve toe, not a lift).
- Darker than Ep 1's street by design, but **not darker than the Ep 1 window close-ups (0:71–0:75) on Dre's face**. The car is dark; he isn't lost in it.
- Vignette: soft, top-heavy (the headliner) and on the right of frame (the empty seat). Never on Dre's face or the rear glass.
- Warm sliver: the one warm touch inside. A narrow, soft strip of light, about 3200–3800K, low intensity. Let it catch the chrome sill line, the edge of the hoodie or one plane of his face. Keep it faint: it should be noticed on a second viewing.

**3. Dre's skin (the protected layer)**
- Reference: his face at 0:71 and 0:73 (soft, near-neutral, warm-brown). In the car he's about half a stop under that and a touch cooler, **never grayer**.
- Color Mask on skin; hue on the vectorscope skin line or just warm of it. Pull the cabin's cool cast out of the face (or keep it to the shadow side only). Add 5–10% saturation back in the low mids (Luma vs Sat) because he's underexposed.
- Key side est. 25–35 IRE in the hero oner (he's a soft foreground shape at 0–3s, so he can sit lower, about 15–25, until the rack focus arrives on his face at 3–11s). Shadow side keeps texture at 10–12 IRE or more.
- Eyes: keep a catchlight. The "eyes slide toward his right shoulder" beat (3–11s) dies if the eyes are mud. A small Shape Mask lift (+2–4 IRE) on the eye line if needed.
- Lips and the sheen on his cheekbones stay. No smoothing.

**4. The phone glow (16–30s)**
- One white point: neutral-cool, about 7000K, low chroma (the season's phone standard, `bible/look-bible.md`). Not blue. Not violet.
- 16–19s, face up: the screen is the brightest thing in the cabin (est. 80–90 IRE on the screen), but it's a small source. On Dre it reads only as a faint lift under the chin as it dips. Cap the cool cast on his skin per the look bible's rule 5.
- 24–30s, face down: the halo leaking around the case, about 30–45 IRE where it touches the leather, falling off fast. It's the only motion of light in the shot. When it dies, the leather goes back to the cabin's 2–4 IRE: let the audience feel the dark. When it relights in the last second, it comes back at the same white and level, no brighter.
- FCPX's "NIA" caller ID: grade the title to the screen's white, a hair of blur and glow so it sits in the glass, not on top of it.

**5. The man's hand and the watch (19–24s)**
- A white man's hand in his forties: natural, slightly ruddy, not gray or waxy in the cool cabin. Its own skin mask if needed.
- The heavy gold watch: the one piece of **warm metal** in the cabin, a dull gold glint as it crosses the console. It pays off in Eps 31 and 33, so keep it readable but not jewelry-ad bright (keep its glints under the screen's level).
- The charcoal cuff: neutral charcoal, a step lighter than the leather so the arm separates.

**6. Grain**
- Match the locked Ep 1 grain: fine, soft and even. Same overlay, same size and strength as the Ep 1 street. The shadows will make it look heavier; pull its strength back about 10–15% in the cabin so it reads the same.

### Beat by beat

| Time | What the grade does |
| --- | --- |
| 0–3s (hook) | The first frame cuts against Ep 1's last image (0:83.5, Nia's handheld close-up reaching). Her face in the glass must be **the same warm honey hue** as 0:83.5, just 1 to 1.5 stops darker and about 30% less saturated. The audience should feel "we turned around", not "different day". Dre is a soft dark shape, low (15–25 IRE), with no cast. |
| 3–11s | As she recedes, the glass drifts darker and hazier (a slow keyframed fall of about half a stop over 8 seconds). As the focus racks to Dre, his skin layer rises into its target (25–35 IRE). The glass behind him must never out-shine his face once he's in focus. |
| 11–16s | Empty street: the glass at its dimmest and haziest, still amber. Hold. Nothing moves in the grade. |
| 16–19s | First cold light. The screen is a hard cool white against all that warm-gray, and the contrast should feel like a small shock. |
| 19–24s | The hand and the watch cross: the only warm metal. The screen glow travels with the phone; its spill moves off Dre's lap and onto the leather. |
| 24–30s | The halo on the leather, Dre's hand six inches away (the hand gets the same skin protection as his face: warm-brown, knuckle texture visible at about 15–25 IRE). Halo dies: true dark, about 1.5 seconds. Relight: same white, same level. CUT. |
| FCPX fallback (cut at 11s) | The fresh shot of his face is matched to the oner's 11s frame: skin, glass level and haze identical. If the two Seedance takes differ, match the new one to the oner, not the other way around. |

### Shot-matching

**Against the end of Ep 1 (the critical match).** Ep 2 opens on the reverse of 0:80.5–0:83.5. Load 0:83.5 and 0:80.5 into the Comparison Viewer.
- Nia's skin: same hue (vectorscope angle identical), lower luma and chroma.
- The yellow house and the sky: same hues (butter yellow, peach to lavender), muted.
- Haze and contrast: Ep 1 is already low-contrast with milky blacks. The glass layer keeps that softness; only the cabin gets deep blacks. If the whole frame ends up contrasty, the cut will read as a different film.
- Grain: identical structure.
- Dre: match his skin to 0:71/0:73, half a stop under. The last time the audience saw him he was soft, cool-neutral and sad at the window; he should be the same boy in the same light, now in the dark.

**Scene 1 against Scene 2.** They don't match and shouldn't: morning versus night, behind glass versus out in the open. What ties them:
- The phone white (below).
- Skin: Nia's skin in the floodlight and Dre's in the cabin both sit on the skin line with the same care. The two leads get the same respect from the grade in opposite light.
- Grain: the same 35mm fine grain family across both scenes (Scene 2's as filmed is likely to be a touch heavier in the navy; leave it).

**Against Ep 3.** Ep 3 cuts to 2026 Seattle and Vegas (cool daylight, the pro world). Ep 2's warm-pool ending is the last 2018 warmth before eight years of cool, which helps that cut land.

### Notes and flags

- **The sun's side (minor, for the builder and the location scout; it doesn't block).** The script and the updated asset put the warm sliver through the curb-side window (frame left). But the yellow house is on the curb side and its front is lit, so the sun must come from across the street, which is the driver's side (frame right). Strictly, direct sun would enter through the frame-right glass and land on the inboard side of Dre's face and the middle cushion. In grade either side works if the sliver stays faint. If a take puts it frame right, accept it: it lands where the phone ends up, so warm light and the cold glow meet on the same leather. Don't reject a take for which side the sliver is on; do reject any take with backlight.
- Seedance may give the cabin a blue cast that reaches Dre's face. That's fixed in grade (the skin layer) if the face still has its texture. Reject a take if his face comes out gray-blue with no detail, because a grade can't put back what isn't in the image.

## Scene 2: Six Hours · look: Rowley Park at night (as filmed, grade only)

Not regenerated. The Seedance words below are the as-filmed ones, recorded for the package; nothing here changes the prompt. All the work is in FCPX. I haven't seen the Scene 2 footage, so the targets below are aims, to be confirmed against it.

### Seedance look words (as filmed, verbatim)
```
Vertical 9:16, photorealistic cinematic, 35mm film grain. Night at @RowleyPark, the outdoor court lit by one floodlight.
```
If a Scene 2 shot ever has to be regenerated, use the same line and add: `One tall floodlight casts a single warm pool of light on half the court against deep navy shadow, palms silhouetted against a navy sky. Rich, natural dark skin tones.`

### Grade notes
- **Two zones.** A Shape Mask (feathered wide) on the floodlight pool: warm, amber-gold, the look of about 3200–3600K. Outside it, navy: push the lift and gamma toward deep blue in the shadows only; leave the gain alone so the lamp stays warm. The sky behind the palms is navy, not black: about 3–6 IRE with visible blue.
- **Contrast:** high. True blacks in the dark half (0–3 IRE), the pool's floor about 40–60, the lamp itself allowed to bloom with highlight roll-off (no hard clip edge).
- **0–5s, the phone ECU (her phone):** the screen at the same neutral-cool white and roughly the same relative level as his phone in Scene 1. Her thumb gets the warm floodlight on the back of it and the cold screen on the pad. Background (if any reads) is navy-dark and warm-pool soft.
- **5–15s, Nia shooting alone:** she moves in and out of the pool. In the pool: warm, saturated, with the floodlight's top-down sheen on her forehead and cheekbones, rolled off. At the pool's edge: her shadow side goes dark but keeps its texture; **navy never fills her face.** Coach Ray at the chain-link fence is likely at the edge of the light: keep him readable, warm key side, the fence casting soft shadow lines across him (welcome, don't clean them out).
- **15–25s, Ray's medium close-up:** a man in his sixties with deep skin and gray in his beard. Hold warmth and texture in the skin, keep his eyes catching the light, and keep the gray of his hair and beard neutral (not blue from the night, not yellow from the lamp).
- **25–30s, the jump shot and the net:** slow motion, the ball rising out of the pool into the dark and dropping through the chain net. Let the chain catch warm glints from the lamp. Per the script, cut to black on the snap. The last warm thing on screen is the net glinting in the floodlight.
- **Grain:** as filmed. Don't add more; match Scene 1's strength only if the as-filmed footage came out noticeably cleaner.
- **Vignette:** stronger than Scene 1, so the frame falls off into the navy toward the edges, centered on the pool.

## Skin-tone protection for the teen leads

| Who, where | Risk | Protection |
| --- | --- | --- |
| **Dre, in the cool, tinted cabin** (Sc 1) | Underexposure plus a cool cast turns deep skin gray or blue-gray; the black hoodie against black leather swallows his silhouette | Skin Color Mask with hue on the skin line; +5–10% saturation in the low mids; key side 25–35 IRE, shadow side 10 or more; catchlights kept; cool spill only on the shadow side; hoodie texture separated from the leather by a toe curve, not by lifting blacks |
| **Dre, in the phone glow** (Sc 1, 16–19s) | Screen light turns the chin and lips violet-blue | The screen white stays neutral-cool and low chroma; on skin, a value lift with a capped cool cast |
| **Nia, through the tint** (Sc 1, 0–16s) | Tint plus haze plus distance make her face gray, olive or muddy; she shrinks to a few pixels | The glass layer keeps Ep 1's hue (honey, warm); remove green on the glass first; desaturate the world about 30% but keep her face at about 80% of Ep 1's chroma (a soft Color Mask on her skin inside the glass layer); her lit side stays lit (she is side-lit, never a silhouette) |
| **Nia, in the floodlight** (Sc 2) | The warm lamp pushes skin orange-red, clips the forehead; the navy outside the pool dyes her shadow side blue | Pull orange saturation back 5–10% in skin (Hue vs Sat); highlight roll-off on foreheads and cheekbones; the navy shadow tint is masked out of skin; the shadow side dark but textured (12 IRE or more), never blue |
| **Nia, in her phone glow** (Sc 2, 0–5s) | The cold screen on warm-lit skin can make the thumb look gray | The screen white stays neutral; warm on the back of the thumb, faint cool on the pad, both natural |

## The morning-to-night mirror: the two phone glows

The script and continuity (note 1) are clear: this is a mirror across a day, not one call seen from both ends. The grade makes the mirror visible without faking continuity.

- **Same light, opposite surroundings.** Both screens are the same neutral-cool white (about 7000K, low chroma) at a similar relative brightness. What changes is the world around them:
  - **Morning (his):** the warmth is outside the glass, muted and receding; the cabin is cool; the cold screen is the only light **inside** with him. Cold inside, warm outside.
  - **Night (hers):** the warmth is the one floodlight pool she stands in; the cold is the screen in her hand and the navy dark beyond the pool. Warm around her, cold in her hand.
  - So the phone is the cold light both times: in his world it's the only light he has left, in hers it's the one cold thing in the only warm place she has. The court keeps her warm; the phone doesn't.
- **His glow is hidden, hers is shown.** His ends face down, a halo leaking around the case. Hers opens as an extreme close-up of the full screen. Keep his halo dimmer and more diffuse than her screen, so the second reads as "the same light, now seen in full, from the other side of the day".
- **The cut.** Scene 1 ends on the halo relighting on dark leather; Scene 2 opens on her lit screen. A graphic match (glow to screen) is welcome, as the script says: match the white point exactly and keep the frame positions close. But the surroundings must flip immediately, from black leather to warm-lit thumb and navy dark, so the cut reads as hours passing, not one continuous call. No dissolve, no title, no time super. Nia's V.O. "I called eleven times. Then I stopped counting." carries the hours.

## Checklist for the FCPX pass

- [ ] Comparison Viewer: Sc 1 at 0s against locked Ep 1 at 0:83.5 and 0:80.5 (Nia's hue identical, 1–1.5 stops down, about 30% less chroma).
- [ ] Dre's face in Sc 1 against 0:71/0:73 (the same skin, half a stop down, not grayer).
- [ ] Glass layer free of green; side light present; no backlight.
- [ ] Hoodie separates from the leather.
- [ ] Phone white matches between his screen (16–19s), his halo (24–30s) and her screen (Sc 2, 0–5s).
- [ ] The "NIA" title graded into the screen.
- [ ] The gold watch reads as warm metal, under the screen's level.
- [ ] Sc 2: navy kept out of faces; floodlight roll-off on foreheads; Coach Ray readable at the fence.
- [ ] Grain matches the locked Ep 1 grain across both scenes.
- [ ] Vectorscope: every face on or just warm of the skin line.
