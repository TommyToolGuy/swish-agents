# Season 1 trailer: basketball insert choreography

Owner: swish-basketball-choreographer. Status: **PROPOSAL for Will.** These are new, trailer-only inserts; none of them is episode footage and none of them changes canon.

Built from: `bible/creative-direction.md` (basketball, cinematography, editing), the "Playing styles (approved)" table in `bible/swish-bible.md`, `bible/seedance-style.md` (rules 12–18), `bible/calendar.md`, `bible/beat-sheet.md` (Eps 1–22 only), `bible/look-bible.md`, `bible/tags.md`, `reference/trailer.md`, `reference/seedance-eps-01-22.md` (Ep 2 Sc 2, Ep 4 Sc 2, Ep 5 Sc 2, Ep 10 Sc 1, Ep 18 Sc 1), `reference/narration-eps-01-22.md` (Eps 4, 5, 18 V.O.), `reference/character-sheets.md`, `reference/locations.md`, `reference/new-assets/locations-season-v2.md` (Rowley geography) and `episodes/ep02/wardrobe.md`.

**The brief:** Will wants the trailer to show off Nia's and Dre's talent: a little of them as kids, then how they progressed. Nine short Seedance clips (5–10 s each) across three eras, plus four "then and now" match-cut pairs. The trailer only uses 0.5–4 s of most clips; each clip is generated as one full, continuous possession so the editor has clean handles and the cut never shows a fake.

---

## 1. Guardrails I worked to

**Canon used (Eps 1–22 only):**
- Nia "learned to pass because nobody at Rowley would give her the ball back" (Ep 18 V.O.).
- Dre's jumper: "I watched him build it at Rowley Park, one summer at a time" (Ep 4 V.O.).
- "We used to play this game for popsicles. He never beat me then, either." (Ep 5 V.O.) → the kids' first challenge is H-O-R-S-E for popsicles, and **Nia wins it**.
- Nia's "smooth fadeaway jumper" won H-O-R-S-E (Ep 5 Sc 2) → the kid version of that shot is a match-cut pair.
- Coach Ray has coached at Rowley "every morning for thirty years" (Ep 22 V.O.), so he was there in 2011.
- Rowley's rims are **new in Ep 11 (May 2026)**. In 2011 and 2018 the rims are the **old, weathered steel rims with chain nets**, never the shiny ones. Court geography per `locations-season-v2.md`: the court sits directly below the tan stucco rec center (the Ep 1 roof, parapet, rusty AC unit, ladder), palms behind, one floodlight pole on the rec-center side.
- Ages: Nia born Aug 2, 2001; Dre born Sept 14, 2000. **Era 1 is set in mid-August 2011, so both are 10** (before Aug 2, Nia would still be 9). Era 2 is summer 2018, both 17. Era 3 is 2026: Nia 24, Dre 25.
- Dre's NBA game is from the **2025–26 regular season (spring 2026)**, before Ep 3. The High Rollers missed the playoffs that spring (calendar: "the High Rollers are out"), so it's a regular-season home game, never a playoff game.

**Kept out:** Got Next, #17, Manila, Tala's floater and steal, Dre's benching, anything from Eps 23–40. No booth lines (the booth debuts in Ep 10 and is off camera; the trailer doesn't need it). No real players, teams, leagues' marks, films or creators anywhere in the Seedance text.
**Superseded for trailer v4 (Will, Dec 21):** Will lifted the "nothing after Ep 22" rule only for the Tala/Manila thread and the booth, so `trailer/trailer-v4.md` uses Manila, Tala's floater and steal (Ep 28 footage, or fallbacks TX-1 to TX-4) and off-camera booth lines. Everything else above still holds for v4: no Got Next, #17, Dre's benching, or anything else from Eps 23–40. For the Ep 28 and Ep 29 briefs: Nia's left hand is not weak (she finishes off glass with either hand); "Bring your left." is Tala's dare about the floater's takeoff side.

**Age-appropriate basketball:**
- **Age 10:** a regulation 10-foot rim (it's a public court), a worn outdoor ball that's a little big for their hands, range of about 10–12 feet, shooting with legs and a one-motion push from the forehead (that's what Ray is fixing), dribbles at knee height and below the waist, no dunks, no between-the-legs combos, kid speed. Talent shows in *decisions and touch*, not athleticism.
- **Age 17:** high-level high-school players with streetball joy. Real handles and real range, but not pro strength or pro speed. Dre is about 6'4" and skinny; Nia is about 5'8". Every move works because of skill and angles, never because the smaller player out-muscles the bigger one.
- **Age 24/25:** full pro speed. Per the house standard, WNBA basketball is shown at full elite speed, never slowed or simplified, except for the single slow-motion moment.

**Producibility:** at most two players with detailed actions at any moment; everyone else is a believable blur. One clear motion path per clip.

---

## 2. Match-cut system (four pairs)

| Pair | Then | Now | The match point (the cut frame) |
| --- | --- | --- | --- |
| **A. Nia's crossover** | K4, Nia (10), Rowley 2011 | P1, Nia (24), @Arena | The ball at its lowest point mid-crossover, crossing **from frame left to frame right** at about 80% of frame height; her eyes on the upper-third line, frame center; the defender's reaching hand entering soft from the left foreground |
| **B. Dre's release** | K2, Dre (10), Rowley 2011 | P2, Dre (25), High Rollers home arena (and, as a free bonus, Ep 4 Sc 2's midnight jumper from behind) | **From directly behind the shooter**, camera slightly low: his head and shoulders in the lower-middle, shooting arm extended up the frame's right side, the ball just off his fingertips at frame center, the rim and net centered at the top of frame |
| **C. Nia's fadeaway** | K3, Nia (10), Rowley 2011 | **Existing** Ep 5 Sc 2 [22–27s] fadeaway (no generation) | The peak of the fade: release at the top, legs kicked forward, body leaning back. **Pull the Ep 5 frame first and match K3's camera to it** (see K3) |
| **D. Dre's step-back** | T2, Dre (17), Rowley 2018 golden hour | P3, Dre (25), High Rollers home arena | The instant both feet land from the step-back hop: **camera at hip height, perpendicular, on his right (shooting-hand) side**; the rim off frame right, Dre centered, his landing in the lower third, the defender lunging in from frame right |

**How to make the cuts land in Seedance:**
1. **Generate the pro clip first** (P1, P2, P3). Pull the match frame from it.
2. For the two precise pairs (A and B), make a **GPT Image match plate**: the same composition redrawn with the kid's sheet and the 2011 court (`@PlateA_Nia10`, `@PlateB_Dre10`, see §6). Attach it as the **end frame** of the kid clip (the way @RooftopSpin was attached to Ep 1's establishing shot). That's why K4 and K2 **end** on the match pose: the editor cuts from the kid clip's last frame to the matching frame inside the pro clip.
3. Pairs C and D match mid-clip, so their camera is written to the match spec; the editor finds the frames.
4. **Scale, not position:** the kid is smaller, so the camera is closer (kid head-to-knee at about 2.5 m, adult at about 3.5 m) so the body fills the same height in frame. Match eyes, hands and ball, not the lens distance.
5. **Sound bridges the cut:** the last asphalt bounce (dry, gritty) lands on the first hardwood bounce (deep, resonant) on the same beat; or the chain-net *chhk* becomes the nylon swish. The grade changes hard on the cut (2011 sun-bleached film to clean arena LED): that jump in color *is* the eight years.

---

## 3. Era 1: KIDS · mid-August 2011 · Rowley Park · both 10

**Look (proposal for the colorist; not yet in the look bible):** "Memory: Gardena 2011". Bright summer afternoon, sun-bleached and soft, a little overexposed in the highlights with soft halation, lifted milky blacks, faded saturation except the reds (Nia's hair ties) and the court's green and red. The warmest memory in the show, warmer and softer than 2018. Seedance look words: `35mm film grain, sun-bleached summer afternoon, soft halation, faded warm colors`. Skin rules from the look bible apply unchanged: rich, accurate, never washed out by the bleach.

**Location:** @RowleyPark2011 (new variant, §6): the old steel rims slightly bent, **chain nets** (one with a few links snapped and hanging), the green and red surface more faded and cracked with weeds in the cracks, the same chain-link fence (a curled-back gap at one corner), the same tan stucco rec center and roofline with a **newer, unrusted** AC unit, the old floodlight pole, palms. No new rims, no new lights.

### K1 · Rowley 2011 · [0-8s]: "Nobody gave her the ball back" (Nia's passing is born)

Situation: a Saturday-afternoon pickup run, four-on-four on the full court, boys of 12 and 13. Nia, 10, is the only girl and the smallest player on the floor. Nobody passes to her. A boy on her team has just jacked up a long shot.
The read: the only way she touches the ball is to take it. She reads the long carom off the chain-net rim before the bigger boys move (long shot, long rebound), gets there first, and once she has it she sees what they don't: every defender is watching the boy at the wing who's clapping for the ball, which leaves the baseline cutter alone.
Sequence (one continuous take, 8s):
1. **[0–2s]** The long shot clanks off the back of the rim; the chain net rattles. Two bigger boys under the rim go up flat-footed for where it *should* fall. Nia is already moving from the free-throw line, timing the long bounce, and catches it off the first hop at chest height with two hands.
2. **[2–4s]** A bigger boy (13, a head and a half taller) swipes down at the ball with his right hand. She **chins it**: ball tight under her chin, elbows out, and pivots away from him on her left foot (left foot stays planted: a legal pivot, no travel). His hand slaps her elbow, not the ball. He stays crouched over her, arms wide.
3. **[4–6s]** Her teammate on the right wing claps and shouts for it. Nia turns her head and **looks straight at him**. The swiping boy and the defenders shift their weight toward the wing.
4. **[6–7s]** Without turning her eyes back, she fires a one-handed push bounce pass with her left hand **the other way**, low through the gap between two boys' legs, to a teammate cutting along the left baseline.
5. **[7–8s]** The cutter (soft focus) lays it in off the glass; the chain net jangles. The swiping boy spins to look, mouth open. The wing boy drops his arms. Nia is already jogging back on defense, face blank. She doesn't celebrate.
Defender's reactions: the swipe is the bigger kid's real habit against small players (reach, don't move the feet); the chin stops it cleanly. The head turn sells the look-away: every boy's hips and eyes follow her eyes.
Slow motion: none in the clip. (In the trailer, a 2x slow on the bounce pass threading the legs is allowed if K2's release isn't used in the same movement.)
Camera: handheld street-level **at a 10-year-old's eye height (about 1.1 m)**, starting just outside the chain-link fence with the links soft in the foreground, then moving through the fence gap onto the court. At [0–2s] the rim and chain net sit at the top of the 9:16 frame with Nia small and lower center running in; at [2–6s] she fills the lower half, the bigger boy looming over her from frame left, his shoulders cut off by the top of the frame (we feel how small she is); at [6–8s] the camera whips left with the pass, the rim upper-left, the cutter's layup soft in the background, Nia sharp in the foreground jogging back past the lens.
Sound cues for foley: back-iron clank, chain-net rattle, a dry rubber ball bouncing on sun-baked asphalt, canvas sneakers scuffing grit, the slap of a hand on a bony elbow, a boy clapping and shouting "Ball! Ball!" (crowd walla, not a line), the beads on her braids clicking as she pivots, the chain-net jangle on the layup, the chain-link fence ringing faintly when a kid leans on it.
Seedance text: @Nia10, a small 10-year-old girl with two braids tied in red, is the only girl in a pickup game of bigger boys from @RowleyBoys2011 on a sun-bleached outdoor court; she reads a long rebound off the chain-net rim, catches it on the first bounce, tucks the ball tight under her chin with her elbows out as a taller boy swipes at it, and pivots away on her left foot. She turns her head and stares at a teammate clapping for the ball on the wing, and while every defender leans toward him she whips a one-handed left-hand bounce pass the other way, low between two boys' legs, to a cutter on the far baseline who lays it in. The taller boy spins around with his mouth open while @Nia10 jogs back on defense without smiling; handheld camera at a child's eye level, the rim and chain net at the top of the vertical frame.
Character note: this is the origin of the rookie assist record. She isn't passing to be nice; she's passing to win and to prove a point, and she already lets the play do the talking. The look-away is the first draft of the no-look pass in Ep 18.
**Suggested trailer slot:** v2 cut 0:03–0:05, the first image after the locked SUV-chase open (cut on the pass; out before the layup). **Movement 1** (the promise and the betrayal): it says where she came from before the promise.
References: @Nia10, @RowleyBoys2011, @RowleyPark2011.

### K2 · Rowley 2011 · [0-8s]: "One summer at a time" (Dre's jumper is born) · Pair B "then"

Situation: a weekday morning, no game. Skinny Dre, 10, shooting alone from the right elbow (about 12 feet). His elbow flares out like a chicken wing and the ball starts from his chest. Coach Ray (early 50s) is working with him. In the far background, very soft, a little girl sits on the bench spinning a ball on her finger (Nia; never sharp, never named).
The read: Ray fixes one thing, the elbow. The make is the reward.
Sequence (one continuous take, 8s):
1. **[0–3s]** Dre catches a bounce pass from Ray (Ray's hands only enter frame), sets his feet: toes toward the rim, right foot a few inches ahead, knees bent. He brings the ball up; his right elbow flares out to the side. Ray steps in, crouches to Dre's height, and with two fingers **taps the elbow in under the ball**, then turns Dre's wrist so the ball sits on his finger pads, not his palm, and sets Dre's left hand on the side of the ball as a guide. Ray says nothing.
2. **[3–5s]** Ray steps back out of frame right. Dre exhales, eyes on the front of the rim. The camera has drifted around behind him.
3. **[5–8s]** One motion from the legs: knees down and up, ball rising from his forehead pocket up the right side of his face, **elbow under the ball**, guide hand coming off clean, release at the top, wrist snapping, fingers pointing at the rim ("hand in the cookie jar"). **The clip ends on the release**, the ball just off his fingertips, his arm extended, the rim and chain net waiting at the top of the frame. (End frame: @PlateB_Dre10.)
Defender's reactions: none; this is a lesson. Ray's correction is the "defense": two fingers, one tap, no words.
Slow motion: the release, [6.5–8s] (the ball leaving his fingertips).
Camera: starts as a **three-quarter front close-up at Dre's height** (Ray's big hand on the skinny elbow fills the lower frame; Dre's concentrating face upper-middle), then a slow controlled arc on a gimbal around his right side to **directly behind him, slightly low**. End frame = the Pair B spec: his head and shoulders lower-middle, right arm extended up the right side of the frame, ball at frame center, the old rim and chain net centered at the top of the 9:16 frame, the sky pale and bleached above it.
Sound cues for foley: a dry bounce pass on asphalt, the soft slap of the catch, Ray's knees cracking as he crouches (a small, true sound), his whistle swinging on its lanyard against his chest, Dre's exhale, sneakers settling on grit, the ball rolling off his fingertips (a soft skin-on-pebble sound), then silence. **No net sound in the clip**: the make belongs to the pro clip.
Seedance text: On a sun-bleached outdoor court, @Dre10, a skinny 10-year-old boy in a white tank top, holds a basketball up to shoot with his right elbow flaring out to the side; @CoachRay2011 crouches to his height, taps the elbow in under the ball with two fingers, turns the ball onto his fingertips and sets his left hand on its side, then steps away without a word. The camera arcs slowly around to directly behind @Dre10 as he bends his knees and rises into one smooth jump shot with his elbow tucked under the ball, and the shot ends on the release in slow motion: his right arm fully extended, wrist snapped, the ball just leaving his fingertips toward the old chain-net rim centered at the top of the frame. A small girl sits far in the background on a bench, out of focus.
Character note: Dre's jumper is the thing he was given, not born with; it was built by Nia's father, one fix at a time. That makes every perfect jumper he hits as a pro a debt to Ray, which is exactly what Eps 11–12 reveal he's been paying back.
**Suggested trailer slot:** two uses. (1) v2 0:06.5–0:08, Movement 1: only the first beat (Ray's fingers on the elbow), no release. (2) v2 0:25–0:26.5, the first shot of **Movement 2** after the dip to black: the slow-motion release, then **cut on the release to Ep 4 Sc 2's existing shot of Dre (25) shooting with his back to camera under the single light**, and play Ep 4 to "Nia?". The V.O. line "I knew that jump shot before I saw his face" was written for exactly this cut, if Will wants V.O. in the trailer. (3) Pair B proper (K2 → P2) is in Movement 3; see P2.
References: @Dre10, @CoachRay2011, @RowleyPark2011, end frame @PlateB_Dre10.

### K3 · Rowley 2011 · [0-9s]: "Popsicles" (the first challenge) · Pair C "then"

Situation: late afternoon, the run is over. Two popsicles in paper wrappers sit on the green bench (the stake). H-O-R-S-E. This is the first time they play each other: Dre, the cocky Gardena kid with the new jumper, and Coach Ray's daughter.
The read: Dre picks a shot to show off. Nia picks a shot he *can't* match.
Sequence (one continuous take, 9s):
1. **[0–3s]** Dre (10), grinning, points at the two popsicles on the bench, then at himself, then tries a showy one-handed hook from the right block. It rolls around the rim and out. His miss gives her the call. She takes the ball from him without a word.
2. **[3–5s]** She walks the ball to the **left baseline, about 10 feet out**. Dre jogs out and holds one hand up in front of her, teasing (not real defense; kids do this in H-O-R-S-E).
3. **[5–7s]** One rocker step (a jab with her right foot), then she rises off both feet **fading back**, legs kicking slightly forward, shoulders leaning away from his hand, and releases high over his outstretched fingers: a small, honest kid fadeaway, all touch. (Pair C match point: the peak of the fade.)
4. **[7–8s]** The ball drops through the chain net with a bright *chhk*. Dre's jaw drops.
5. **[8–9s]** Nia walks to the bench, picks up **both** popsicles and hands him one. He takes it, laughing in disbelief.
Defender's reactions: Dre's raised hand is late and playful; he doesn't jump. His jaw drop is the reaction that matters: he's never seen anyone choose a shot like that.
Slow motion: the peak of the fadeaway, [5.5–6.5s].
Camera: a **locked, side-on camera along the left baseline** at a child's hip height for the H-O-R-S-E shots, the rim and chain net in the upper frame and the kids below; it tracks a few steps with Nia to the bench for the popsicle handover. **Before generation, pull the Ep 5 Sc 2 fadeaway frame (about [22–27s]) and match this camera to it** (side, angle, which way she fades, where the rim sits). If Ep 5's frame is from the front, change beat 3's camera to match and keep the rest. In the 9:16 frame, the rim sits top-left over her fading body at the match point.
Sound cues for foley: the hook rolling around the old rim and out (a hollow metal rattle), a dry asphalt dribble, the scuff of the rocker step, the *chhk* of the chain net (the brightest sound in the clip), popsicle wrappers crinkling, Dre's laugh, a distant ice-cream-truck chime (a generic melody, nothing recognizable) and kids on the far side of the park.
Seedance text: Late afternoon on a sun-bleached outdoor court, @Dre10 grins and points at two wrapped popsicles waiting on a green bench, then tries a showy one-handed hook shot that rolls around the chain-net rim and out. @Nia10 takes the ball without a word, walks to the left baseline, jab-steps, and rises into a small fadeaway jumper, leaning back with her legs kicked forward, releasing it high over @Dre10's teasing raised hand; in slow motion at the peak of the fade, the ball arcs up and drops through the chain net. @Dre10's jaw drops, and @Nia10 picks up both popsicles from the bench and hands him one; locked side-on camera at a child's hip height, the rim at the top of the frame.
Character note: their whole relationship in nine seconds. He shows off and misses, she answers, and she's generous in victory because she knows she'll win the next one too. "He never beat me then, either." The fadeaway that wins H-O-R-S-E in Ep 5 was already hers at 10.
**Suggested trailer slot:** two uses. (1) v2 0:05–0:06.5, **Movement 1**: Dre's popsicle point and cocky grin (the first meeting). (2) v2 0:32.5–0:33.5, **Movement 2**, right after Ep 5 Sc 1's "You won't.": the kid fadeaway at its peak → **match cut to the existing Ep 5 Sc 2 fadeaway** → "Talk." No generation needed for the "now" half.
References: @Nia10, @Dre10, @RowleyPark2011.

### K4 · Rowley 2011 · [0-5s]: "The crossover, age 10" · Pair A "then" (match plate)

Situation: make-it-take-it one-on-one at the top of the key against the biggest boy from the run (13). He's bored and reaching.
The read: a bigger kid who reaches with his hands instead of moving his feet can be crossed under his reach.
Sequence (one continuous take, 5s):
1. **[0–2s]** Nia (10) faces him at the top of the key, dribbling low with her right hand at knee height, eyes up on his chest, not the ball.
2. **[2–3.5s]** A **hesitation**: she rises slightly with her shoulders and eyes as if she's going right; the boy straightens up and reaches in with his right hand.
3. **[3.5–5s]** She snaps a low, hard **crossover** from her right hand to her left, under his reaching hand, the ball bouncing once at its lowest point between her feet. His hips start to turn the wrong way. **The clip ends on that low crossing bounce** (the Pair A match point; end frame @PlateA_Nia10).
Defender's reactions: the hesitation makes him stand up (rule: a hesitation freezes); the reach is the bigger kid's bad habit; his hips turning is the honest reaction to a real crossover.
Slow motion: none (the editor may ramp the last 6 frames into the cut).
Camera: **low and frontal**, a lens at ball height (about 40 cm) just behind the boy's right hip: his hip and reaching hand soft in the left foreground; Nia's face on the upper third, frame center, eyes straight down the lens line; the ball crossing low **from frame left to frame right** at about 80% of frame height. The rim is off frame (the faded court and the rec-center wall behind her).
Sound cues for foley: two dry asphalt dribbles, a short sneaker scuff on the hesitation, the crossover's bounce (a sharp, low slap), braid beads clicking, the boy's sneaker skidding on grit as his hips turn.
Seedance text: Low frontal shot at ball height on a sun-bleached outdoor court: @Nia10 dribbles low with her right hand at the top of the key against a much taller boy from @RowleyBoys2011, his hip and reaching hand blurred in the left foreground, her eyes up on his chest. She hesitates with her shoulders, he straightens and reaches in with his right hand, and she snaps a low, hard crossover from her right hand to her left under his reach; the shot ends on the ball's low bounce between her feet as his hips turn the wrong way.
Character note: the handle was a survival skill before it was a weapon. Same eyes-up habit as the pro.
**Suggested trailer slot:** v2 0:45–0:45.5, the **last half-second before the beat drop** (the build's final breath, one sneaker scuff in near-silence), cutting on the crossover bounce to P1's crossover **on the drop**. The hinge from **Movement 2 into Movement 3.**
References: @Nia10, @RowleyBoys2011, @RowleyPark2011, end frame @PlateA_Nia10.

---

## 4. Era 2: TEENS · summer 2018 · Rowley Park at golden hour · both 17

**When:** Sat Aug 11, 2018, the hour **before** the rooftop promise. Same wardrobe as Ep 1 (@Nia17 in the faded red tank, black shorts with white trim, worn high-tops, two braids; @Dre17 in the white sleeveless #7 jersey with black trim, gray shorts, black high-tops), so the trailer can light-match from this court straight up to the roof that's directly above it. *If Will prefers not to add anything to that day, nothing on screen dates it: it plays as any July 2018 evening.*

**Look:** "Memory: Gardena rooftop (golden hour)" from the look bible, brought down to court level: low sun behind the palms, long shadows across the green and red court, rim light on hair and shoulders, honey and copper skin, `35mm film grain, golden hour`.

**Location:** @RowleyPark (the built 2018 plate, old rims and chain nets) with the time of day changed in the prompt: "golden hour, low sun behind the palms, long shadows across the court". The rec-center roofline and parapet are visible behind the court. **Old rims only**: never the shiny Ep 11 rims.

**Format:** a one-on-one to 11 by ones, **next bucket wins**, tied 10–10. Two clips, one possession each; the trailer never shows who won.

### T1 · Rowley 2018 · [0-9s]: "Next bucket" (Nia's handle and finish)

Situation: 10–10, next bucket wins, Nia's ball after a check at the top of the key. Dre (6'4", long arms) is giving her a step of space, daring the jumper and trusting his length to recover on the drive.
The read: his cushion and length mean she can't shoot over him, so she uses her pull-up as bait. A hesitation that sells the jumper gets him out of his stance; the length she can't beat at the rim she beats with the rim itself, finishing on the far side so the iron shields the ball.
Sequence (one continuous take, 9s):
1. **[0–2s]** Check ball: Dre bounces it to her, she bounces it back, he returns it. She sizes him up with a low right-hand dribble at knee height, then a quick **in-and-out** (the ball pushed toward her left and pulled back to the right without leaving her right hand). Dre's feet shuffle; he holds.
2. **[2–4s]** A **hesitation at the elbow**: she stops her feet, lifts her eyes and shoulders to the rim as if rising into her pull-up. Dre bites: he rises out of his stance, hands up to contest.
3. **[4–5.5s]** As he comes up, she snaps a **between-the-legs dribble** from right to left and explodes past his right hip, low, ball on her left side away from him. He turns and recovers with two long strides, catching up fast because of his length.
4. **[5.5–8s]** She takes it **under** the rim: two-handed gather on her right foot at the left block, takeoff off her left foot, carrying the ball under the rim to the right side, and finishes a **left-handed reverse layup high off the glass**, the rim between the ball and Dre's long right arm as he leaps from the left side.
5. **[8–9s]** The ball spins off the glass and drops through the chain net. She lands on both feet, balanced, and backpedals with a grin and her eyebrows up. Dre, hands on his head, laughs.
Defender's reactions: the in-and-out moves his feet without moving his hips; the hesitation lifts him out of his stance (hesitations freeze, length makes them rise); the crossover between the legs turns his hips; his recovery is fast and long (he's an elite athlete), so the rim has to beat him, not her speed. His block attempt is clean: straight up from the far side, no contact.
Slow motion: the reverse leaving her left fingertips with Dre's hand reaching just under the rim, [6.5–7.5s].
Camera: handheld low tracking at hip height, backpedaling ahead of her for [0–5.5s] (Dre's back soft in the foreground, Nia's face sharp, the rim top-right of the 9:16 frame); then the operator swings to the **left baseline under the basket, looking up**: the backboard and rim fill the upper third, the golden sky and the rec-center parapet behind them, Nia rising in the lower left, Dre's arm entering from the left. Last beat at eye level on her grin with the low sun flaring behind her.
Sound cues for foley: check-ball bounces, the dribble on warm asphalt (more resonant than the 2011 grit), sneaker squeaks on the hesitation, the slap of the between-the-legs bounce, his long strides, a soft glass kiss on the reverse, the chain net's bright *chhk*, her laugh, his groan into a laugh, distant evening traffic and palm fronds.
Seedance text: Golden hour at @RowleyPark, long shadows on the old court with chain nets: @Nia17 in her red tank top attacks @Dre17 in his white number 7 jersey in a one-on-one, with a low in-and-out dribble, then a hesitation at the elbow that makes him rise to contest, then a quick between-the-legs crossover past his right hip. She gathers at the left block, carries the ball under the rim and finishes a left-handed reverse layup high off the glass as @Dre17's long arm reaches from the other side, the rim shielding the ball, slow motion as it leaves her fingertips. The ball drops through the chain net, @Nia17 backpedals grinning and @Dre17 laughs with his hands on his head; handheld low tracking camera, then a low angle from under the basket with the rim and the golden sky at the top of the frame.
Character note: playground creativity on a real foundation. She already sees the whole floor, already plays with joy, already lets the bucket do the talking (just a grin). Their game is their private language, and she's fluent.
**Suggested trailer slot:** v2 0:08–0:10, **Movement 1**: from the hesitation to the reverse (about 2 s). It's the "how good she got" beat between the kids and the promise.
References: @Nia17, @Dre17, @RowleyPark.

### T2 · Rowley 2018 · [0-8s]: "The answer" (Dre's step-back) · Pair D "then"

Situation: still 10–10 (in the trailer it reads as his answer; nothing says who won). Dre's ball on the right wing. Nia (5'8") is pressed up into him, low, quick hands, giving him nothing to drive.
The read: she's quicker than him laterally and can't be shot over from close range, so he makes his own space. He's 17 and showing off for her, so he adds a flourish first.
Sequence (one continuous take, 8s):
1. **[0–2.5s]** Dre faces her on the right wing, about two steps inside the three-point line. A cocky little smile. A right-hand dribble, then a **behind-the-back dribble** from right to left and straight back with a crossover to his right (pure showing off). Nia stays in front, laughing, hands active.
2. **[2.5–4s]** Two hard right-hand dribbles toward the right elbow. Nia slides with him, low.
3. **[4–5s]** He **plants his right foot hard**, gathering the ball with both hands on the last dribble, and **hops back** off it, both feet landing together a step behind the three-point line, square to the rim (a legal gather and hop). *(Pair D match point: both feet landing.)*
4. **[5–6.5s]** Nia lunges to recover, contesting with a high, straight hand (no contact). Dre rises over her: elbow under the ball, release at the top, follow-through held.
5. **[6.5–8s]** The ball drops through the chain net, *chhk*. He holds the follow-through a beat too long and looks at her (the showman). She shoves his shoulder, laughing.
Defender's reactions: she stays in front of the flourish because she's quicker; she slides with the drive; the step-back separates them by a full step; her recovery is fast and her contest is high, but she gives up six inches. Sized right: she doesn't fall over; she just can't reach it.
Slow motion: the ball dropping through the chain net, with the low sun flaring through the links, [6.5–7.5s].
Camera: **Pair D spec**: hip height, perpendicular, on Dre's right (shooting-hand) side, about 4 m away, gliding sideways with the drive. The rim off frame right, Dre centered, his landing in the lower third, Nia lunging in from frame right with her hand up; the ball's arc exits the top right. For the make, a quick tilt up to the rim and chain net at the top of the frame, backlit gold. Last beat back on the two of them.
Sound cues for foley: dribble on warm asphalt, the behind-the-back's soft slap against his hip, two squeaks on the hard plant, both sneakers landing together, his breath on the rise, the *chhk*, her laugh and the thump of her hand on his shoulder.
Seedance text: Golden hour at @RowleyPark: @Dre17 in his white number 7 jersey shows off with a behind-the-back dribble on the right wing against @Nia17 in her red tank top, then drives with two hard right-hand dribbles, plants his right foot and hops back behind the three-point line, landing on both feet square to the rim. @Nia17 lunges to contest with a high hand and @Dre17 rises over her into a smooth jump shot with his elbow tucked and his follow-through held; slow motion as the ball drops through the chain net with the low sun flaring through the links, and @Nia17 shoves his shoulder, laughing. Camera at hip height, side-on from his shooting-hand side, tilting up to the rim at the top of the frame for the make.
Character note: the showman when he's confident, and at 17 he's never been more confident. The behind-the-back is for her, not for the shot. (Note how the pro version, P3, has no flourish at all.)
**Suggested trailer slot:** two uses. (1) v2 0:10–0:12, **Movement 1**: the step-back and the slow-motion chain net in golden light, then a light-match cut straight up to the Ep 1 rooftop close-up ("Promise?"), the same sun, the same hour, the roof above this court. (2) v2 1:00–1:00.5, **Movement 3**: just the landing, as the "then" of Pair D into P3.
References: @Dre17, @Nia17, @RowleyPark.

---

## 5. Era 3: PROS · 2026

**Wardrobe rule for game footage:** players can't wear jewelry in a game. **Dre (25) plays without the gold chain and the diamond stud**; keep the low fade, line-up and full beard. Nia (24) plays without earrings, braids in a high ponytail. Uniform text is the number only, no names, no logos.

**Opponents:** a fictional road team in **plain white uniforms with charcoal trim**, numbers only, no names, no logos (neutral, and it reads against both teal and navy). Separate sheets for the women's and the men's road teams (§6).

### P1 · @Arena · summer 2026 · [0-10s]: "The hero possession" (Nia at full WNBA speed) · Pair A "now"

Situation: a Vipers home game, summer 2026 (a regular-season game, not the debut). Third quarter, shot clock at 10. The Vipers clear out the left side for Nia at the top of the key. Her defender (#14, a quick 5'10" guard) is shading her right hand. The opponent's center (#44, 6'5") sits deep in drop coverage in the paint. Tasha is spaced in the right corner (soft, background).
The read: the guard shades her right, so the crossover to the left is open, but the center is waiting at the rim. Nia's answer is timing: she takes off a step early off the "wrong" foot so the shot-blocker's jump is late.
Sequence (one continuous take, 10s; real speed throughout except the one slow-motion moment):
1. **[0–2.5s]** At the top of the key, two low **between-the-legs dribbles** (right, left, right), ball below the knee, eyes up on the rim, not the ball. The defender crouches, hands active, shading right.
2. **[2.5–3.5s]** A **hesitation**: she stops her feet and lifts her eyes and shoulders to the rim. The defender freezes, weight on her heels.
3. **[3.5–4.5s]** An **in-and-out** with the right hand (the fake crossover), the defender leans left to cut it off, then the real **crossover**, low and hard from right to left. *(Pair A match point: the ball at its lowest point mid-cross, frame left to frame right.)* The defender's hips turn to the right; she's beaten by half a step.
4. **[4.5–7s]** Nia drives left, ball in her left hand, shoulder low, past the defender's hip. The beaten defender trails out of focus. The center steps up to the edge of the restricted area, arms straight up, planted.
5. **[7–8.5s]** A two-hand gather on her right foot at the left block, then she takes off a beat early **off her left foot** (the wrong foot for a left-hand finish) and lifts a **high left-handed scoop** off the glass at a steep angle, the ball kissing the backboard above the center's fingertips. The center jumps a fraction late, straight up, no contact.
6. **[8.5–10s]** Nylon swish. Nia lands left foot then right, balanced, already turning upcourt without looking back. The arena erupts in the background.
Defender's reactions: the between-the-legs keeps the guard guessing; the hesitation puts her on her heels; the in-and-out makes her lean; the crossover turns her hips. The center plays it right (verticality, hands up, no foul); only the wrong-foot timing beats her. Every reaction is sized to its move.
Slow motion: the scoop leaving Nia's left fingertips above the center's hand, [7.5–8.5s]. Nothing else is slowed.
Camera: a **low-angle tracking shot** on a gimbal at ball height. For [0–4.5s] it sits behind the defender's right hip (Pair A spec: her hip and reaching hand soft in the left foreground, Nia's face on the upper third center, the ball crossing low frame left to right); as Nia drives, the camera swings with her down the left side of the lane, the defender sliding out of frame; for the finish it is **low under the left side of the basket looking up**: the backboard and rim in the top third against the arena LEDs and haze, the center's raised hands mid-frame, Nia rising in the lower left. Last beat: medium shot on her face turning upcourt, crowd bokeh behind.
Sound cues for foley: hardwood dribbles (deep, resonant thumps, faster than any Rowley dribble), sharp sneaker squeaks on the hesitation and the crossover plant, the defender's sneaker skid, Nia's breath, the gather's two-hand slap, a soft high glass kiss, the clean nylon swish, the crowd going from a murmur to a roar, Tasha's shout from the corner (walla, no scripted line).
Seedance text: Arena lighting with haze in @Arena: @Nia24 in her teal and black number 3 jersey sizes up a defender from @RoadTeamW (white uniform, number 14) at the top of the key with two low between-the-legs dribbles, hesitates to freeze her, fakes with an in-and-out and snaps a hard, low crossover from right to left that turns the defender's hips. @Nia24 drives left at full speed, gathers at the left block, takes off early off her left foot and lifts a high left-handed scoop off the glass over the raised hands of the tall white-uniformed center, in slow motion only as the ball leaves her fingertips; it drops through the net and she lands balanced and turns upcourt as the crowd erupts. Low-angle tracking camera at ball height, then low under the basket with the rim and arena lights at the top of the frame; no readable text, no logos.
Alt ending (the no-look dime): if Will prefers the pass, replace beats 5–6 with: "At the restricted area the center commits to her; @Nia24, eyes still on the rim, flips a left-handed no-look bounce pass behind the center to @Tasha sealing on the right block, who finishes through contact." It echoes Ep 10 and Ep 18; the scoop is the new image, so it's my first choice.
Character note: everything from the 2011 court is still there (eyes up, the reach she crosses under, finishing at an odd angle with either hand) but now it's at elite speed against people who are also elite. She doesn't celebrate. She lets the scoreboard talk.
**Suggested trailer slot:** v2 0:45.5–0:49.5, **the beat drop** (Movement 3). The drop hits on the cut from K4's crossover to this crossover; play the possession through the scoop (slow) and the swish. Dre's Ep 12 line ("I couldn't come back. So I kept it open for you.") can start under its last second as audio, landing on Nia's eyes in Ep 12 at 0:49.5. "Kept it open" over the girl who grew up on that court is the trailer's best accidental line.
References: @Nia24, @RoadTeamW, @Arena (+ @Tasha for the alt ending).

### P2 · @ArenaHighRollers · spring 2026 · [0-8s]: "The picture-perfect jumper" (Dre's catch-and-shoot) · Pair B "now"

Situation: a High Rollers home game, spring 2026 (2025–26 regular season). Fourth quarter, High Rollers up one, shot clock at 14. Dre starts on the left block. His defender (#9, a 6'6" wing) is trailing him tight. A teammate (blurred, navy) is set to screen at the left elbow; the opponent's big (#31) is in drop, sagging.
The read: his defender chases him over the top of the screen, so Dre doesn't curl; he **pops straight out to the left wing** where the big won't follow. With the big in drop and the trailing defender a step behind, the catch is clean. All he needs is footwork and the form Ray built.
Sequence (one continuous take, 8s):
1. **[0–2s]** Dre walks his defender into the lane, a jab step toward the paint to set him up, then sprints off the down screen at the left elbow toward the left-wing three-point line. The defender chases over the top and gets clipped by the screener's shoulder (legal: the screener is set).
2. **[2–3.5s]** The pass arrives from the top of the key (blurred passer) chest-high into Dre's shooting pocket. He **hops into the catch**: both feet landing together behind the line, toes to the rim, knees bent, already square.
3. **[3.5–5s]** One motion: the ball rising from the pocket up the right side of his face, **elbow under the ball**, guide hand coming off clean, release at the peak of a straight-up jump, the wrist snapping, the follow-through held. *(Pair B match point: the release.)* The trailing defender arrives a beat late with a high hand, flying past him, no contact.
4. **[5–8s]** Dre lands on the same spot he left, follow-through still held, and **turns his head toward the crowd before the ball lands** (he knows). Nylon swish. The arena roars; the navy bench in the background comes off its seats.
Defender's reactions: the chaser gets clipped and runs at him late with a straight-up contest; the big stays home in drop (correct for his scheme, wrong for this shooter). Nobody fouls.
Slow motion: the follow-through and the ball in flight, from release to the net, [4–5.5s].
Camera: a **steady low tracking shot** from behind and to the left of Dre as he runs off the screen, settling **directly behind him, slightly low**, at the catch. End of beat 3 = the Pair B spec: Dre's head and shoulders lower-middle, right arm extended up the right side of the frame, the ball just off his fingertips at frame center, the rim and nylon net centered at the top of the 9:16 frame against arena LEDs and haze. Last beat: a quick push-in on his face turning to the crowd, the swish heard rather than seen.
Sound cues for foley: hardwood sprinting squeaks, the screen's shoulder contact (a dull body thud and a grunt), the catch's leather slap, two sneakers landing together, the ball rolling off his fingertips, the clean nylon swish (the trailer's signature swish can be laid here), the crowd's held breath into a roar, the bench's shout.
Seedance text: Arena lighting with navy and silver accents and haze in @ArenaHighRollers: @Dre25 in his navy and silver number 7 jersey sprints off a screen at the left elbow, his defender from @RoadTeamM (white uniform, number 9) clipped by the screen, and hops into the catch behind the three-point line on the left wing, square to the rim. In one smooth motion he rises straight up with his elbow tucked under the ball and releases at the top with his follow-through held, the defender flying past late with a high hand; slow motion from the release as the ball arcs toward the rim at the top of the frame, and @Dre25 turns his head toward the crowd before it drops cleanly through the net as the arena roars. Steady low tracking camera settling directly behind him; no readable text, no logos.
Character note: the purest form of what he is in 2026: a star at the peak of his game, the jumper perfect, the confidence of a man who turns before it drops. The audience has never seen him play a real game. This is why he's paid, and why Ray's two fingers on a ten-year-old's elbow mattered.
**Suggested trailer slot:** v2 1:04.5–1:06, **Movement 3**, right before Ep 19's Victor ("They need you to look like it."): the perfect jumper, then the business of looking perfect. Optional triptych: cut K2's release (0.5 s) → this release, so Pair B plays a second time in the trailer (after K2 → Ep 4 in Movement 2). If time runs short, P2 can replace P3 as Dre's single pro showcase.
References: @Dre25, @RoadTeamM, @ArenaHighRollers.

### P3 · @ArenaHighRollers · spring 2026 · [0-8s]: "Over the contest" (Dre's step-back three) · Pair D "now"

Situation: the same home game, late fourth, tie game, shot clock at 5. Isolation on the right wing against #9.
The read: the clock means the defender can crowd him without fear of the drive taking time. Dre lets him crowd, sells the drive and creates the space himself. No flourish now: one jab, two dribbles, the shot.
Sequence (one continuous take, 8s):
1. **[0–2s]** Dre holds the ball on the right wing, triple threat, the defender close. A hard **jab step** with his right foot; the defender drops a step.
2. **[2–3.5s]** **Two hard right-hand dribbles** toward the right elbow, shoulder into the defender's chest lightly, low.
3. **[3.5–4.5s]** He **plants his right foot**, gathers with both hands on the last dribble and **hops back**, both feet landing together a step behind the three-point line, square to the rim. *(Pair D match point: both feet landing.)*
4. **[4.5–6s]** The defender recovers fast and contests high, a hand straight up in his face, no contact. Dre rises over it: elbow under, release at the peak, follow-through held.
5. **[6–8s]** Swish as the shot clock horn sounds after it's already gone. He lands in balance, follow-through held, and walks backward toward half court with no expression. The arena is on its feet.
Defender's reactions: the jab buys a step; the drive pulls him toward the elbow; the step-back creates a full step; his contest is late but legal and genuinely close. Sized to an elite defender: he did almost everything right.
Slow motion: the moment both feet land and he rises over the contest, [4–5s] (the match point, so the cut from T2 slides into slow motion).
Camera: **Pair D spec**: hip height, perpendicular, on Dre's right (shooting-hand) side, gliding sideways with the drive; the rim off frame right, Dre centered, landing in the lower third, the defender lunging in from frame right. On the release, tilt up with the ball's arc to the rim and net at the top of the frame, arena LEDs and haze behind it. Last beat: a low wide on Dre walking backward, the crowd rising behind him in bokeh.
Sound cues for foley: the jab's single sharp squeak, two heavy hardwood dribbles, the light shoulder contact, the plant's squeal, both sneakers landing together, the nylon swish, the shot-clock horn (generic, short), the roar, Dre's slow backward footsteps.
Seedance text: Arena lighting with navy and silver accents and haze in @ArenaHighRollers: on the right wing, @Dre25 in his navy and silver number 7 jersey jab-steps at a defender from @RoadTeamM (white uniform, number 9), drives with two hard right-hand dribbles, plants his right foot and hops back behind the three-point line, landing on both feet square to the rim. The defender lunges back with a high hand, and in slow motion @Dre25 rises over the contest with his elbow tucked and releases at the top, follow-through held; the ball drops through the net as the arena rises to its feet and he walks backward without expression. Camera at hip height, side-on from his shooting-hand side, tilting up to the rim at the top of the frame; no readable text, no logos.
Character note: compare T2. The flourish is gone and so is the grin. He's better than he's ever been and he's playing for nobody in particular, which is the whole problem of Dre in 2026.
**Suggested trailer slot:** v2 1:00–1:02.5, **Movement 3**, right after Ep 18's chant ("NI-A! NI-A!") and before Ep 16's "Times four.": cut T2's landing (0.5 s) → P3's landing (Pair D) → swish → "Times four." It shows the talent his bonus is paying for.
References: @Dre25, @RoadTeamM, @ArenaHighRollers.

### P4 · @ArenaHighRollers · spring 2026 · [0-8s]: "Poster" (Dre's wing crossover into a poster dunk) · trailer v5 insert (no pair)

*Added Dec 21 by the Writer A reconcile of trailer v5, from `trailer/trailer-v5.md` §9 with the continuity fixes (v5 continuity note 5). A proposal for Will, like P1–P3; the choreographer should review it before generation.* Library play **P-0012** (M-0018 → M-0019) with **M-0001** as the set-up. All three are observed, and `choreography-library/characters/dre.md` allows each in Eps 3–25 (the showman era), finishing with the right hand cocked behind his head.

Situation: a High Rollers home game, spring 2026 (2025–26 regular season), a full house. Dre wears his **2025–26 home-game look**: the navy and silver #7 game uniform and his navy game shoes (no visible mark or logo), no chain, no stud (the game wardrobe rule). Second quarter, a clear-out on the right wing. His on-ball defender is the **@RoadTeamM wing, #9 (6'6")**; the **@RoadTeamM big, #31 (7'0")**, is the help, sitting on the weak-side block.
The read: #9 crowds his right hand, so one low crossover to the left takes him middle. That forces #31 to step over from the weak side, and Dre takes off a stride early, before the big is set, so the contest is late. No flourish: one cross, one dribble, the dunk.
Sequence (one continuous take, 8 s; real speed throughout):
1. **[0–2s]** On the right wing, Dre's **low rhythm handle** at knee height (M-0001): three or four contacts switching sides under his body, eyes up on #9, feet planted wide. #9 crowds him, hands active.
2. **[2–3.5s]** **A single low crossover** from right to left (M-0018; written as one crossover, not a between-the-legs or a combo, because the library flags the source's hand pattern) and a long first step past #9's left hip, driving middle. #9's hips turn; he's beaten by a step and trails.
3. **[3.5–5s]** One hard left-hand dribble into the paint. Dre gathers and takes off a stride inside the paint, the ball cocked behind his head in his right hand (M-0019). #31 steps over from the weak side and rises straight up, arms vertical, a beat late.
4. **[5–6s]** **The dunk**, right hand, over #31's late, straight-up contest, with no body contact and no foul. **Rim contact ≈5.3 s.** Dre hangs on the regulation 10 ft rim for a beat. **#31 is too late and lands on his feet.**
5. **[6–8s]** Dre drops, lands balanced on both feet, and walks away upcourt without celebrating as the arena erupts.
Defender's reactions: #9 bites on the crossover with his hips, sized to one move. #31 plays it right (verticality, no foul) and is simply late, then lands on his feet. **Don't use the `dre.md` portable poster line here:** it has the defender "rise with him and fall", and P4 has no fall.
Slow motion: none. Real speed (the trailer's featured slow motion is elsewhere: T1, the swat, P1).
Camera: [0–3.5s] a **low sideline tracking shot at knee height**, the ball and both of Dre's feet in frame. As he drives, the camera swings **low under the right side of the basket, looking up**: the rim and arena LEDs in the top third, clearly above every head until the takeoff, Dre rising in the lower right, #31's raised hands mid-frame. Last beat: a low wide of Dre walking away, the crowd rising behind him in bokeh.
Hoop QC (every take): the rim at 10 ft and above every head until the takeoff; #31's raised hands well below the rim until he leaves the floor; Dre's hand above the rim only at the top of his jump; the ball stays in his hand to the rim (no teleport) and goes through the rim, not the backboard; #31 lands on his feet; no logos on shoes, court or stanchion. **Trailer v5's hard rule: two takes that fail the hoop-height or rim-contact check → stop, use P2, lock.**
Sound cues for foley: deep hardwood dribbles, the crossover's squeak and plant, #9's sneaker skid, the takeoff, **a heavy rim hit and the hang's creak** (TR-1B's biggest hit), the net, two sneakers landing, the arena going from a roar to an eruption.
Seedance text: Arena lighting with navy and silver accents and haze in @ArenaHighRollers: on the right wing, @Dre25 in his navy and silver number 7 jersey pounds a low handle at knee height at a defender from @RoadTeamM (white uniform, number 9), snaps a single low crossover from right to left and explodes past the defender's hip into the paint; after one hard dribble he takes off a stride inside the paint with the ball cocked behind his head in his right hand and dunks over the tall white-uniformed big, number 31, who rises straight up, too late, and lands on his feet; @Dre25 hangs on the rim for a beat, drops, lands balanced and walks away without celebrating as the arena erupts. Low sideline tracking at knee height, then low under the right side of the basket looking up with the rim and arena lights at the top of the frame; real speed; no readable text, no logos.
Negative: low rim, lowered basket, rim at head height, undersized hoop, ball floating or teleporting, extra hands or arms, feet sliding, extra steps after the gather, the ball passing through the rim or backboard, the defender falling, logos, any real player's face or name.
Character note: the showman at his peak, and the loudest image of him in the trailer. He doesn't celebrate, because nobody he plays for is in the building. Nia's V.O. ("I didn't think about Dre Coleman anymore.") runs over it, and the picture calls her a liar.
**Trailer slot (v5):** 0:38.3–0:41.3, Movement 2 ("The Run"), under DRE COLEMAN / #7 · MAX CONTRACT and V.O. 5. **In-point = the rim-contact frame − 1.9 s; out = in + 3.0 s** (≈gen 3.4–6.4 if contact lands at 5.3), so the rim hits on 0:40.2 and nothing else moves. Also used for 3.0 s in the 60 s and the 30 s. **Fallback:** P2, gen 0:03.5–0:06.5, with the same super and V.O.
References: @Dre25, @RoadTeamM, @ArenaHighRollers.

---

## 6. New assets needed (none exist yet)

All prompts go to `reference/new-assets/` via the visual-consistency agent (characters) and the location scout (locations); add the tags to `bible/tags.md` as **needed**. Sheets use the house style line. Briefs:

**Characters**
| Tag | Brief |
| --- | --- |
| **@Nia10** | Nia at 10 (Aug 2011): a small, skinny 10-year-old Black girl from Compton, about 4'7", long legs, warm medium-brown skin, high cheekbones, bright sharp eyes (the same face as @Nia17, younger), **two thick braids tied with red hair ties and a few red beads**. An oversized faded maroon tee (her daddy's rec-center maroon, no text), black basketball shorts past her knees, scuffed hand-me-down white high-tops, no logos. Headshots: fierce game face, sly grin, blank "I told you", laughing. |
| **@Dre10** | Dre at 10 (Aug 2011): a skinny 10-year-old Black boy from Gardena, about 4'10", long arms, deep brown skin, a short curly top (match the corrected @Dre17 hair from the locked Ep 1 frames), boyish face, warm dark eyes. A plain white tank top **with a 7 drawn on the front in black marker** (proposal: the origin of his number; say no if Will doesn't want it), gray basketball shorts too long for him, black high-tops a size too big. Headshots: cocky grin, concentrating, jaw drop, laughing. |
| **@CoachRay2011** | Coach Ray in 2011. His 2026 sheet reads mid-60s, so in 2011 he's about 50. **Flag:** the brief says "about seven years younger"; that's the right step from the 2018 Ray on screen (Ep 2 used the 2026 sheet as filmed), but against the sheet it's about 15 years. My recommendation: he reads **early 50s**, visibly younger than Ep 2's Ray: dark hair graying only at the temples, a black goatee flecked with gray, the same sturdy 6'2" frame with no belly, no reading glasses yet. A deeper, less faded maroon coach's polo, khakis, white sneakers, the whistle on its lanyard. Headshots: stern coaching look, proud small smile, crouched teaching, laughing. *Not a substitute for the 1990s "young Coach Ray" photo on @RecCenterWall (Ep 40), which is about 30 years back and younger still.* |
| **@RowleyBoys2011** | One group sheet of three anonymous boys, 12–13, from the neighborhood, clearly bigger than @Nia10: a tall heavy-set boy in a faded blue tee (the swiper in K1 and the defender in K4), a lanky boy in a black tank, a boy in a gray tee. Plain clothes, no text, no logos; ordinary kids, no stereotyping. |
| **@RoadTeamW** | Two anonymous WNBA opponents in plain white uniforms with charcoal trim, numbers only: a quick 5'10" guard, #14, and a 6'5" center, #44. Original faces. |
| **@RoadTeamM** | Two anonymous NBA opponents in the same white-and-charcoal design: a 6'6" wing, #9, and a 7'0" big, #31. Original faces. |
| *(no tag)* | High Rollers teammates in P2 (screener and passer) are blurred navy uniforms; no sheet. |

**Locations**
| Tag | Brief |
| --- | --- |
| **@RowleyPark2011** | A time variant of @RowleyPark, **summer afternoon, 2011**: old, slightly bent steel rims with **chain nets** (one net with a few snapped links hanging), the green and red surface more faded and cracked with weeds in the cracks, faded lines, the chain-link fence with one curled-back gap, a green metal bench, the tan stucco rec center with the Ep 1 roofline and a **newer, unrusted AC unit**, the old floodlight pole, palms. Bright, sun-bleached, warm. No people, no text, no logos. |
| **@ArenaHighRollers** | A **game-night navy-and-silver dressing of @Arena** (the arena is one building): polished hardwood with navy and silver paint, a full crowd in shadow with phone lights, arena LEDs and haze, energetic and bright. Not the muted, underexposed @HighRollersBench look (that's Ep 26's fall). No readable text, no logos. |
| *(no new tag)* | Era 2 uses the built @RowleyPark (the 2018 plate, old rims) with "golden hour" written into the prompt. If Seedance won't relight the night plate convincingly, ask the location scout for a golden-hour still of the same court (`@RowleyParkGolden2018`). |

**Match plates (GPT Image, end frames, not character references)**
| Tag | Brief |
| --- | --- |
| **@PlateA_Nia10** | Made from P1's crossover frame: the same low, frontal composition with @Nia10 on @RowleyPark2011, a bigger boy's hip and reaching hand soft in the left foreground, the ball low between her feet. End frame for K4. |
| **@PlateB_Dre10** | Made from P2's release frame: the same from-behind composition with @Dre10 on @RowleyPark2011, arm extended, the ball just off his fingertips, the old chain-net rim centered at the top. End frame for K2. |

**Also:** @Dre17's hair fix (fuller curly top, per `bible/tags.md`) should be done before T1 and T2 are generated.

---

## 7. Trailer placement overview (for the marketing agent and Will)

The three movements, the swish-sound signature and the shape of the music (a slow R&B piano build, a hard drop, then silence before the title) are kept. Adding the inserts **lengthens the trailer to about 1:18**, so the anchors move: the build runs to about 0:45, **the drop lands at about 0:45.5 on the Pair A match cut**, and the music cuts at about 1:11. Final timing is the marketing agent's and Will's call; these are suggested slots.

| v2 time | Clip | Movement | Note |
| --- | --- | --- | --- |
| 0:00–0:03 | Ep 1 SUV chase (locked) | 1 | unchanged open, swish sound |
| 0:03–0:05 | **K1** look-away pass | 1 | on-screen text proposal across 0:03–0:12: THEY GREW UP ON ONE COURT |
| 0:05–0:06.5 | **K3** Dre points at the popsicles | 1 | the first meeting |
| 0:06.5–0:08 | **K2** Ray's fingers on the elbow | 1 | plant only; no release yet |
| 0:08–0:10 | **T1** Nia's hesi into the reverse | 1 | |
| 0:10–0:12 | **T2** Dre's step-back, chain net in slow motion | 1 | light-match up to the roof |
| 0:12–0:25 | Ep 1 rooftop, window, Ep 3 ×2 (existing) | 1 | as now, shifted; dip to black after |
| 0:25–0:26.5 | **K2** release, slow motion → | 2 | **Pair B**, into Ep 4 |
| 0:26.5–0:29.5 | Ep 4 Dre's jumper from behind, "Nia?" | 2 | existing |
| 0:29.5–0:32.5 | Ep 5 Sc 1 "And if I win?" "You won't." | 2 | existing |
| 0:32.5–0:33.5 | **K3** kid fadeaway → | 2 | **Pair C**, into Ep 5 |
| 0:33.5–0:35 | Ep 5 Sc 2 fadeaway, "Talk." | 2 | existing |
| 0:35–0:45 | Eps 6, 9, 10 (existing) | 2 | as now, shifted |
| 0:45–0:45.5 | **K4** kid crossover (near silence) → | 2→3 | **Pair A** |
| **0:45.5–0:49.5** | **P1** Nia's crossover into the scoop, **on the drop** | 3 | slow motion on the scoop only |
| 0:49.5–1:00 | Eps 12, 14, 15, 18 (existing) | 3 | Ep 12's line can start under P1's last second |
| 1:00–1:00.5 | **T2** landing → | 3 | **Pair D** |
| 1:00.5–1:02.5 | **P3** Dre's step-back three, arena roar | 3 | |
| 1:02.5–1:04.5 | Eps 16, 17 (existing) | 3 | |
| 1:04.5–1:06 | **P2** Dre's catch-and-shoot | 3 | optional K2 flash first (Pair B again) |
| 1:06–1:18 | Eps 19, 20, 22, black, title (existing) | 3 | music cuts at ~1:11, as now at 0:53 |

**If the trailer must stay at 60 seconds,** the inserts that do the most work are: T2 (Movement 1), K2 → Ep 4 (Movement 2), K4 → P1 on the drop, and P3 (Movement 3). That's about 9 seconds; the marketing agent decides which existing shots give it up.

**Slow-motion budget across the trailer:** at most one slow moment per movement from these inserts (T2's net in 1, K2's release in 2, P1's scoop in 3). Every other insert plays at real speed.

**Mix:** mute Seedance audio as the trailer already does. Rowley clips carry the chain net's bright metallic *chhk* and dry asphalt; arena clips carry the nylon swish and hardwood. The trailer's signature "swish" (open, drop, title) is the nylon sound, so the drop at P1's crossover and the swish at its finish line up naturally.

---

## 8. Prompt wrapper for the Seedance builder

Each insert is a 5–10 s clip, not a 30 s scene, so beats run from 0 to the clip length. Wrap each Seedance text above like this (rules 9, 13 and 16 of `bible/seedance-style.md`):

```
Vertical 9:16, photorealistic cinematic, <look words from the era>. Location @<Place>, <time of day>. <wardrobe line if needed>. One continuous shot, no cuts. [0-Xs] <Seedance text>. Real game speed except the one slow-motion moment. No subtitles, no text.
Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only.
```

There's no dialogue in any insert, so no mouths move and nothing needs ElevenLabs. Attach the end-frame plates to K4 and K2.

---

## 9. Open items for Will

1. **New canon details (small):** kid Dre's marker-drawn "7" on a white tank; the 2018 one-on-one placed on Aug 11, the hour before the roof (or any undated July evening); the H-O-R-S-E-for-popsicles first meeting in Aug 2011, which Nia wins (from the Ep 5 V.O.).
2. **Coach Ray's 2011 age:** early 50s per the sheet math, versus "about seven years younger" in the brief (see @CoachRay2011).
3. **P1's ending:** the wrong-foot scoop (new) or the no-look dime to Tasha (echoes Eps 10 and 18). I recommend the scoop.
4. **Trailer length:** about 1:18 with every insert, or a 60-second cut with four of them (§7).
5. **The 2011 look** is new to the look bible; it goes to the colorist to calibrate.
6. **Ep 5's fadeaway frame** must be pulled before K3 is generated, so Pair C's camera matches as filmed.
7. **P4 "Poster" (added Dec 21, trailer v5 reconcile):** approve the spec in §5. It's generated first, and two takes that fail the hoop or rim-contact check send the trailer to P2. Proposal for the registry (not made): add P4 to the usage of @RoadTeamM and @ArenaHighRollers in `bible/tags.md`.
