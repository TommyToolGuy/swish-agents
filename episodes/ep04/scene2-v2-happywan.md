# Ep 4 Scene 2 v2 · HappyWan prompts (5 generations, cut to 45s in FCPX) · Writer A reconcile pass 2 (Dec 15)

The scene intercuts two places and stacks four hard basketball beats, so it's split into five generations to keep the ball physics clean. One 45s generation would drift.

**Lights on (Will, Dec 15):** every light in the facility is on in every gym, hallway, lobby and weight-room shot, and it stays that way. Fully lit is not flat: the prompts ask for contrast from the fixtures (hot overhead pools on the hardwood, glass reflections, shallow depth of field, the doorway backlit by the hallway). Midnight reads through emptiness, silence and echo. Only the parking garage is night, under its fluorescent tubes.

**Title:** "Under One Light" stays. It lands through the one figure in the backlit doorway (C); nothing in the picture is dimmed for it.

**What Nia knows:** nothing in A names Dre. She learns it's him from the jumper in C.

Cut order in FCPX:
| Scene time | Source | Generation time used |
| --- | --- | --- |
| 0–6.5 | A (garage) + **B1 audio 0.2–1.8** laid under it at 0.6 | A 0–6.5 |
| 6.5–12.5 | B1 | B1 2.0–8.0 |
| 12.5–20 | B2 | B2 0–7.5 |
| 20–24.3 | A (hallway) | A 6.5–10.8 |
| 24.3–29.6 | B3 | B3 0–5.3 |
| 29.6–45 | C | C 0–15.4 |

**The hook's sound and off-screen line:** A's own sound has a hard rim rattle booming down through the concrete at 0.0 (keep it; it's the first sound of the scene) and a wordless distant shout at 0.6–2.2 so Nia's stop and listen land on cue (mute the shout). Eli's "Ain't nobody coming to see you!" is generated on camera at the start of B1 (0.2–1.8), so it's in his voice. In FCPX, lift that audio, lay it under A at 0.6s, and treat it as heard from below: high-pass, a long concrete reverb, about −12 dB. B1's picture for 0–2.0 is not used.

**Image references:**
- Nia's Ep 4 outfit panel (`nia-hotel-outfit.md`, with the brown basketball)
- Dre: his look from Will's B1 generation (Dec 17): navy headband, gray tee, black shorts over white compression tights, navy socks and shoes. Use `ref-frames/B1_dre_fullbody_6.0s.jpg` and `B1_dre_closeup_3.0s.jpg` (blur the chest logo on the tee first), or the @Dre25Practice v2 sheet for face and headband.
- Eli's v2 sheet (crop it to his face and the late-night gym look)
- @PracticeFacility
- @ParkingGarage (generation A only)

**Voice references:** attach `Nia_voice` (A and C). There's no Dre reference yet (Will, Dec 17): generate B1 first with no voice reference, so HappyWan builds Dre's voice from the description, then save a clean clip of his B1 lines as `Dre_voice` and attach it to B2 and C. Eli has none yet, so his voice is generated from the description in the prompts; once you have a take you like, save it as `Eli_voice`.

**V.O. is not in the prompts.** Nia's three narration lines are added in the edit at 2.5–6.5, 29.7–37.7 and 39.7–45 (see `scene2-v2.md`). Her mouth stays closed in the garage and at the doorway; she speaks only in the hallway. The line times inside the prompts are locked so the cut can't push a live line into a V.O. or into the 1.3s of hum before "Nia?".

---

## A: Nia's walk (generate at 11s; cut to 0–6.5 and 6.5–10.8)
```
Vertical 9:16, photorealistic cinematic, 35mm film grain. NIA: a 24-year-old Black woman, professional point guard, 5'9", lean athletic build, warm medium-brown skin, high cheekbones, sharp confident eyes, long knotless braids in a high ponytail, in an oversized plain white crew-neck T-shirt to mid-thigh, plain black basketball shorts and plain white sneakers, a standard brown basketball with black seams under her right arm. No logos or text anywhere. Only this one woman appears.
[0-6.5s] Tracking shot moving backward ahead of her at waist height: at midnight she is already walking, a few steps away from her parked car, a plain dark sedan with no badges and no license plate visible, across a near-empty underground parking garage, gray concrete pillars and painted lines, cool white fluorescent tubes buzzing overhead, toward the brightly lit glass elevator lobby of a modern pro basketball practice facility glowing at the far end. Her face is set and tired, her mouth closed. At 0.0s a hard, echoing rim rattle booms down through the concrete from somewhere above. At 0.4s she stops dead and looks up at the concrete ceiling, listening, and the camera settles on her face; from 0.6s to 2.2s a distant, wordless man's shout and laugh echo down from above. At 2.5s she walks on, faster, her mouth still closed, the camera tracking with her toward the bright lobby.
[6.5-11s] Same tracking shot, now inside: she walks down a brightly lit, empty hallway, hot pools of light from the ceiling fixtures on the floor, past the lit glass wall of an empty weight room with reflections in the glass, toward a pair of open gym doors, bright light beyond. She mutters under her breath, rehearsing, not to anyone. At about 6.6s, in Nia's voice, low and a little awkward: "Hey. Long time." At about 7.9s she shakes her head once and says, in Nia's voice, dry: "No. Too nice." At about 9.1s, harder, in Nia's voice: "Eleven calls. Not one back." At 10.6s a rim rattles just ahead; she stops talking and slows, listening.
Sound: her footsteps and the fluorescent hum; at 0.0s one hard rim rattle booming down through the concrete; one distant wordless shout and laugh echoing down from above at 0.6s; in the hallway, the echo of a ball pounding hardwood and sneakers squeaking ahead, growing louder. No music, no score. No subtitles, no on-screen text.
```

## B1: The swat (generate at 9s; use 2.0–8.0, plus the 0.2–1.8 audio for the hook)
```
Vertical 9:16, photorealistic cinematic, 35mm film grain. Inside a high-end pro basketball practice facility at midnight, every light on: hot pools of overhead light on the polished hardwood, reflections in the glass backboards, black and silver walls with teal and navy accent lighting on, shallow depth of field, completely empty and quiet except for two men playing one-on-one. No one else is there. DRE: a 25-year-old Black man, 6'5", long and lean with broad shoulders, deep brown skin, short low fade with a sharp line-up, a trimmed full beard, a small diamond stud in his left ear, a thin gold chain, in a navy headband, a sweat-soaked plain heather-gray crew-neck T-shirt with no logo, plain black basketball shorts over white three-quarter compression tights to mid-calf, navy crew socks and navy-and-silver basketball shoes. ELI: a 27-year-old Filipino-American and Black man, 6'4", lean and wiry, warm tan-brown skin, shoulder-length dark twists tied back in a half-up knot, a thin mustache and short chin beard, no earrings, a sleeve tattoo of ocean waves and a sunburst on his left arm, in a plain black sleeveless shirt with cut-off sleeves, plain black shorts, plain white socks and low-top basketball shoes in a coral-pink to yellow to teal gradient with black angular slashes. No logos or text anywhere.
[0-2s] Chest-height shot from the baseline behind the rim, pushing in: at the top of the key Eli works a tight snake dribble, grinning, and at about 0.2s calls out, in Eli's voice (quick, laughing, a young Bay Area man): "Ain't nobody coming to see you!" In the foreground Dre stands straight up on the left block beside the open lane, under the rim, hands at his sides, not in a defensive stance, not in Eli's way.
[2-3.5s] At about 2.2s Dre answers deadpan, unbothered, looking up at the empty rafters rather than at Eli, in Dre's voice (a 25-year-old man from Los Angeles: smooth, low and confident, a deep, warm baritone with a slight husk, unhurried, never loud): "Never needed a crowd."
[3.5-4.6s] Eli drives down the open lane straight past Dre's hip; Dre lets him go by without moving his feet.
[4.6-5.6s] Slow motion at rim level: Eli rises for a layup; Dre pivots late on his planted feet, jumps straight up from where he stands and pins the ball flat against the glass backboard with his right hand as it rises, before it touches the glass, without touching Eli's body or arm. Dre never runs.
[5.6-6.8s] Real time: the ball drops straight down into Dre's hands. He lands holding it and walks it back toward the top without looking at Eli, saying at about 6.1s, in Dre's voice, deadpan: "My building."
[6.8-9s] Dolly zoom on Eli's face under the basket: the camera pushes in while the lens widens, his face holding the same size as the bright, empty gym stretches away behind him. His reaction is small and understated: a short stunned exhale through his nose, eyebrows lifting slightly, a disbelieving half-smile, eyes a normal size, mouth closed or barely parted. Not cartoonish, no gasp.
Sound: sneaker squeaks echoing in the empty gym, the slap of the ball against the glass, breathing, the hum of the lights. No music, no score. No subtitles, no on-screen text.
```

## B2: The handle and the pull-up (generate at 7.5s)
```
Vertical 9:16, photorealistic cinematic, 35mm film grain. The same practice gym at midnight, every light on: hot pools of overhead light on the hardwood, reflections in the glass backboards, shallow depth of field, empty and echoing. The same two men only: DRE (a 25-year-old Black man, 6'5", long and lean with broad shoulders, deep brown skin, short low fade with a sharp line-up, trimmed full beard, small diamond stud in his left ear, thin gold chain, a navy headband, a sweat-soaked plain heather-gray crew-neck T-shirt with no logo, plain black basketball shorts over white three-quarter compression tights to mid-calf, navy crew socks and navy-and-silver basketball shoes) and ELI (a 27-year-old Filipino-American and Black man, 6'4", lean and wiry, warm tan-brown skin, dark twists tied back in a half-up knot, thin mustache and short chin beard, wave-and-sunburst sleeve tattoo on his left arm, plain black cut-off sleeveless shirt, plain black shorts, plain white socks, coral-pink to yellow to teal gradient shoes with black slashes). No logos or text anywhere.
[0-3.3s] Medium shot at knee height, 50mm, both men head to toe. Dre sits in a wide, low stance at the wing and works the ball between his legs and out wide on his right side at knee height, again and again, his hand on top of the ball, eyes up on Eli. Eli crouches in a defensive stance, reaching, and at about 0.2s says, in Eli's voice (quick, laughing, a young Bay Area man): "Come on, Seven. I'm right here." At about 1.8s Dre, still dribbling, bored, in Dre's voice (deep, warm, deadpan): "I know. Stay there."
[3.3-3.7s] Dre snaps one hard, low crossover from his left hand to his right in front of his shins. All at full speed, real time, no slow motion: Eli's plant foot gives way and he catches himself with one hand on the floor.
[3.7-5.4s] Dre takes one dribble, gathers, rises straight up, sets the ball above his forehead and releases at the top of his jump with one hand; he holds his follow-through as the ball arcs high and drops cleanly through the white net.
[5.4-7.5s] Eli, still down on one hand, pats the hardwood with his palm and at about 5.6s says, in Eli's voice: "Floor's wet." He looks at his dry palm, a beat, and at about 6.7s says, in Eli's voice: "Floor's not wet."
Sound: ball pounding hardwood, sneaker squeaks echoing in the empty gym, the swish. No music, no score. No subtitles, no on-screen text.
```

## B3: The dunk (generate at 6s; cut to 5.3)
```
Vertical 9:16, photorealistic cinematic, 35mm film grain. The same practice gym at midnight, every light on: hot pools of overhead light on the hardwood, reflections in the glass backboards, shallow depth of field, empty and echoing. The same two men only: DRE (a 25-year-old Black man, 6'5", long and lean with broad shoulders, deep brown skin, short low fade with a sharp line-up, trimmed full beard, small diamond stud in his left ear, thin gold chain, a navy headband, a sweat-soaked plain heather-gray crew-neck T-shirt with no logo, plain black basketball shorts over white three-quarter compression tights to mid-calf, navy crew socks and navy-and-silver basketball shoes) and ELI (a 27-year-old Filipino-American and Black man, 6'4", lean and wiry, warm tan-brown skin, dark twists tied back in a half-up knot, thin mustache and short chin beard, wave-and-sunburst sleeve tattoo on his left arm, plain black cut-off sleeveless shirt, plain black shorts, plain white socks, coral-pink to yellow to teal gradient shoes with black slashes). No logos or text anywhere.
[0-1.6s] Low tracking shot at knee height, moving alongside Dre as he attacks from the wing with the ball in his right hand: one hard dribble, a long gather step, and a one-foot takeoff a stride inside the paint. Eli jumps with him to contest.
[1.6-3s] Slow-motion orbit at the peak: the camera circles a quarter turn around both men in the air, the hot overhead lights behind them. Dre has the ball cocked behind his head in his right hand, Eli's arm reaching up beside him.
[3-6s] Real time: Dre slams the ball straight down through the rim with his right hand and hangs on the rim for one beat; the rim flexes. Eli lands on his back foot, laughing in disbelief, and between 3.7s and 5.1s says, in Eli's voice (quick, laughing, a young Bay Area man): "Who you dunking for? It's midnight!"
Sound: the dunk's rim clang echoing around the empty gym, sneakers, Eli's laugh. No music, no score. No subtitles, no on-screen text.
```

## C: Nia at the door, the stop, the walk-out (generate at 16s; cut to 15.4)
```
Vertical 9:16, photorealistic cinematic, 35mm film grain. The same practice gym at midnight, every light on: hot pools of overhead light on the hardwood, reflections in the glass backboards, the teal and navy accent lighting on, shallow depth of field, open double doors at the near end onto a bright hallway that backlights the doorway. Completely empty except for three people. NIA: a 24-year-old Black woman, professional point guard, 5'9", lean athletic build, warm medium-brown skin, high cheekbones, long knotless braids in a high ponytail, oversized plain white T-shirt, plain black shorts, plain white sneakers, a standard brown basketball with black seams under her right arm. DRE: a 25-year-old Black man, 6'5", long and lean with broad shoulders, deep brown skin, short low fade with a sharp line-up, trimmed full beard, small diamond stud in his left ear, thin gold chain, a navy headband, a sweat-soaked plain heather-gray crew-neck T-shirt with no logo, plain black basketball shorts over white three-quarter compression tights to mid-calf, navy crew socks and navy-and-silver basketball shoes. ELI: a 27-year-old Filipino-American and Black man, 6'4", lean and wiry, warm tan-brown skin, dark twists tied back in a half-up knot, thin mustache and short chin beard, plain black cut-off sleeveless shirt, plain black shorts, plain white socks, coral-pink to yellow to teal gradient shoes with black slashes. No logos or text anywhere.
[0-6s] Over Nia's shoulder from the open doorway, her shoulder and braids soft in the foreground, backlit by the hallway; she stands alone in the bright door frame. Deep in the frame on the bright court, Dre, his back to camera and his face never seen, drives left on Eli, snaps a sharp step-back dribble and rises for a jump shot over Eli's late hand, high set point above his forehead, high release, follow-through held; the ball arcs high and drops through the net at about 2.9s. Then a dolly zoom on Nia's face in the doorway: the camera pushes in as the lens widens, her face holding still while the long, bright, empty gym stretches away behind her; her mouth is closed, her expression restrained and natural, eyes a normal size.
[6-9.8s] At 6.0s Eli sees her first and freezes mid-step. Dre pulls the ball from under the net, turns toward the doorway and freezes. The squeaks stop; everything is still and quiet. Close-up of Dre, a hot pool of overhead light on the sweat on his face, his eyes fixed on her, silent until, at about 9.4s, he says softly, in Dre's voice (deep, warm, slightly husky), barely above a whisper: "Nia?"
[9.8-12.6s] Nia stares at him for a beat, silent, her face still, mouth closed. At about 11.4s she turns and walks out into the bright, empty hallway. At about 12.0s Eli, beside Dre, gives him one small push between the shoulder blades and tilts his head toward the door. Dre doesn't move.
[12.6-16s] The ball slips from Dre's hands. Pull back: the camera pulls slowly back and up from the court to a high wide shot. Dre and Eli stand small on the fully lit, empty court, every light still on; the ball rolls slowly away from them across the bright floor. Hold.
Sound: the swish echoing, then the squeaks stop, then only the hum of the lights and breathing, the ball rolling. No music, no score. No subtitles, no on-screen text.
```

**Negative prompts**
- **Base (all five):** extra people, duplicate characters, spectators, logos, brand marks, numbers on shirts, wristwatch, a single spotlight, lights dimming or switching off, ball floating or teleporting, extra hands or arms, feet sliding, palm under the ball, the ball passing through the backboard or rim, a missed shot when a make is written, wide bulging eyes, exaggerated or cartoonish facial expressions, jaw dropping, a logo on Dre's shirt.
- **A:** base, plus: license plates, car badges, a black basketball. (No "dark" term: the garage is night.)
- **B1:** base, plus: dark or shadowy gym, Dre in a crouched defensive stance, Dre running or chasing from behind.
- **B2 and B3:** base, plus: dark or shadowy gym.
- **C:** base, plus: dark or shadowy gym, Nia talking in the doorway. (Don't add "black basketball" or "Dre's face" here: HappyWan's negative isn't time-scoped and would hit the game ball and Dre's close-up.)

## B1-fix: Eli's reaction insert (generate at 3s; replaces B1 7.0–9.0)
Use this only to replace the overreaction at the end of Will's B1 generation (Dec 17). Cut B1 at about 7.2s and drop this in.
Images: Eli's v2 sheet (or a still of Eli from B1 at 4.0s), @PracticeFacility. Voice: none.
```
Vertical 9:16, photorealistic cinematic, 35mm film grain. Inside a high-end pro basketball practice facility at midnight, every light on, hot pools of overhead light, glass walls and a mezzanine behind, shallow depth of field, completely empty. ELI: a 27-year-old Filipino-American and Black man, 6'4", lean and wiry, warm tan-brown skin, long dark twists tied back in a half-up knot, a thin mustache and short chin beard, no earrings, a sleeve tattoo of ocean waves and a sunburst on his left arm, in a plain black sleeveless shirt with cut-off sleeves. No logos or text anywhere. Only Eli appears.
[0-3s] Chest-up shot of Eli standing under the basket, sweat on his forehead, breathing hard. Dolly zoom: the camera pushes in while the lens widens, his face holding the same size as the bright, empty gym stretches away behind him. His reaction is small and real: he blinks once, exhales a short stunned laugh through his nose, eyebrows lifting slightly, a half-smile of disbelief at the corner of his mouth, then shakes his head once. Eyes a normal size, mouth closed. Understated, not cartoonish.
Sound: his breathing, the hum of the lights, a faint echo. No music, no dialogue, no subtitles, no on-screen text.
```
Negative: wide bulging eyes, exaggerated or cartoonish facial expressions, jaw dropping, open-mouthed gasp, extra people, logos.

**If C drifts:** split it at 10s into C1 (the doorway, the stop and "Nia?", generate at 10s, "Nia?" at about 9.4s) and C2 (the walk-out and the pull back, generate at 6s, cut to 5.4).

**If A drifts at the transition:** generate it as A1 (garage, 6.5s) and A2 (hallway, generate at 5s with the line times shifted by −6.5s, cut to 4.3s) from the same prompt halves.

**Voice note:** once HappyWan gives you an Eli voice you like, save the clip as `Eli_voice` for later episodes; keep using `Nia_voice` and `Dre_voice` so all three match Ep 5.
