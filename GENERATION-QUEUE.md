# Swish: generation queue

Every image and video prompt that's ready to generate, with its tag, in the order to make them. The prompts are copied word for word from their source files, which are named under each section. If a source file changes, rebuild this file.

> **Confidential until Ep 31 airs:** @VictorHand and the @Victor watch edit reveal who the man in the Ep 2 car is.

**Not in this file:** Seedance video prompts for Eps 23–40. Each episode gets its prompts when it runs through `/swish-episode`. Prompts for Eps 3–22 are already in the Swish doc.

## Order of work

| # | What | Tags | Used in |
| --- | --- | --- | --- |
| 1 | Ep 1 fix | (video) the replacement close-up | Ep 1 |
| 2 | Ep 2 reference images | @Dre17Hoodie, @VictorHand, @Victor (sheet edit), @SUVBackSeat2018 | Ep 2 Scene 1 |
| 3 | Ep 2 video | (video) Scene 1 plus the fallback pickup | Ep 2 |
| 3b | Ep 3 montage | (video) cold open Clips A and B (@Nia24Seattle, @SeattleGym) | Ep 3 |
| 4 | New characters | @Walt, @Ren, @Tala, @LolaIsing, @BrandExec, @HRCoach, @Book, @Zay, @Smoke | Eps 10–40 |
| 5 | New wardrobe | @Nia24Manila, @Dre25GotNext, @Dre25Courtside, @Dre25NYHoodie | Eps 24–37 |
| 6 | New locations | 23 tags (listed in Part 3) | Eps 23–40 |
| 7 | Trailer reference images | @Nia10, @Dre10, @CoachRay2011, @RowleyBoys2011, @RoadTeamW, @RoadTeamM, @RowleyPark2011, @ArenaHighRollers, (@RowleyParkGolden2018), @PlateA_Nia10, @PlateB_Dre10 | Season 1 trailer |
| 8 | Trailer video | (video) K1–K4, T1–T2, P1–P3 | Season 1 trailer |

Image settings: character sheets are 16:9 on light gray. Locations are 1024×1536 vertical, as empty sets. Save each image under its tag name so it matches the Seedance prompts. Generate each sheet about 4 times and keep the one with the most consistent face.

---

# Part 1: Ep 1 and Ep 2 (generate now)

## 1. Ep 1 replacement close-up (Seedance)

Source: `episodes/ep01/shot-replacement.md`. It replaces 0:28.8–0:32.8 of the locked cut, where Nia's eyes look crossed. Generate at 5 seconds and trim to 4.0. Nia must look **toward screen right**.

**Option A (recommended)** · References: @Nia17 (plus a still from the wide rooftop shot as the first frame)

```
Vertical 9:16, photorealistic cinematic, 35mm film grain, golden hour backlight, shallow depth of field. Location @Rooftop at sunset, the sky behind her glowing orange to pink, softly out of focus. Character: the teenage girl from @Nia17, two long thick braids with a center part, small silver stud earrings, faded red tank top.
[0-5s] Locked-off intimate close-up, framed from the collarbones up, her face in the upper-middle of the vertical frame. She sits on the parapet, her body angled slightly toward screen right. She looks toward screen right at the boy beside her, just off camera. Both eyes look at the same point, parallel and naturally aligned, focused, with relaxed lids and soft catchlights from the setting sun. A slow, teasing smile spreads across her face, then she gives a small single nod and a quick blink. The camera holds still. Her head moves very little.
No dialogue. No subtitles, no text.
Audio: no music, no score, no soundtrack. Natural ambient sound only: light wind.
```

**Option B (if the eyes keep failing): over-the-shoulder.** Use Option A's prompt with its framing line replaced by this, and add @Dre17 to the references:

```
Over-the-shoulder shot from behind @Dre17's right shoulder, his white number 7 jersey and the side of his head soft and out of focus in the foreground at screen left; @Nia17 in three-quarter view at screen right, looking at him.
```

## 2. Ep 2 reference images (GPT Image)

Generate in this order. The checks for each are in `episodes/ep02/PACKAGE.md`.

### @Dre17Hoodie · Ep 2 Scene 1

Source: `reference/new-assets/Dre17-black-hoodie.md`. Make it as an edit of the @Dre17 sheet using the **full prompt**, so the face holds and the hair matches Ep 1's fuller curly top.

**Full prompt:**

```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: 17-year-old Black boy from Gardena, California, high school basketball star, tall and skinny, deep brown skin, short fade on the sides with a fuller soft curly top, no beard, boyish face, warm dark eyes, no earrings, no chain. Top row: full-body front, three-quarter, side profile, back, wearing a plain soft-black heavyweight cotton fleece pullover hoodie with a matte brushed surface and a relaxed, slightly roomy fit, the shoulder seams dropping a little, the hood down and bunched in a thick soft roll around the back and sides of his neck, a high closed neckline with no collar, jersey or shirt showing underneath, no drawstrings, ribbed cuffs and hem, a kangaroo pocket, plain black straight-leg jeans with no rips, and plain black high-top sneakers. Bottom row: four headshots in the same black hoodie, hood down, showing sad and guilty, looking back over his right shoulder with his jaw set, eyes sliding sideways without turning his head, a blank, numb stare straight ahead. Right panel: seated on a plain black bench in the same outfit, body square to the camera, both hands flat on his knees, and a close view of his left hand resting flat on the left knee of the black jeans against the black hoodie cuff.
```

**Quick edit line (keeps the sheet's shorter hair):**

```
Edit this character sheet without regenerating his face: keep his face, skin, hair, build, the four top-row turnarounds and the four bottom-row headshots exactly as they are, and replace the right-panel outfit with a new outfit panel showing him twice, standing full-body front view and seated on a plain black bench with both hands flat on his knees, in a plain soft-black heavyweight cotton fleece pullover hoodie with a relaxed, slightly roomy fit, the hood down and bunched in a thick soft roll around the back of his neck, a high closed neckline with no collar, jersey or shirt showing underneath, no drawstrings, ribbed cuffs and hem, a kangaroo pocket, plain black straight-leg jeans and plain black high-top sneakers, no print, no logos, no jewelry.
```

### @VictorHand · Ep 2 Scene 1 (and watch shots in Eps 31, 33)

Source: `reference/new-assets/Victor-hand-panel.md`. Hands only; never a face.

```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: the hands and forearms only of a trim, well-kept white man of about fifty, a polished sports-business executive; no face, head, neck or shoulders appear in any panel, every panel is framed from the elbow down. Light skin with a faint warm tan, long fingers, short manicured clean nails, faint veins on the backs of the hands, a light dusting of fine pale hair on the forearms, no age spots, no scars, no tattoos, no rings on either hand. He wears a perfectly tailored charcoal wool suit with a black dress shirt: on each arm a plain charcoal suit sleeve with no visible buttons, and about half an inch of black single-button barrel shirt cuff, no cufflinks. On his left wrist only, sitting snug at the wrist bone just below the black cuff, a heavy, chunky polished yellow-gold watch with a round thick gold case, a solid gold link bracelet, and a plain champagne-gold dial with simple gold baton hour markers, no numerals, no text, no logo. His right wrist is bare. The same watch, cuff and hands, identical in every panel. Top row: four views of the left hand and forearm resting still: the back of the hand flat and level, the palm side turned up with the bracelet clasp visible, a side profile at wrist height showing the thickness of the gold case against the black cuff, and a macro close-up of the watch face with the black shirt cuff and charcoal sleeve edge. Bottom row: four action poses of the left hand and forearm: reaching back between the tops of two black leather car seat backs over a dark center console, fingers relaxed and open; lifting a plain black smartphone in a matte black case between thumb and fingers, the screen turned away and dark; setting the same phone face down on a black leather seat cushion with the flat of his fingers on its back; the hand withdrawing, palm down, the gold watch catching a soft highlight. Right panel: both hands together at chest height, the right hand straightening the black cuff over the gold watch on the left wrist, showing the bare right wrist and no rings on either hand.
```

### @Victor sheet edit · Eps 31, 33

Edit the existing @Victor sheet (keeps his face):

```
Edit this character sheet without regenerating it: keep every existing panel, his face, silver slicked-back hair, rimless glasses, build, poses and both outfits exactly as they are; in every panel where his left wrist shows, make the watch a heavy, chunky polished yellow-gold watch with a round gold case, a solid gold link bracelet and a plain champagne-gold dial with no numerals, text or logo, worn on the left wrist under a black shirt cuff and charcoal suit sleeve, with a bare right wrist and no rings; and add one new small panel at the bottom right showing only his left hand and forearm from the elbow down, reaching forward, palm down, with that same watch, black cuff and charcoal sleeve, no face.
```

### @SUVBackSeat2018 · Ep 2 Scene 1

Source: `reference/new-assets/SUVBackSeat2018.md` (blocking notes are there).

```
Photorealistic cinematic still, vertical 9:16 composition. The interior of a black full-size SUV in early morning, seen from between the two front seats looking straight back at an empty rear bench seat in black leather. The seat is smooth, with subtle stitched panels and soft creases. The right-side rear seat, on the left of the frame, is slightly worn, and the middle cushion beside it is bare and empty. Black door panels, a black headliner and black seatbelts with plain unmarked buckles. On the left edge of the frame, the closed rear side window has dark privacy tint, with a thin chrome trim line visible along the outside of the window sill. Above the headrests, past a third row folded completely flat into a dark, empty load floor, with no headrests or seatbacks blocking the glass, the wide rear window frames a straight residential street receding behind the car toward a vanishing point in the upper middle of the frame: on the left side of the street, a modest single-story pale yellow stucco house with white trim and a basketball hoop over the garage, a low chain-link fence, patchy grass, a cracked sidewalk and a few parked cars along the curb, tall thin palm trees and wooden power poles with sagging power lines, all fading into soft morning haze under a pale peach and lavender sky. Low warm sun comes from the side of the street, raking across the road and lighting the front of the yellow house and the parked cars warm from the side; the sun is not in the rear window and nothing outside is backlit or in silhouette. Seen through the dark tint, the street is muted, darker and slightly cooler, a dim amber-gray picture of the warm, side-lit morning, still clearly lit from the side, while the cabin sits in cool, deep shadow, lit only by soft window light that catches the leather seams, with a faint sliver of warm sun through the closed far-side window on the right of the frame. Shallow depth of field: the seat is sharp and the street is softly out of focus. Quiet, closed-in, heartbreaking mood. Shot on 35mm, soft film grain. No people, no text, no logos, no badges, no visible license plates.
```

## 3. Ep 2 Scene 1 video (Seedance)

Source: `episodes/ep02/seedance.md`. Run the four short tests in `episodes/ep02/PACKAGE.md` first. Scene 2 is as filmed, so there's nothing to regenerate.

### Scene 1: The Back Seat · References: @Dre17Hoodie, @Nia17, @VictorHand, @SUVBackSeat2018, @NiaCallScreen

```
Vertical 9:16, photorealistic cinematic, 35mm film grain, soft hazy early-morning light through dark tinted glass. Location @SUVBackSeat2018, early morning: the interior of a black full-size SUV, black leather rear bench, black headliner, dark privacy tint on every rear window, moving slowly and smoothly away down a straight residential street. Inside, the cabin is cool, deep shadow with no lights on. Through the dark rear window, the street is a muted amber picture of the warm morning, a stop or two darker and less saturated: low warm sun from the right of the frame, across the street, lights the yellow house and the girl's face from the side, under a pale peach and lavender sky with soft haze; the sun is never in the rear window, and every face and house front outside is clearly lit from the side. A faint sliver of warm sun falls through the closed side window on the right of the frame. Rich, natural dark skin tones on the two teenagers. @Dre17Hoodie wears a plain soft-black heavyweight fleece pullover hoodie, hood down, the high closed fleece neckline covering his collarbone, plain black straight-leg jeans and black high-tops, no jewelry; short fade with a fuller curly top. Seen through the tinted rear window, @Nia17 wears a fitted plain white crew-neck tee, light-wash frayed denim cutoff shorts and small silver stud earrings only, two thick cornrow braids, her hands empty. A grown man's light-skinned left hand and forearm from @VictorHand: a heavy polished yellow-gold watch with a plain dial on a gold link bracelet, a black shirt cuff, a charcoal suit sleeve, no rings; his face is never in frame. No logos or readable text on any clothing. Camera: low between the two front seats at headrest height, looking straight back; the third row is folded flat, with no headrests between the lens and the rear glass. @Dre17Hoodie, the teenage boy, sits in the rear seat on the left of the frame, body square to the camera, his head high in the upper left of the frame, just left of the vanishing point, the wide rear window directly behind it. The middle cushion and the rear seat on the right of the frame are empty. Through the rear glass the straight street runs away to a vanishing point in the upper middle of the frame; on the left side of the street: the curb, a few parked cars, a pale yellow stucco house with a hoop over the garage and a chain-link fence, a small red bike on its side by the curb; tall palms and power lines above. He never turns toward the rear window. No documents, no dashboard or seatback screens, no screens anywhere except the front of the phone, no badges, no license plates anywhere.
One continuous shot from 0 to 16s, no cuts. The camera is locked off with the faintest slow push-in.
[0-3s] Focus on the rear window; @Dre17Hoodie's head is a soft, out-of-focus dark shape high in the foreground. Framed in the glass, close, only a few car lengths behind the bumper, warm sun on her face from the side: @Nia17, the girl in the white tee, outside on the street behind the car, sprints straight at the camera down the middle of the road, braids flying, right arm out and reaching, hand open and empty, her mouth wide open shouting his name; through the closed glass it reaches the cabin only as a faint, muffled cry.
[3-7s] Same shot, continuous. The SUV gains speed, smooth and quiet, and the gap opens: @Nia17 recedes, shrinking and rising in the glass toward the vanishing point, closer to the edge of his dark head, still running, still reaching, her mouth still opening on his name with no sound. The focus slowly racks from her to the face of @Dre17Hoodie: jaw set, eyes forward.
[7-11s] Same shot, his face now sharp. @Dre17Hoodie's eyes slide hard to the left of the frame, toward his right shoulder, and stop there, his head perfectly still; then his eyes come back to the front. His hands rest on his knees.
[11-16s] Same shot. Far down the street, small now, just beside his ear, @Nia17 stops dead in the middle of the road, stands still a beat, then turns and steps toward the left of the frame, toward the curb and the red bike, and passes behind the soft dark shape of his head. She does not come out the other side: she is hidden behind the parked cars at the curb and lost in the haze. Behind the still face of @Dre17Hoodie: an empty street, palms, power lines, warm haze. Hold.
[16-19s] Cut to a low, intimate insert on the lap of @Dre17Hoodie, very shallow depth of field. The SUV keeps driving the whole time: through the tinted side window behind the boy, palm trunks, power-line poles and parked cars slide steadily past; soft bands of warm sun and tree shadow sweep across his lap and the leather every second or two; the cabin sways gently with the road. Nothing outside the window is still. The phone is a 2018-era smartphone: plain black, a matte black back, a round home button below the screen, thin bezels above and below the screen, no notch, no cutout, no logo. It has ONE screen, on the front only, and it stays screen up the whole time. The phone lies screen up on his LEFT thigh, the inboard leg nearest the middle seat, upright, its top toward his knee. The screen lights up with the incoming-call screen from @NiaCallScreen: a dark plum-purple blurred background, the name "Nia" and the word "home" near the top, a red Decline button and a green Accept button near the bottom. It buzzes on his thigh, and its cold glow is the only bright light inside the cabin. Above it, soft and out of focus, his chin dips as his eyes drop to it.
[19-24s] Same low insert, camera still, the car still moving. The boy moves: both of his hands go to the ringing phone and pick it up off his thigh, and his right thumb slides toward the green Accept button. Before he can press it, a grown man's light-skinned left hand and forearm from @VictorHand come into frame from the front passenger seat, over the center console at the left edge of the frame: a heavy polished yellow-gold watch on a gold link bracelet on the left wrist, a black shirt cuff, a charcoal suit sleeve, no rings. Only the hand and forearm are ever visible; everything else of him stays out of frame. The man's hand reaches back fast and closes over both of the boy's hands, pressing them, and the ringing phone, back down flat onto the boy's left thigh, and holds them there, firm but not violent. His voice comes from the front passenger seat, off screen, flat and unhurried, while the boy's mouth stays closed: "No calls. No distractions."
[24-27s] Same insert. The man's hand stays one beat longer, then lifts away out of frame and does not come back. The boy's hands stay where they were pushed, flat over the phone on his left thigh, still screen up; it keeps ringing between his fingers, the call screen's glow showing through them. His right thumb lifts a quarter inch toward Accept, then presses flat again.
[27-30s] Same insert, held, no camera move. The ringing stops and the screen dims to black under his fingers: dark denim, stillness, silence. His hands do not move. In the last second the screen lights up again under his fingers and the phone buzzes. Hold on his hands and the light.
No subtitles, no text.
Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only.
```

### Standalone regeneration, "The Hands" (16–30s) · References: @Dre17Hoodie, @VictorHand, @SUVBackSeat2018, @NiaCallScreen

Will's rescript: Dre picks the phone up to answer and the man pushes his hands down. Generate at 14s. @NiaCallScreen is your incoming-call screenshot. If the screen text garbles, generate a plain plum-purple glow and track the screenshot onto the phone in FCPX.

```
Vertical 9:16, photorealistic cinematic, 35mm film grain, soft hazy early-morning light through dark tinted glass. Location @SUVBackSeat2018: the rear seat of a black SUV that is driving down a straight residential street at an easy, steady speed. Inside, the cabin is cool, deep shadow with no lights on. Rich, natural dark skin tones on the teenage boy. @Dre17Hoodie wears a plain soft-black heavyweight fleece pullover hoodie, hood down, plain black straight-leg jeans. The SUV keeps driving the whole time: through the tinted side window behind the boy, palm trunks, power-line poles and parked cars slide steadily past; soft bands of warm sun and tree shadow sweep across his lap and the leather every second or two; the cabin sways gently with the road. Nothing outside the window is still. The phone is a 2018-era smartphone: plain black, a matte black back, a round home button below the screen, thin bezels above and below the screen, no notch, no cutout, no logo. It has ONE screen, on the front only, and it stays screen up the whole time.
[0-3s] Low, intimate insert on the lap of @Dre17Hoodie, very shallow depth of field. The phone lies screen up on his LEFT thigh, the inboard leg nearest the middle seat, upright, its top toward his knee. The screen lights up with the incoming-call screen from @NiaCallScreen: a dark plum-purple blurred background, the name "Nia" and the word "home" near the top, a red Decline button and a green Accept button near the bottom. It buzzes on his thigh; its cold glow is the only bright light inside the cabin. Above it, soft and out of focus, his chin dips as his eyes drop to it.
[3-6s] Same insert, camera still, the car still moving. The boy moves: both of his hands go to the ringing phone and pick it up off his thigh, and his right thumb slides toward the green Accept button.
[6-10s] Before he can press it, a grown man's light-skinned left hand and forearm from @VictorHand come into frame from the front passenger seat, over the center console at the left edge of the frame: a heavy polished yellow-gold watch on a gold link bracelet on the left wrist, a black shirt cuff, a charcoal suit sleeve, no rings. Only the hand and forearm are ever visible; everything else of him stays out of frame. The man's hand reaches back fast and closes over both of the boy's hands, pressing them, and the ringing phone, back down flat onto the boy's left thigh, and holds them there, firm but not violent. His voice comes from the front passenger seat, off screen, flat and unhurried, while the boy's mouth stays closed: "No calls. No distractions."
[10-12s] The man's hand stays one beat longer, then lifts away out of frame. The boy's hands stay where they were pushed, flat over the phone, still screen up; it keeps ringing between his fingers, the glow showing through them. His right thumb lifts a quarter inch toward Accept, then presses flat again.
[12-14s] The ringing stops and the screen dims to black under his fingers. Silence. His hands do not move. In the last second the screen lights up again under his fingers and the phone buzzes. Hold.
No subtitles, no other text on screen.
Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only.
```

### Fallback pickup (11–16s, only if the long shot drifts) · References: @Dre17Hoodie, @Nia17, @SUVBackSeat2018

```
Vertical 9:16, photorealistic cinematic, 35mm film grain, soft hazy early-morning light through dark tinted glass. Follow the camera framing, lens, timing and head movement of @PrevisLookDown exactly, but not its grey-box look: render real people, real fabric and a real car interior. Location @SUVBackSeat2018: the rear seat of a black SUV driving down a straight residential street; inside, the cabin is cool, deep shadow with no lights on; the rear window behind him is a soft, bright, out-of-focus wash of the warm hazy morning, with bands of sun and tree shadow sweeping across him every second or two as the car drives. Medium close-up on @Dre17Hoodie, the 17-year-old boy, from between the front seats at a slightly low angle, 35mm lens, shallow depth of field, focus on his face: plain soft-black heavyweight fleece pullover hoodie, hood down, short fade with a fuller curly top, no jewelry, rich natural dark skin tones.
[0-0.6s] He sits still, looking straight ahead, jaw set, eyes forward.
[0.6-1.4s] A phone buzzes once in his lap, below the frame. A cold, faint plum-white glow comes up from below and lights the underside of his chin and the front of the hoodie. His eyes drop first, then his head tips down about thirty degrees and turns slightly to his left, toward the light in his lap.
[1.4-4s] Hold: he looks down at the glow, still, mouth closed, the cold light on his face, the warm morning blurred behind him. The phone buzzes again. He doesn't look away.
No subtitles, no text. No phone visible in frame, only its light.
Audio: no music, no score, no soundtrack. Natural ambient sound only: cabin hum, road, the phone's buzz.
```

## 3b. Ep 3 montage (Seedance): cold open "Shows Up"

Source: `episodes/ep03/seedance-montage.md` (script: `montage-script.md`; moves: `choreography.md`; camera: `camera.md`). Will's request: an opening training montage. A new 15s cold open, cut in FCPX **before** the as-filmed Ep 3 Scene 1, landing on her as-filmed three. Two clips, each generated at 10s and tightened by the speed ramps to 7s (A) and 8s (B). Nothing new to make: attach @Nia24Seattle and @SeattleGym. The supers, V.O. timing, fallback split and sound note are in the source file.

#### Clip A: The Handle · References: @Nia24Seattle, @SeattleGym
Generate at 10s. In the cut: 0:00-0:07.

```
Vertical 9:16, photorealistic cinematic, cool overcast daylight through tall windows, slight haze in the high light, 35mm film grain, high energy. Location @SeattleGym, early morning, empty except for the people named here; five orange training cones in a tight straight line on the hardwood about three feet apart, a plain folding chair at the top of the key, and on the wooden sideline bench a water bottle and a phone lying face down. @Nia24Seattle wears the outfit from her sheet: forest green crew T-shirt, white athletic shorts, forest green compression sleeves and plain forest green and white sneakers, braids in a high ponytail, no earrings. Two adult trainers in plain dark gear, black T-shirts and black joggers, each holding a black rectangular foam contact pad; no logos or text on any clothing or equipment. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
[0-3s] Low frontal shot from floor level, head to toe, @Nia24Seattle centered. She stands low in a staggered stance and pounds two basketballs at once at knee height, alternating hard, then together, then crossing both balls in front of her shins to swap hands, her fingertips only, her eyes up and level the whole time. A trainer's black foam pad swipes down at the right-hand ball from the edge of the frame; she snatches it back behind her heel so the pad slaps the empty floor, and the left ball never misses a beat. Then a sudden fast crash zoom into her eyes, which stay up, still and calm.
[3-7s] A fast whip pan lands on a low tracking shot at knee height alongside the cones. @Nia24Seattle weaves the tight line of five orange cones at full speed with the ball below her knee: a low crossover, then between the legs, then a behind-the-back wrap around her hip, her eyes up, then an in-and-out with her left hand. The behind-the-back plays in slow motion, then snaps back to full speed. At the folding chair she hesitates, chest rising and eyes on the rim, then explodes past it on a long, low first step with her off arm up.
[7-10s] An FPV drone shot chases @Nia24Seattle from just behind her heels, low and fast, banks over the sideline bench past the face-down phone, and threads between the two trainers as she bursts into a speed dribble down the lane toward them; they square up and raise their black foam pads.
No subtitles, no text.
Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only.
```

#### Clip B: The Contact · References: @Nia24Seattle, @SeattleGym
Generate at 10s. In the cut: 0:07-0:15. The last whip pan hands off to the as-filmed three.

```
Vertical 9:16, photorealistic cinematic, cool overcast daylight through tall windows, slight haze in the high light, 35mm film grain, high energy. Location @SeattleGym, early morning, empty except for the people named here; glass backboard, nylon net. @Nia24Seattle wears the outfit from her sheet: forest green crew T-shirt, white athletic shorts, forest green compression sleeves and plain forest green and white sneakers, braids in a high ponytail, no earrings. Two adult trainers in plain dark gear, black T-shirts and black joggers, each holding a black rectangular foam contact pad in both hands; no logos or text on any clothing or equipment. The trainers bump her body and swipe at the ball but never grab her arms. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
[0-3s] Low handheld tracking shot from the baseline, the rim high in the frame. A trainer steps in front of @Nia24Seattle with a black foam pad; she gathers on her right foot, takes one long euro step to the left around the pad as it punches empty air, and lays it in high off the glass with her left hand, landing balanced.
[3-4.5s] Same angle. She jump-stops at the front of the rim, shot-fakes so the trainer's pad flies up, and scoops the ball underhand with her left hand under the pad, kissing it high off the glass.
[4.5-6.5s] A fast whip pan lands on a low baseline angle, the rim at the top of the frame. @Nia24Seattle drives hard along the baseline and leaves the floor off her left foot; the second trainer slams a black foam pad into her hip in midair. The moment of contact plays in slow motion: her body tilts, the ball stays high and away from the pad. Then full speed: she hangs under the rim and finishes a reverse layup with her right hand off the glass on the far side.
[6.5-8.5s] Frontal medium close-up from under the rim. In the middle of the lane both trainers raise their black pads high overhead; @Nia24Seattle jump-stops on two feet, rises straight up and floats a soft one-handed shot in a high arc over the pads. A dolly zoom: the camera pushes in toward her face as the lens widens, her face holding the same size while the gym behind her stretches away. Her follow-through holds, and it drops clean through the net.
[8.5-10s] Locked-off wide shot, head to toe. The two trainers let their pads drop flat to the floor; one of them says: "That's time." @Nia24Seattle doesn't stop; she backpedals out to the three-point line, one hand up and open for another ball. Then the camera whips fast to the right in a blur.
No subtitles, no text.
Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only.
```

---

# Part 2: Act 3–4 characters and wardrobe (GPT Image)

Sources: `bible/characters-season-v2.md` §6 (Walt, Ren, Tala) and `reference/new-assets/characters-and-wardrobe.md` (everything else, with the locked kit and shoe details at its top).

## 4. Character sheets

### @Walt · Eps 10, 18, 24, 26, 27, 31–39 (on camera in 26 and 39)

```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: Walt Fennimore, 68-year-old Italian-American man from South Philadelphia, veteran television basketball analyst and former small-college coach, 6'0", heavyset, olive skin, a full head of thick swept-back silver-white hair, heavy dark eyebrows going gray, neat white mustache, round tortoiseshell glasses, a heavy gold vintage championship ring on his right hand. Top row: full-body front view, three-quarter view, side profile, back view, wearing a mustard double-breasted suit with a patterned silk pocket square, white shirt, no tie, a black broadcast headset resting around his neck. Bottom row: four close-up headshots showing an open-mouthed joyful yell, pointing a finger mid-exclamation, misty-eyed and tender, a full belly laugh. Right panel: two extra outfits, a red plaid sport coat over a black turtleneck for a studio set, and a navy windbreaker with the headset on for an outdoor night court.
```

### @Ren · Eps 10, 24, 26, 27, 31–37, 39 (on camera in 26 and 39)

```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: Ren Whitcomb, 51-year-old Black woman, retired Hall of Fame basketball player turned television analyst, 6'2", long-limbed with an athlete's upright posture, deep brown skin, close-cropped silver natural hair, gold hoop earrings, slim reading glasses held in one hand. Top row: full-body front view, three-quarter view, side profile, back view, wearing a tailored emerald pantsuit with a silk shell, no pattern. Bottom row: four close-up headshots showing a skeptical raised eyebrow, a small approving smile, a decisive mid-sentence look, a dry one-syllable laugh. Right panel: two extra outfits, a tailored oxblood suit for a studio set, and a black bomber jacket with a broadcast headset for an outdoor night court.
```

### @Tala · Eps 28, 29, 34, 39 (35 audio only)

```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: Tala Macaraeg, 28-year-old Filipina woman, elite professional point guard, 5'9", athletically slender: long-limbed and lean with a slim waist, long legs and narrow, graceful shoulders, toned like a distance runner, not muscular and not bulky, warm golden-brown skin, an oval face with high cheekbones and a soft jawline, almond-shaped quick dark eyes, black hair in a tight low bun with one thin braid along the left side, small star tattoo behind her left ear, black hair tie on her wrist, a thin royal blue athletic headband across her hairline, and a black compression knee sleeve on her left knee, with no logos on either. Top row: full-body front view, three-quarter view, side profile, back view, wearing a royal blue and gold basketball uniform with the number 8. Bottom row: four close-up headshots showing a sly half smile, a fierce game face, laughing with eyes closed, quiet and serious. Right panel: two extra outfits, an oversized faded tee with cargo shorts, rubber flip-flops and a bucket hat; and a royal blue bomber jacket with gold embroidered sun and stars over black jeans and white sneakers.
```

### @LolaIsing

- **Episodes:** 29.
- **Purpose:** Tala's 82-year-old grandmother, front row in her white monobloc chair at the barangay court, the one who hands Nia the plate ("Kumain ka na ba?").

```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: Lola Ising, 82-year-old Filipina grandmother from Malabon, Metro Manila, the matriarch of her neighborhood basketball court, 4'11", small, slight and very upright, warm golden-brown skin with soft deep wrinkles and laugh lines, a round face with a small strong chin, bright quick dark eyes that crinkle when she smiles, thin lips with a teasing curve, pure white hair pulled back neatly into a small low bun, small plain gold stud earrings. Top row: full-body front view, three-quarter view, side profile, back view, standing very straight, wearing a loose knee-length floral daster house dress in faded blue and pink cotton with short sleeves, plain rubber flip-flops, and holding a woven palm-leaf hand fan. Bottom row: four close-up headshots showing a teasing knowing grin, mock-stern concern with her brows raised, laughing with her eyes closed and her hand at her chest, quietly proud and tender. Right panel: two extra looks, the same floral daster with a thin cream knitted cardigan over her shoulders for a warm night, seated upright in a plain white plastic monobloc chair with the woven fan in her lap; and the same seated pose holding out a plate of thick rice noodles in a bright orange sauce topped with shrimp and sliced boiled egg.
```

### @BrandExec (Julian Castell)

- **Episodes:** 24, 25 (29 voice only).
- **Purpose:** the shoe brand's VP of basketball, the gentleman option who sends Nia to Manila and puts a hand on her back as Dre watches. Build him only as @BrandExec; do not create @Julian.

```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: Julian Castell, 34-year-old Afro-Latino man raised in Miami, Florida, vice president of basketball at a sneaker company and a former small-college player, 6'1", trim athletic build with an easy upright posture, warm medium-brown skin, an oval face with a defined jaw, clean-shaven, dark brown eyes with a calm, attentive look, a quick easy smile, short dark tight curls tapered neatly at the sides, a minimalist brushed-steel watch with a plain steel bracelet and a plain dial on his left wrist, no other jewelry. Top row: full-body front view, three-quarter view, side profile, back view, wearing a tailored camel wool overcoat open over a black fine-knit crewneck sweater, slim charcoal trousers and clean minimal white leather sneakers with no logos. Bottom row: four close-up headshots showing a warm charming smile, leaning in to murmur something low and protective, a polished professional look while listening on a phone, a gracious smile that hides disappointment. Right panel: two extra outfits, a navy unstructured blazer over a plain white tee with charcoal trousers and the same white sneakers for a launch event floor; and the black fine-knit sweater alone with the sleeves pushed up, the steel watch visible.
```

### @HRCoach (Coach Gil Serrano)

- **Episodes:** 26, 27, 34 (25 voice only).
- **Purpose:** the new High Rollers head coach who throws Dre the pinnie, benches him, sends him home and, at the Got Next fence, makes the sixth-man call by capping his marker.

```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: Gil Serrano, 48-year-old Puerto Rican man, head coach of a professional basketball team and a former professional player, 5'11", solid compact build with a thick neck and strong forearms, olive skin, a square face with heavy level brows, a slightly crooked nose, deep-set dark brown eyes with a flat, unreadable gaze, a close-trimmed salt-and-pepper beard, a cleanly shaved head, a black dry-erase marker tucked behind his right ear. Top row: full-body front view, three-quarter view, side profile, back view, wearing a plain navy quarter-zip pullover with thin silver trim at the collar and cuffs and no crest, dark gray tapered team pants and plain black training shoes, a plain black clipboard in one hand. Bottom row: four close-up headshots showing a flat, unreadable stare, eyes down reading a clipboard, a barely-there dry nod of approval, a quiet hard look while capping a marker. Right panel: two extra outfits, a tailored navy suit with a silver-gray shirt and no tie for a game-night bench; and a plain black zip windbreaker over a heather gray tee with dark gray pants for an outdoor night court.
```

### @Book (Booker "Book" Tillman)

- **Episodes:** 31–34.
- **Purpose:** the Late Fees captain and old-head post anchor who takes Dre off the Open Run line, tests whether he'll stay, and hangs the chain net around his neck in Ep 34.

```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: Booker "Book" Tillman, 41-year-old Black man from Texas, veteran professional basketball center and captain of a summer street-league crew, 6'7", broad and heavy with thick shoulders, a solid belly and big hands, a powerful post player's frame, dark-brown skin, a broad round face with full cheeks, heavy-lidded amused dark eyes, a wide gap-toothed grin, a thick graying beard with silver at the chin, a cleanly shaved head, black compression knee sleeves on both knees. Top row: full-body front view, three-quarter view, side profile, back view, wearing a mustard-yellow sleeveless basketball jersey with black collar and armhole trim and a large black number 41 on the front and back printed with a slightly uneven distressed rubber-stamp texture, black basketball shorts with a mustard side stripe, the black knee sleeves, and plain black high-top basketball shoes with no logos. Bottom row: four close-up headshots showing a deep amused belly laugh, a skeptical sideways look with his arms folded, a stern captain's stare, a quiet proud smile. Right panel: two extra outfits, a mustard-yellow and black zip track jacket over a plain black tee with black joggers and black slides for warm-ups; and a plain oversized black tee with gray sweatpants and the knee sleeves pushed down for after the game.
```

### @Zay (Isaiah "Zay" Holloway)

- **Episodes:** 31, 34 (40 optional).
- **Purpose:** the Late Fees' Local, age **20** (the approved profile in `bible/characters-season-v2.md` §3; his jersey number is 11). A hungry young streetball guard from Gardena who scores the Next Bucket winner when Dre gives him the ball. *(An earlier version of this file also had an 11-year-old sheet, from a bible typo that put his jersey number in the age column. That typo is fixed and the 11-year-old sheet is removed.)*

```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: Isaiah "Zay" Holloway, 20-year-old Black man from Gardena, California, a hungry young streetball guard on a professional summer crew, 6'2", wiry and long-limbed with a lean, springy slasher's build, deep-brown skin, a narrow youthful face with high cheekbones, bright restless dark eyes, a thin mustache, short black twists, a thin plain silver chain. Top row: full-body front view, three-quarter view, side profile, back view, wearing a mustard-yellow sleeveless basketball jersey with black collar and armhole trim and a large black number 11 on the front and back printed with a slightly uneven distressed rubber-stamp texture, black basketball shorts with a mustard side stripe, and plain black basketball shoes with no logos. Bottom row: four close-up headshots showing a cocky grin, wide-eyed disbelief with his mouth open, a nervous swallow, a joyful shout with both fists up. Right panel: two extra outfits, a plain gray pullover hoodie with loose jeans and white sneakers; and a plain oversized white tee with black basketball shorts for an outdoor neighborhood court.
```

### @Smoke (Rondell "Smoke" Pryor)

- **Episodes:** 34 (31 voice only).
- **Purpose:** First Pew's star iso scorer and the league's loudest mouth, Dre's matchup in the final, whose failed "Net" call ties the game and whose pocket Dre picks on Next Bucket.

```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: Rondell "Smoke" Pryor, 34-year-old light-skinned Black man from Los Angeles, California, a flashy streetball scorer and former professional bench player, 6'6", lean and long with wiry shoulders and long arms, light-brown skin, a narrow face with sharp cheekbones, heavy-lidded smug hazel-brown eyes, a thin sharp goatee, short black waves under a plain white headband, a heavy gold curb-link chain worn outside his jersey, dense black-and-gray tattoo sleeves covering both arms from shoulder to wrist made of clouds, roses and abstract flowing patterns with no lettering, no numbers and no faces. Top row: full-body front view, three-quarter view, side profile, back view, wearing a white sleeveless basketball jersey with gold collar and armhole trim and a large gold number 1 with a thin black outline on the front and back, white basketball shorts with a gold side stripe, the white headband, and plain white high-top basketball shoes with no logos. Bottom row: four close-up headshots showing a loud open-mouthed taunt, pointing one finger straight up at the rim calling his shot, a smug sideways grin, stunned disbelief with his mouth half open. Right panel: two extra outfits, a white zip warm-up jacket with gold trim open over the jersey for warm-ups; and an oversized cream tee with black jeans, the gold chain and dark sunglasses pushed up on his head.
```

---

## 5. Wardrobe variants

Make each one as an edit of the existing sheet, so the face holds. A full fallback prompt follows each edit line.

### @Nia24Manila

- **Episodes:** 27 Sc 2, 28.
- **Purpose:** Nia as the Makati Comets' import in Manila: white #3 with orange trim (the "uniform we've never seen" in Ep 27), in her signature shoe so Tala's "Nice shoes. Sayang." has a shoe to tap.
- **Base sheet:** @Nia24.

**One-line edit:**
```
Edit this character sheet without regenerating it: keep her face, skin, long knotless braids in a high ponytail, build and every pose exactly as they are; in the four top-row turnarounds replace the teal and black uniform with a white sleeveless basketball jersey with orange collar and armhole trim and a large orange number 3 with a thin black outline on the front and back, white basketball shorts with an orange side stripe, and low-cut basketball shoes with a teal knit upper, black heel counter, black laces, white midsole and black outsole, no logos and no text anywhere; replace the right panel with a single white zip warm-up jacket with orange trim worn open over that jersey.
```

**Full fallback prompt:**
```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: Nia Brooks, 24-year-old Black woman from Compton, California, professional point guard playing a winter season abroad, 5'9", lean, long-limbed athletic feminine build with defined shoulders and strong legs, warm medium-brown skin, high cheekbones, sharp confident eyes, hair in long knotless braids often pulled into a high ponytail. Top row: full-body front view, three-quarter view, side profile, back view, wearing a white sleeveless basketball jersey with orange collar and armhole trim and a large orange number 3 with a thin black outline on the front and back, white basketball shorts with an orange side stripe, and low-cut basketball shoes with a teal knit upper, black heel counter, black laces, white midsole and black outsole, no logos. Bottom row: four close-up headshots showing a confident smirk, fierce game face, hurt and quiet, genuine laugh. Right panel: a white zip warm-up jacket with orange trim worn open over the same jersey, and a close-up of the teal and black shoes from the side.
```

> Flag: the built @Nia24 prompt in `reference/character-sheets.md` describes her build by naming a real athlete. That breaks the house rule, so the fallback above replaces it with a physical description. Use the edit route first so her filmed build holds.

### @Dre25GotNext

- **Episodes:** 31–34 (the paper-number tee is Ep 31 Sc 2, before Book tosses him the jersey).
- **Purpose:** Dre in the Late Fees' mustard and black #17 with plain black unbranded shoes, plus the Open Run look: a paper number 17 pinned to a plain tee.
- **Base sheet:** @Dre25.

**One-line edit:**
```
Edit this character sheet without regenerating it: keep his face, low-cut fade and line-up, full beard, diamond stud in the left ear, build and every pose exactly as they are; in the four top-row turnarounds replace the navy and silver uniform with a mustard-yellow sleeveless basketball jersey with black collar and armhole trim and a large black number 17 on the front and back printed with a slightly uneven distressed rubber-stamp texture, black basketball shorts with a mustard side stripe, his thin gold chain tucked inside the jersey, and plain black low-top basketball shoes with black laces and black soles, no logos; replace the right panel with a plain heather gray crewneck tee with a white paper race-style bib showing a hand-drawn black number 17 pinned to the chest with four safety pins, plain black basketball shorts and the same plain black shoes.
```

**Full fallback prompt:**
```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: Andre "Dre" Coleman, 25-year-old Black man from Gardena, California, professional shooting guard playing a summer street league, 6'5", long athletic build with broad shoulders, deep brown skin, short low-cut fade with a sharp line-up, neatly trimmed full beard, warm dark eyes, small diamond stud in the left ear, a thin gold chain. Top row: full-body front view, three-quarter view, side profile, back view, wearing a mustard-yellow sleeveless basketball jersey with black collar and armhole trim and a large black number 17 on the front and back printed with a slightly uneven distressed rubber-stamp texture, black basketball shorts with a mustard side stripe, the thin gold chain tucked inside the jersey, and plain black low-top basketball shoes with black laces and black soles, no logos. Bottom row: four close-up headshots showing a focused defensive stare, a guilty look away, an honest vulnerable expression, a quiet relieved smile. Right panel: a plain heather gray crewneck tee with a white paper bib showing a hand-drawn black number 17 pinned to the chest with four safety pins, plain black basketball shorts and the same plain black shoes.
```

> Note: #17 is Got Next only; Dre goes back to #7 with the High Rollers (@Dre25). The paper bib is the one place a number is hand-drawn; keep it to the two digits.

### @Dre25Courtside

- **Episodes:** 37.
- **Purpose:** Dre's public moment: courtside, row one, in Nia's teal #3 Vipers jersey over a black tee and her signature shoe, so the shoe war ends with him in her shoes.
- **Base sheet:** @Dre25.

**One-line edit:**
```
Edit this character sheet without regenerating it: keep his face, low-cut fade and line-up, full beard, diamond stud in the left ear, thin gold chain, build and every pose exactly as they are; in the four top-row turnarounds replace the navy and silver uniform with a teal and black sleeveless basketball jersey with a large number 3 on the front and back, worn loose over a plain black crewneck t-shirt, slim black jeans, and low-cut basketball shoes with a teal knit upper, black heel counter, black laces, white midsole and black outsole, with no name on the jersey, no logos and no text anywhere; replace the right panel with the same outfit seated in a padded courtside chair, leaning forward with his forearms on his knees.
```

**Full fallback prompt:**
```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: Andre "Dre" Coleman, 25-year-old Black man from Gardena, California, professional shooting guard sitting courtside as a fan, 6'5", long athletic build with broad shoulders, deep brown skin, short low-cut fade with a sharp line-up, neatly trimmed full beard, warm dark eyes, small diamond stud in the left ear, a thin gold chain. Top row: full-body front view, three-quarter view, side profile, back view, wearing a teal and black sleeveless basketball jersey with a large number 3 on the front and back and no name, worn loose over a plain black crewneck t-shirt, slim black jeans, and low-cut basketball shoes with a teal knit upper, black heel counter, black laces, white midsole and black outsole, no logos. Bottom row: four close-up headshots showing a calm, certain look straight ahead, an honest vulnerable expression, tapping two fingers to his chest, a small hopeful smile. Right panel: the same outfit seated in a padded courtside chair, leaning forward with his forearms on his knees, and a close-up of his hands lacing the teal and black shoe.
```

> Note: Walt calls it "a BROOKS jersey" in Ep 37. The jersey back shows only the number 3, because the sheet can't carry readable text; Walt's line does the work. The jersey must be the same teal and black as Nia's @Nia24 uniform.

### @Dre25NYHoodie

- **Episodes:** 24, 25.
- **Purpose:** Dre in his own brand's navy hoodie at Nia's rival-brand launch in New York: the hoodie Victor warns him about and the brand collects on in Ep 27.
- **Base sheet:** @Dre25.

**One-line edit:**
```
Edit this character sheet without regenerating it: keep his face, low-cut fade and line-up, full beard, diamond stud in the left ear, thin gold chain, build and every pose exactly as they are; in the four top-row turnarounds replace the navy and silver uniform with a heavyweight navy pullover hoodie, hood down, with one large tonal silver-gray embroidered abstract mark centered on the chest shaped like an angular open-diamond outline in thick raised stitching, no letters and no numbers, plus black jeans and plain dark shoes with white soles and no logos; replace the right panel with the same hoodie with the hood up, and a close-up of the embroidered chest mark.
```

**Full fallback prompt:**
```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: Andre "Dre" Coleman, 25-year-old Black man from Gardena, California, professional shooting guard, 6'5", long athletic build with broad shoulders, deep brown skin, short low-cut fade with a sharp line-up, neatly trimmed full beard, warm dark eyes, small diamond stud in the left ear, a thin gold chain. Top row: full-body front view, three-quarter view, side profile, back view, wearing a heavyweight navy pullover hoodie with the hood down and one large tonal silver-gray embroidered abstract mark centered on the chest, shaped like an angular open-diamond outline in thick raised stitching with no letters or numbers, black jeans and plain dark shoes with white soles, no logos. Bottom row: four close-up headshots showing a stubborn set jaw, squinting into bright camera flashes, an honest vulnerable expression, a guilty look away. Right panel: the same hoodie with the hood up, and a close-up of the embroidered chest mark.
```

### @CoachRay: church suit and hospital gown

- **Episodes:** 23 (hospital gown), 36 (church suit).
- **Result: no new image needed.** The built @CoachRay sheet's right panel already shows both: "a hospital gown, and a church suit in dark brown" (`reference/character-sheets.md`; `bible/tags.md` lists both alts). Use @CoachRay and name the outfit in the Seedance text, for example "@CoachRay in his dark brown church suit" (Ep 36) or "@CoachRay in a hospital gown" (Ep 23). If the generated sheet's alt panels came out too small to hold in Seedance, check the built image before Ep 23 is generated; only then make a variant.

---

---

# Part 3: Act 3–4 locations (GPT Image)

Source: `reference/new-assets/locations-season-v2.md`, which also has real-world grounding and Seedance blocking notes for each set. The five Manila sets are flagged there for the Filipino consultant.

## 6. Locations

### @PlaneCabin (Episode 23)
Story purpose: the trap. The door has just closed and she is sealed in, going the wrong way while her father lies on the court. The space should feel tight, bright and ordinary, so the phone call is the only thing in it that matters.
Real-world grounding: the forward cabin of a narrow-body commercial jet during boarding, with the main cabin door still visible.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. The forward cabin of a commercial passenger jet in the early morning, just after boarding, seen tight down one row from the aisle. Two charcoal leather seats in the foreground with a fold-down armrest, a seatbelt lying open across one seat cushion, a small overhead reading light switched on. Beside the row, the heavy curved main cabin door, closed and locked, its silver handle lowered, a small round porthole in it showing pale blue dawn. An oval window beside the seats with the shade half up, flat pale morning light and the edge of a gray wing outside. Overhead bins closed, soft cool-white cabin LED strips along the ceiling, beige plastic wall panels. Bright, sealed, airless, quietly claustrophobic mood. Shot on 35mm, soft film grain. No people, no readable text, no logos, no airline livery.
```
Variants: for the tighter insert, add: "Same row framed from the window seat looking out to the aisle, the closed cabin door filling the upper third of the frame."
Blocking notes for Seedance: Nia half-standing out of the aisle seat, phone at her ear, the closed door over her shoulder in the upper frame; then she sits, and we push in on her in the seat. Hero angle: from the window seat across her toward the door, so the door is always behind her. Keep it to one row; never a wide of the cabin.

### @NYCarService (Episode 24, Scene 1)
Story purpose: the last private second before the flashes. A quiet, dark box where Victor's voicemail plays and Dre decides not to take the hoodie off.
Real-world grounding: the rear seat of an anonymous black livery sedan or SUV of the kind hired for events in Manhattan; deliberately no taxi or app-company markings.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. The rear seat of a generic black car-service sedan pulled up at a Manhattan curb at night, seen from inside across the back seat toward the street-side door. Black leather bench seat with soft stitching, an empty seat beside the camera, a closed partition gap to the front showing only a dim dashboard glow. The rear side window is dark-tinted; outside, out of focus, the glow of a building entrance, warm wall lights and harsh white camera-flash bursts frozen as bright blooms on the glass. Rain-damp street reflections, cool steel-blue light from outside on the leather, one warm courtesy light above the door. Hushed, tense, the calm before a crowd. Shot on 35mm, soft film grain. No people, no readable text, no logos, no taxi livery, no street or airport signage, no visible license plates.
```
Variants: for the hook, add: "A phone lying face up on the leather seat, screen softly lit with a plain neutral-cool white glow and no readable text." For the step-out, add: "The rear door open, the curb and a wall of white camera flashes filling the doorway, the flashes falling across the empty seat."
Blocking notes for Seedance: Dre on the far seat by the door, phone face up on the seat between him and camera (the voicemail is sound). Hero angle: from the near seat, his face against the tinted glass with the flashes blooming behind him. The flashes are light on Dre, never a visible crowd.

### @ShoeLaunchNY (Episodes 24, 25)
Story purpose: Nia's arrival as a brand. A cool, expensive room built around her shoe, where Dre in the wrong hoodie becomes the one thing everybody sees.
Real-world grounding: a high-ceilinged converted industrial event space in lower Manhattan dressed for a sneaker launch: concrete, steel columns, a product riser and video walls.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. A sneaker launch event in a converted industrial loft in New York at night, before the doors open. Polished gray concrete floor, tall cast-iron columns painted white, exposed brick at the back under a high ceiling of black steel trusses. A low white riser in the center with a glowing white plinth holding a single basketball high-top shoe with a teal knit upper, black heel counter, black laces and a white midsole, no logo, lit from above by a tight spotlight. Behind the riser, two tall vertical video walls showing soft abstract teal and white motion. Clusters of high cocktail tables with white cloths, a step-and-repeat wall in plain matte white with no marks, a long bar along one side with glassware catching the light, tall arched windows showing city lights. Cool steel-and-glass event lighting, crisp white key light on the shoe, everything else a step darker. Clean, polished, expensive, a little cold. Shot on 35mm, soft film grain. No people, no readable text, no logos.
```
Variants:
- Service corridor (Ep 25, Scene 1), use instead: "The narrow back-of-house service corridor behind the same launch space: painted cinderblock walls in off-white, a gray epoxy floor, stacked black equipment cases and rolling garment racks with plastic-covered clothes, a fire door at the far end, one caged bulkhead light and the cool spill of event light under the door at the near end; muffled, private, cramped." (Keep the safety line.)
- Emptying launch floor (Ep 25, Scene 2), add: "The same loft late at night after the party: the video walls dimmed to a slow gray loop, half the cocktail tables cleared, abandoned glasses and crumpled napkins on the others, the spotlight still on the shoe on its plinth, the arched windows and the street door at the far end open to the dark street."
Blocking notes for Seedance: Scene 2 of Ep 24: Nia on the riser beside the plinth, Julian at her shoulder; Dre enters from the far end and crosses the floor toward camera, so heads turn in the foreground. Hero angle: low from behind the cocktail tables, the riser and video walls stacked above Nia in the upper frame. Corridor: a two-shot down its length, Julian appearing in the far doorway. Emptying floor: Nia in the foreground near the plinth, Dre small at the street door behind her.

### @HospitalRoom (Episode 23, Scene 2)
Story purpose: the night everything turns. A sterile room with one warm light where Ray, flat on his back, gives the order that starts Act 3: "Go get her."
Real-world grounding: a private room on a cardiac step-down ward at a public hospital in South Los Angeles, at night.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. A small private hospital room at night. A hospital bed with raised rails and white sheets, a pale knitted blanket folded at the foot, the pillow dented. A heart monitor on an arm beside the bed with soft green traces and no readable numbers, an IV pole with a clear bag, a beige vinyl visitor's chair pulled close to the bedside. Pale green-gray walls, a privacy curtain on a ceiling track half drawn, a window with closed blinds and the dim orange glow of a parking lot between the slats. The overhead lights are off; the only warm light is a small bedside lamp on a rolling table, next to a plastic water cup with a bent straw and a whistle on a lanyard. Sterile, desaturated, quiet, with one warm pool of light. Shot on 35mm, soft film grain. No people, no readable text, no logos.
```
Variants: for the cutaways, add: "Close on the bed's blanket in the lamplight, the whistle on its lanyard lying on the blanket."
Blocking notes for Seedance: Ray in the bed (@CoachRay hospital-gown alt), Dre in the visitor's chair on the lamp side holding the phone up toward Ray. The phone ends face up on the blanket in the lamp pool. Hero angle: low from the foot of the bed, Ray's face and Dre's profile in the upper half, the monitor glow on the edge of the frame. The lamp is the key on both faces; the room stays green-gray around them.

### @HRCoachOffice (Episode 26, Scene 1)
Story purpose: the demotion. A clean, glass-walled room inside the facility Dre owned last season, where a pinnie in the second unit's color lands in his hands.
Real-world grounding: a head coach's office off the practice courts in a modern NBA training facility; a dressing of the shared @PracticeFacility.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. A head coach's office inside a sleek professional basketball practice facility in Las Vegas, at nine in the morning. A glass wall on one side looks straight down onto the polished hardwood practice court below, glass backboards and black and silver walls with navy accent lighting. Inside: a dark walnut desk with a closed laptop and a single coffee cup, two low black leather chairs facing it, a large whiteboard covered in hand-drawn basketball play diagrams of circles, X's and arrows with no words. A rack on the wall with folded practice pinnies in navy and in plain gray. A wide window behind the desk with flat bright desert daylight and pale mountains. Clean, neutral-cool light, orderly, unsentimental. Shot on 35mm, soft film grain. No people, no readable text, no names, no logos.
```
Variants: none needed; for a night or empty version, use @PracticeFacility.
Blocking notes for Seedance: Serrano behind the desk, Dre in front of it, standing. The pinnie travels across the desk to Dre's chest. Hero angle: from behind Serrano's shoulder, Dre framed against the glass wall with the practice court below him (the place he used to own). The gray pinnie should be the only gray in the frame.

### @HighRollersBench (Episode 26; also usable for Ep 34's capped-marker insert if needed)
Story purpose: the end of the bench. The same arena Dre starred in, seen from the seat nobody wants: navy and silver gone dull.
Real-world grounding: the home team's bench in an NBA arena on opening night, before tip; a navy-and-silver dressing of the built @Arena.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. The home team bench of a professional basketball arena in Las Vegas on opening night, seen low from the far end of the bench. A long row of navy padded chairs with silver piping, folded navy warm-up towels draped on a few seats, water bottles in a silver carrier, a stack of paper cups. The last chair in the foreground is empty and slightly turned away. Beyond the bench, the polished hardwood court with navy and silver paint, a scorer's table with an LED front glowing navy, the stands rising into darkness with phone lights and arena haze. Overhead light is bright on the court and falls off at the bench, so the end of the bench sits in shadow. Muted, underexposed, cold. Shot on cinema camera, slight haze in the lights. No people, no recognizable faces, no readable text, no logos. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
```
Variants: for the night after the game, add: "The arena empty and half-lit after the game, the bench chairs pushed askew, towels on the floor."
Blocking notes for Seedance: Dre in the last chair, elbows on knees; Serrano standing at the other end near the scorer's table. Hero angle: from just past the end of the bench, Dre in the lower foreground, the bright court above him. For Ep 26 Scene 2 itself, use @CourtlineBooth, whose frame already holds the bench behind the booth.

### @CourtlineBooth (Episodes 26, 39)
Story purpose: the booth's two on-camera appearances, both at the edge of the floor. In Ep 26 the booth and Dre's bench share one frame; in Ep 39 it's the silent seconds before "Walter. Call it."
Real-world grounding: a TV broadcast table at courtside, set into the scorer's table in an NBA or WNBA arena, with monitors, headsets and a run of cable.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. A television broadcast table at courtside in a professional basketball arena on game night, built into the end of the scorer's table. A long black-skirted table with two padded chairs, two broadcast headsets with boom microphones resting on the table, two small angled monitors glowing with soft blurred game footage, a closed black notebook, a pen, a water bottle and a coiled cable run. A strip of gaffer tape on the table beside the left monitor, where something small could be taped. Directly behind the table, the end of a team bench with empty padded chairs, then the polished hardwood floor and the stands rising into dark haze with points of phone light. Bright arena top light on the floor, the table lit by the monitors and one small warm practical lamp. Focused, intimate, the calm center of a loud building. Shot on cinema camera, slight haze in the lights. No people, no recognizable faces, no readable text, no logos. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
```
Variants:
- Ep 26 (NBA opening night), add: "Navy and silver arena dressing: navy LED fascia on the scorer's table, navy padded bench chairs with silver piping behind the booth."
- Ep 39 (Finals Game 7, the end), add: "Teal and black arena dressing with warm gold light, gold confetti falling on the floor beyond the table and settling on the monitors."
Blocking notes for Seedance: Walt in the left chair (the gaffer-tape strip is where Martha's small framed photo goes as a prop), Ren in the right chair with the black notebook. Ep 26: Dre at the end of the bench behind them, soft but readable; Serrano standing further down. Ep 39: tight two-shot across the table, then Ren steps off the table's end straight onto the floor (five steps, one walking shot). Hero angle: low and slightly behind the table, so the booth is foreground and the floor is the middle layer.

### @ManilaLockerRoom (Episode 27, Scene 2)
Story purpose: Nia far from home, in a uniform we've never seen, listening to people on another continent say Dre is finished. The room is neat and bright; she is alone in it.
Real-world grounding: the visiting-import side of a women's club locker room in a large Metro Manila arena, freshly painted, tidy, functional.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. A women's professional basketball locker room in a large arena in Metro Manila, late afternoon before an evening final. Open lockers painted bright white with orange trim, a white jersey with orange trim and the number 3 hanging in one locker, a pair of basketball shoes with teal knit uppers, black heels and white midsoles on the floor beneath it, a rolled orange towel on the shelf. A long padded orange bench in the center, a phone lying face up on it with a dark screen. Glossy white tiled floor, a ceiling fan turning slowly, a wall-mounted air-conditioning unit, a whiteboard with hand-drawn play diagrams and no words. A frosted high window lets in warm late-afternoon light alongside clean overhead fluorescent light. Clean, focused, far from home. Shot on 35mm, soft film grain. No people, no names, no readable text, no logos.
```
Variants: for the cliffhanger beat, add: "The locker room door ajar, a bright gold glow and the shadowed movement of a corridor beyond, as if a crowd is very close."
Blocking notes for Seedance: Nia on the bench beside her phone, the #3 locker behind her. Hero angle: low across the bench, her face in the foreground, the white and orange locker in the upper frame. The ajar door is the exit point for the "TA-LA!" chant. The Courtline inserts are separate (hands only, @TVStudio).

### @ManilaTunnel (Episode 28, Scene 1)
Story purpose: the threshold of Tala's building. A narrow dark space with a roar at the end, where the hometown star taps Nia's shoe: "Sayang."
Real-world grounding: the players' tunnel of a large Metro Manila arena, concrete and painted steel; a dressing of the built @ArenaTunnel, warmer and louder.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. The players' tunnel of a large basketball arena in Metro Manila on the night of a championship final, looking out toward the court. Painted concrete walls, gray rubber matting on the floor, padded panels in white and orange on one side and royal blue and gold on the other, a few red and pink heart-shaped balloons tied to a railing near the mouth. The far end opens onto a blazing wall of warm gold arena light with a blurred, dense crowd rising in tiers, scattered handmade banners as soft blocks of color, haze hanging in the beams. Dim warm bulkhead lights along the ceiling, deep shadows along the walls where two players could stand side by side. Electric, close, about to erupt. Shot on 35mm, soft film grain. No people, no recognizable faces, no readable text, no logos.
```
Variants: for the ground-level insert, add: "Close and low on the rubber matting at the tunnel mouth, the gold light flaring across the floor."
Blocking notes for Seedance: Nia (white #3) and Tala (royal blue #8) side by side, waiting to walk out, Tala on the blue-and-gold wall, Nia on the white-and-orange. The toe-tap is a low insert on the matting. Hero angle: from behind and below the two of them, the gold mouth of the tunnel filling the upper frame. Drums are sound.

### @ManilaArena (Episode 28, Scene 2)
Story purpose: a sold-out women's final, louder than anything in Vegas. Tala's home, and the night she picks Nia's pocket.
Real-world grounding: a 15,000-seat Metro Manila arena bowl on a doubleheader night, lit gold; invented, not any real venue.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. A packed 15,000-seat basketball arena in Metro Manila on championship night, seen low from the baseline. A polished light hardwood court with neutral paint and a plain center circle, glass backboards with orange padding, a scoreboard cube hanging high overhead glowing warm with no readable numbers. The stands rise steeply in tiers into a warm gold glow, the crowd blurred into soft bokeh: royal blue and gold shirts on one side, white and orange on the other, handheld cut-out shapes and handmade banners as soft blocks of color, a brass and drum section as glints of metal high in the upper deck. Warm gold top light with haze in the beams, bright on the floor. Joyful, deafening, proud. Shot on cinema camera, shallow depth of field, slight haze in the lights. No recognizable faces, no readable text, no logos. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
```
Variants: for the handshake (cliffhanger), add: "The same floor at the final buzzer, blue and gold streamers drifting down through the gold light."
Blocking notes for Seedance: shoot tight and low, two players filling the frame; the crowd stays bokeh and audio, never rendered as people. Each possession is its own 6–8 s beat with a cut between them. Hero angle: low at the baseline looking up the floor, the rim and backboard in the upper frame. The handshake at center court, both faces filling the frame.

### @BarangayCourt (Episode 29, Scene 1)
Story purpose: Tala's court, Tala's people. "My court. No refs." Pride and warmth, a whole street watching, and the light that comes back from every side when the power goes.
Real-world grounding: a covered barangay court in Malabon, Metro Manila: steel roof on painted columns, open sides, wrapped by homes, the heart of the neighborhood at night.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. A covered neighborhood basketball court in Malabon, Metro Manila, at night in the dry season. A high corrugated steel roof on painted columns in blue and white, open on all sides, a smooth concrete floor with faded painted lines, a glass backboard on a steel frame with the words BRGY. LIGAYANG DAGAT hand-painted cleanly across the frame above the glass, a steel rim with a white nylon net. Two sodium lights hang under the roof and pour warm orange-gold light onto the court. A faint pale old waterline runs across the painted columns at knee height and across the floor about twelve feet from the basket, painted over but still visible. Rows of white plastic monobloc chairs along one sideline, a videoke machine under a small canvas tent, colorful tarpaulins strung on the fence in plain colors with no writing, a few parked tricycles at the edge in shadow. Two- and three-story homes wrap the court with warm lit windows and laundry on lines, a small corner store with a wire-mesh window glowing at one side. Warm, proud, lived-in, joyful. Shot on 35mm, soft film grain. No people, no readable text other than BRGY. LIGAYANG DAGAT, no logos, no politicians' faces, no visible license plates. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
```
Variants:
- Brownout (Ep 29), add: "Same court in a sudden power outage: the sodium lights dead, the homes dark, a thin wisp of smoke from the transformer on the utility pole at the court's edge, and the court relit from every side by dozens of small white phone-flashlight points held at chest height in the darkness and one warm tricycle headlight raking low across the floor from the sideline; the painted backboard name still catches the light."
- Opening plate insert, add: "Close on one white monobloc chair at the sideline under the sodium light, a plate of orange-sauced noodles with egg and shrimp resting on the seat."
Blocking notes for Seedance: Lola Ising in a monobloc chair at the sideline (the plate hook comes into frame from her chair). The 1-on-1 is first to 11 at the painted-name basket. The waterline on the floor is Tala's spot for the floater. Hero angle: low from the free-throw line looking up at the backboard, the painted name and the roof girders stacked in the upper frame, the street and lit windows behind. Brownout: one 5 s shot, front-row phones in focus and the rest as points of light; the tricycle headlight from frame left is the key. The crowd is added in Seedance; keep it a street, not a stadium.

### @SariSari (Episode 29, Scene 2)
Story purpose: the quiet after the game. Fishballs, a shared bottle of soda, one bare bulb: where Tala tells Nia "Walang iwanan" and Nia says "Cancel Tokyo."
Real-world grounding: a family-run sari-sari store on the edge of a Malabon barangay court, with a wooden bench out front.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. The front of a small neighborhood sari-sari store beside a covered basketball court in Malabon, Metro Manila, late at night. A painted wooden storefront with a wire-mesh service window, strips of small snack packets and sachets hanging in rows inside the window in bright plain colors with no brands or printing, glass jars of sweets on the sill, a small cooler. A worn wooden bench against the wall under the window, a single bare bulb hanging above it on a cord, casting a warm circle on the bench and the concrete. A potted plant, a hand-written price board turned away, the edge of the court's blue and white columns and the dark court beyond. Two bamboo skewers in a paper cup and one glass soda bottle with two straws on the bench, no label. Intimate, warm, unhurried. Shot on 35mm, soft film grain. No people, no readable text, no brands, no logos. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
```
Variants: for the end, add: "The same bench with only one paper cup left on it, the bulb swaying slightly, the street dark and quiet."
Blocking notes for Seedance: Tala and Nia side by side on the bench, Tala nearer the court; then Tala leaves frame toward the court and Nia stays under the bulb with the phone. The key comes out of her jacket in the bulb's circle. Hero angle: low and frontal from just in front of the bench, the mesh window and hanging packets above their heads. Two-shot, then a single.

### @RowleyParkDawn (Episode 30, Scene 2)
Story purpose: the grind. Full dark at 5:58 a.m. in February, one floodlight, Dre early for once and Nia teaching him to be invisible. The blue hour comes up behind them as he gets up.
Real-world grounding: the same Gardena public court as @RowleyPark, before sunrise in winter; a time-of-day variant, not a new build.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. An outdoor public basketball court at a neighborhood park in Gardena, California, before dawn in February, full dark. Cracked green and red painted court surface, faded white lines, the shiny new steel rims with chain nets, a tall chain-link fence around the court. A single tall floodlight on a pole beside the rec center casts a hard warm pool on one half of the court; a faint cold mist hangs in the beam and the asphalt is damp with dew. A weathered green metal bench at the edge of the light, a ball rack with no balls on it. Behind the court, the one-story tan stucco rec center with its flat roof, parapet, rusty AC unit and metal ladder in silhouette, palm trees black against a starless deep navy sky, a few distant orange streetlights. Cold, silent, stubborn. Shot on 35mm film, soft film grain. No people, no text, no logos. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
```
Variants: for the end of the scene, add: "Blue hour: the sky behind the rec center and palms now a deep cobalt brightening to pale blue at the roofline, the floodlight still on but weaker against the sky, the dew catching the first cool light."
Blocking notes for Seedance: all the work happens inside the floodlight pool, on the half court nearest the rec center. Ray on the bench at the pool's edge with his whistle. Hero angle: low from the dark half looking into the light, players in the pool, the rim and floodlight above them, the rec-center roofline behind (the Ep 1 roof). Same lamp direction as Ep 2 Sc 2.

### @GotNextUnderpass (Episode 31, Scene 2)
Story purpose: rock bottom as an entrance. A former max player in a paper number, waiting in line at a fence under a freeway, and a captain who takes him anyway.
Real-world grounding: a temporary 3-on-3 court built on the asphalt under a concrete freeway overpass in South LA, set up for one weekend.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. A temporary outdoor 3-on-3 basketball court built under a massive concrete freeway overpass in South Los Angeles, late afternoon in July. The underside of the freeway deck overhead with heavy concrete girders, thick round pillars painted with clean bright abstract murals of shapes and color blocks with no words. A half court painted fresh on the asphalt with a large abstract center mural, a steel rim with orange padding and a chain net, a neon-orange shot-clock box on a pole at the top of the key, dark. A chain-link cage encloses the court on all four sides, scaffold bleachers rising behind it, festoon string lights looped from pillar to pillar, two tall portable light towers not yet switched on. Beyond the shadow of the overpass, hard golden July sun blazes on the street and palm trees, so the court sits in deep cool shade with a bright golden edge. A stack of plain white paper numbers and safety pins on a folding table by the gate. Gritty, hot, waiting. Shot on 35mm, soft film grain. No people, no readable text, no logos. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
```
Variants: for night (the opener), add: "Same court at night with the four light towers blazing hard white and low, long shadows across the mural, the festoon lights glowing warm over the bleachers and the shot-clock box lit neon orange."
Blocking notes for Seedance: the line at the fence runs along the near side of the cage, so the camera can press against the links for a soft chain-link foreground. Book and Dre at the fence, Zay behind them; Smoke's taunt is off camera from across the court. Hero angle: through the fence from outside, the overpass deck in the upper frame for weight. The paper-numbers table is the Ep 31 "17" prop spot.

### @CourtlineScaffold (Episodes 31–34, background only)
Story purpose: the booth heard but not seen. A tower that tells the audience Walt and Ren are up there without putting their faces on screen.
Real-world grounding: a broadcast platform of rented aluminum scaffold behind a fence at an outdoor event, like a tower at a street race or festival.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. A broadcast booth on top of a tall aluminum scaffold tower standing just behind the chain-link fence at half court of an outdoor 3-on-3 basketball court at night. At the top, a small plywood platform with a guard rail, two empty folding director's chairs in black canvas, two headsets resting on a small folding table, a work light clamped to the rail throwing a hard white cone, festoon string lights strung behind the chairs. Below, the scaffold's cross-braces and a ladder, the chain-link fence in the foreground and the edge of the court's hand-painted surface, a portable light tower glowing beyond. Sky dark, warm haze from the court lights. Watchful, elevated, part of the noise. Shot on 35mm, soft film grain. No people, no readable text, no logos. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
```
Variants: for the Top Deck (Ep 34), add: "The tower on an open parking-garage roof, the distant glow of the Las Vegas Strip behind it and a wind sock on a pole beside it."
Blocking notes for Seedance: background only in Eps 31–34; the chairs stay empty or the figures are tiny silhouettes against the work light. If Will ever wants it on camera, frame it low through the fence (fence in the foreground) and use Walt's navy windbreaker and Ren's black bomber alts.

### @GotNextContainer (Episodes 32 Scene 1, 33)
Story purpose: a steel box for the act's peak. Victor slides the deal across a folding table; a week later the pen strikes the clause. Then, at the LA semifinal, Dre alone with five letters.
Real-world grounding: a 40-foot shipping container converted into a temporary locker room at an outdoor sports event: folding chairs, ice baths, a fan, a whiteboard.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. The inside of a shipping container converted into a locker room at an outdoor basketball event at night, seen from the open doors looking in. Corrugated steel walls painted flat black with dents and rust at the seams, a plywood floor. A small folding table in the center with two folding chairs facing each other across it. Along the walls, more folding chairs with mustard yellow towels draped over them, two round galvanized ice tubs full of ice and water, a box fan on a milk crate, a whiteboard on an easel with hand-drawn play diagrams and no words. One caged work light clipped to the ceiling throws hard white light down on the table; the far end falls into shadow. Through the open doors behind the camera, the glow of light towers and festoon lights bleeds in warm. Close, sweaty, airless, a room for a deal. Shot on 35mm, soft film grain. No people, no readable text, no logos.
```
Variants: for Ep 33 Scene 2 (the LA stop, after the semifinal win), add: "The same container with the doors shut, the table pushed to the wall, the chairs scattered, empty water bottles on the floor, one folding chair alone under the work light; a faint red and white glow through the seam of the doors."
Blocking notes for Seedance: Victor and Dre at the folding table facing each other, the contract and pen between them; the camera low at the table's end, work light above. For the strike-through, a top-down insert on the table. Victor's exit is through the open doors into the warm glow. Ep 33 Sc 2: Dre on the lone chair, phone face up on his knee, the celebration as noise through the steel. Keep it one container: never a cut to the court outside.

### @TeamBus (Episode 32, Scene 2)
Story purpose: joy that turns to ice. Tasha DJ-ing after a road win, the team loose and loud, and one phone that lights up with the act's peak.
Real-world grounding: the interior of a chartered luxury motor coach used by a WNBA team on a short road trip, at night on the highway.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. The interior of a chartered luxury coach bus at night on a highway, seen from the middle of the aisle looking toward the back. Black leather reclining seats with teal headrest covers, small round reading lights glowing warm above a few rows, a portable speaker on a seat-back tray, sneakers and gym bags in the aisle, a teal and black team backpack on a seat, a folded black hoodie on an armrest. Thin blue LED strips along the floor and luggage racks. The windows are black with streaks of passing highway lights and distant orange streetlights. Loose, warm, celebratory, a little cramped. Shot on 35mm, soft film grain. No people, no readable text, no logos.
```
Variants: for the end, add: "The reading lights off except one, the cabin dim and quiet, a phone screen-glow sized pool of cool white light on an empty window seat."
Blocking notes for Seedance: Nia in a window seat about halfway back, face to the glass; Tasha in the aisle with the speaker. Hero angle: from the seat in front of Nia looking back over the headrest, her face in the lower half, the party behind her soft. The push notification is FCPX; her face takes the phone's cool white.

### @GotNextTopDeck (Episode 34)
Story purpose: the final, on a roof. It echoes the Ep 5 garage where H-O-R-S-E started and the Ep 1 rooftop, so the place says this is where he comes back.
Real-world grounding: the open top level of a concrete parking structure just off the Las Vegas Strip, turned into a temporary 3-on-3 court for one night.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. A temporary 3-on-3 basketball court built on the open top deck of a concrete parking garage just off the Las Vegas Strip at night. A half court hand-painted over the concrete with a bold abstract center mural in sand and burnt orange, a few yellow parking lines still visible at the edges, a steel rim with orange padding and a chain net, a neon-orange shot-clock box on a pole at the top of the key. A tall chain-link cage on all four sides, scaffold bleachers behind it, four portable light towers throwing hard low white light and long shadows, festoon string lights strung over the bleachers. A low concrete parapet at the deck's edge, an orange wind sock on a pole snapping in the desert wind, a stairwell tower with a glowing door. On the horizon the casino towers of the Strip glow gold, pink and white under a deep navy sky. Electric, windswept, a homecoming. Shot on 35mm, soft film grain. No people, no readable text, no logos, no visible license plates.
```
Variants: for Last Call and Next Bucket, add: "The light towers dimmed and the court washed in amber, the shot-clock box glowing neon orange." For the cut-down, add: "Close on the chain net on the rim under the hard white light, the Strip soft behind it."
Blocking notes for Seedance: Scene 1 is at the fence: Nia, Tasha and Tala with their fingers through the chain link in the foreground, the court soft behind them, and the game in the background through the links. Scene 2 is one continuous possession framed through the fence. Hero angle: low on the outside of the fence, the rim and the Strip skyline stacked in the upper frame. Fans pressed against the fence are added in Seedance.

### @LAHotelRoom (Episode 35, Scene 1)
Story purpose: the phone on the bed. Nia turns it over, hears "Harapan," and leaves it behind. A road-trip room with Los Angeles, home, glittering in the window.
Real-world grounding: a business hotel room on a high floor in downtown LA, the room a WNBA team books for a Sunday road game; a dressing of @HotelRoom.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. A modern hotel room on a high floor in downtown Los Angeles at dusk. A king bed with a smooth white duvet, a phone lying face down in the middle of it, a teal and black team duffel bag open on the luggage rack, a pair of sneakers by the door, a set of car keys on the desk. Floor-to-ceiling windows show the Los Angeles basin spreading flat to the horizon, a grid of streetlights and freeway ribbons coming on in gold and red, low hills dark in the distance, the sky fading from orange to deep blue. One warm bedside lamp on, the rest of the room in soft shadow. Restless, still, a decision waiting. Shot on 35mm, soft film grain. No people, no text, no logos, no casino towers.
```
Variants: for the exit, add: "The same room with the door closing, the keys gone from the desk, the phone still face down on the duvet."
Blocking notes for Seedance: Nia on the edge of the bed beside the phone, the window behind her. Hero angle: from the foot of the bed, low, the phone in the foreground on the duvet, Nia above it, LA in the window. Tala is on speaker; keep the frame on Nia's face.

### @ArenaServiceCorridor (Episode 37, Scene 1)
Story purpose: the choice made out of sight. Dre lacing her shoe, pulling on her jersey, trading 224 for row one, and walking toward the light.
Real-world grounding: the back-of-house concrete corridor that loops under the seating bowl of an NBA or WNBA arena; a dressing of the built @ArenaTunnel.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. The back-of-house service corridor beneath a professional basketball arena in Las Vegas on a championship night. Painted cinderblock walls in charcoal gray with a teal stripe at waist height, a sealed gray concrete floor, cable trays and pipes along the ceiling, a padded black bench against one wall, an usher's podium with a small lamp and a handheld ticket scanner. The corridor runs long and narrow toward a bright opening at the far end, where the court's warm white and gold light blooms and blurred crowd lights glitter. Cool fluorescent tubes overhead, the near end in shadow. Quiet, private, a held breath before the noise. Shot on 35mm, soft film grain. No people, no readable text, no logos.
```
Variants: for the lacing insert, add: "Close and low on the padded bench, the floor in focus, the bright mouth of the corridor out of focus behind."
Blocking notes for Seedance: Dre on the bench lacing the shoe in the foreground, then standing; the usher at the podium midway. Dre walks away from camera toward the bright end. Hero angle: low from the near end, the long corridor and its light stacked in the upper frame.

### @FinalsArena (Episodes 36–39)
Story purpose: the biggest stage, with gold creeping in. Section 224, the courtside seat, the last timeout, the confetti.
Real-world grounding: the Vegas arena dressed for the WNBA Finals; the same building as @Arena, with Finals dressing.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. A packed professional basketball arena in Las Vegas on a championship finals night, seen from courtside row one. The polished hardwood court with a teal and black color scheme and a large gold-trimmed center circle, glass backboards, a scoreboard cube overhead glowing with no readable numbers, gold and teal bunting along the upper-deck fascia, a row of empty padded courtside chairs in the foreground. Bright arena lights with haze hanging in the beams, warm gold accent lighting along the scorer's table and the baseline. The stands rise into the dark with phone lights and teal shirts blurred into the background. Electric, enormous, golden. Shot on cinema camera, slight haze in the lights. No recognizable faces, no readable text, no logos. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
```
Variants:
- Seattle dressing (Ep 36 Scene 2, Game 3; also the @SeattleArena alias), add: "Same arena dressed for the visiting city: forest green and white court paint and bunting, forest green shirts in the blurred stands, cooler white light with no gold."
- Section 224 (Eps 31, 36), add: "Seen from high in an upper-deck section, two empty seats in the foreground row, the court small and bright far below."
- The Vipers bench (Ep 38), add: "Seen from behind the Vipers' bench, teal and black chairs, a dry-erase play board with blank court lines lying on a chair."
- Confetti and podium (Ep 39), add: "Gold and teal confetti falling through the light, a small black podium with steps at center court."
Blocking notes for Seedance: Ep 36 Sc 1 is high in 224, tight on two seats. Ep 37 Sc 2: Dre in a courtside chair, the phones rising behind him as practical light, the big-screen glow sweeping across faces. Ep 38: tight at the bench, then the continuous possession at the free-throw line extended. Ep 39: Nia alone in the confetti in the background; the podium's foot steps are the final two-shot. Hero angle: low from courtside, the rim and the light in the upper frame. No crowd rendering beyond glow and practicals.

### @RecCenterWall (Episode 40, Scene 1)
Story purpose: the Rec Center Rules in one image. A wall of NBA alumni who came back to give; Dre's frame was never there, and at the end of the row is Coach Ray, because Dre gave him the spot.
Real-world grounding: the main hallway of a modest city recreation center in Gardena, its walls lined with framed photos of local players who made it.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. The main hallway of an old one-story neighborhood recreation center in Gardena, California, at night, lights off. A long painted cinderblock wall in cream with a maroon stripe, lined with a single row of framed photographs of basketball players in black frames, each with a small blank brass plate beneath it; the older frames have sun-faded prints and the images read softly through reflections on the glass. At the very end of the row, one newer frame hangs slightly lower: a faded vintage color photograph of a young Black man in his thirties, a whistle in his teeth, standing on a cracked green and red outdoor court with chain nets behind him, his blank brass plate still shiny. A worn linoleum floor, a trophy case dark at the far end, a bulletin board with faded pinned papers. At the end of the hall, a back door with a narrow window glows warm where the court lights outside are coming on. Moonlight through a high window and the faint red glow of an emergency light give the only other light. Reverent, quiet, earned. Shot on 35mm, soft film grain. No people in the hallway, no readable text, no names, no logos.
```
Variants: for the hook, add: "Close on the last frame at the end of the row, the young coach's photograph lit by a warm sliver of light from the back door." For the turn, add: "The back door's window brightening in steps as the court lights outside come on one by one."
Blocking notes for Seedance: Nia walks the wall from the far end toward the back door, past the row; she stops at the last frame. Hero angle: low along the wall, the frames receding in the upper half, Nia's face at the last frame, the glowing door behind. For a face match to @CoachRay, generate the young-Ray photograph as its own GPT Image prop first (per `bible/tags.md`) and composite it into the frame in FCPX if this image's version doesn't match.

### @RayBrooksCourt (Episode 40, Scene 2)
Story purpose: the same court, finished. Everything from Ep 1 restored and named for the man who kept it open: the proposal on the free-throw line.
Real-world grounding: the Rowley Park court after a community resurfacing, the kind of rededication a local NBA alum pays for; the same set as @RowleyPark and @Rooftop, restored.
Prompt:
```
Photorealistic cinematic still, vertical 9:16 composition. An outdoor public basketball court at a neighborhood park in Gardena, California, at night, freshly resurfaced and painted. The court surface is smooth and new in the same green and red, with crisp bright white lines, and the words RAY BROOKS COURT painted large in clean white block capital letters in a wide arc across the court just above the three-point line at the top of the key. The same shiny steel rims on steel poles, and on the near rim a heavy chain net hanging bright and still. A tall chain-link fence around the court, warm floodlights now lighting the whole court in a full golden pool, string lights along the fence top. Behind the court, the one-story tan stucco rec center freshly painted, its flat roof with the stucco parapet, the old AC unit and the metal ladder at the corner exactly where they always were, palm trees silhouetted against a soft navy sky with a few stars. Warm, still, complete, the warmest night. Shot on 35mm film, soft film grain. No people, no readable text other than RAY BROOKS COURT, no logos. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
```
Variants: for the insert, add: "Close and low on the chain net on the rim, the painted letters soft and glowing in the lower frame." For the final wide, add: "Seen from the rec-center rooftop parapet looking down onto the lit court, the painted name readable below, the palms and the dark city beyond."
Blocking notes for Seedance: Nia and Dre on the free-throw line, the painted name in the lower foreground of a camera at half court, the rim and chain net above them in the upper frame. Same lamp direction as Ep 2 Sc 2 and Ep 30. The ring engraving is a separate FCPX or GPT Image macro insert. No phones, no cameras, no crowd. The rooftop wide is the bookend to Ep 1.

---

# Part 4: Season 1 trailer basketball inserts

The 1:18 trailer (Will's choice) adds nine new basketball inserts across three eras, plus four kid-to-adult match cuts. Shot list: `trailer/trailer-v2.md`. Choreography: `trailer/choreography.md`. **Never attach a kid sheet and a teen or adult sheet to the same clip.** Do the @Dre17 curly-top hair fix before @Dre10, T1 and T2.

## 7. Trailer reference images (GPT Image)

Sources: `reference/new-assets/kids-2011.md` (the kid sheets) and `reference/new-assets/trailer-assets.md` (everything else). Make each kid sheet as a de-aged edit of the teen sheet using the edit line, and keep the full prompt as the fallback.

### @Nia10

Story purpose: the first time we ever see her on that court. She's the coach's daughter from Compton, the smallest player at Rowley, wearing clothes she'll grow into, and already the one nobody can stop. Her red starts here (the faded red tank at 17).

### Full prompt (house format)

```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: 10-year-old Black girl from Compton, California, the coach's daughter who plays pickup basketball at a public park, about 4'7", small and wiry with skinny arms and knobby knees, warm medium-brown skin, an oval face with soft childhood fullness, high rounded cheekbones, full softly arched dark brows, bright dark brown almond-shaped eyes, a wide smile with full lips, a small softly rounded nose, hair parted down the center in two thick feed-in braids running straight back from the hairline and hanging to her shoulder blades, tiny silver stud earrings. Top row: full-body front, three-quarter, side profile, back, wearing modest hand-me-down basketball clothes that are a little too big: an oversized faded red crew-neck t-shirt with the sleeves past her elbows and the hem to mid-thigh, long baggy black basketball shorts reaching below her knees, white crew socks, and worn white high-top sneakers a size too big with the laces double-knotted. Bottom row: four headshots showing a fierce competitor's game face with her jaw set and eyes narrowed, delighted and laughing with her whole face after a made shot, a sly sideways look with a half smile like she's about to pull a trick, and concentrating with her lips pressed together while she lines up a shot. Right panel: a plain white t-shirt with knee-length denim shorts and the same worn high-tops, holding a scuffed basketball against her hip.
```

### One-line edit of the @Nia17 sheet (preferred)

```
Edit this character sheet to show the same girl at 10 years old: keep her exact face shape, high cheekbones, brows, dark brown almond eyes, smile, warm medium-brown skin, center-parted two feed-in braids and tiny silver studs, but make her a small, wiry 10-year-old about 4'7" with soft childhood fullness in the cheeks and braids to her shoulder blades, dressed in an oversized faded red crew-neck t-shirt to mid-thigh, long baggy black basketball shorts below the knees, white crew socks and worn white high-tops a size too big, with the four headshots changed to fierce game face, delighted laugh, sly sideways half smile and lips-pressed concentration, and the right panel changed to a plain white t-shirt with knee-length denim shorts holding a scuffed basketball.
```

Generation notes:
- Reject any take that reads older than about 11, has a fitted or cropped top, or loses the center part and two braids (box braids, a puff or beads break the match to 17 and 24).
- Lay the best take next to `ep01_61s.jpg` (smile) and `ep01_79s.jpg` (shock): the smile and brow line must match.
- The red tee is the bridge to her 17-year-old red tank; keep it faded brick red, not bright cherry, and no print.

### @Dre10

Story purpose: the tall skinny kid from Gardena with the jumper already in him. The oversized hand-me-down #7 means the number is hers to recognize long before it's on an NBA jersey.

### Full prompt (house format)

```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: 10-year-old Black boy from Gardena, California, a park basketball kid already tall for his age at about 5'0", skinny and long-limbed with narrow shoulders and big hands and feet he hasn't grown into, deep brown skin, a longish boyish oval face, soft straight brows, warm dark brown eyes with slightly heavy lids, a broad rounded nose, full lips, short faded sides with a soft curly top, no earrings, no chain. Top row: full-body front, three-quarter, side profile, back, wearing an oversized hand-me-down white sleeveless basketball jersey with black trim and a large black number 7 on the front and back and no name, the hem hanging to mid-thigh and the armholes loose, over a plain gray crew-neck t-shirt, long gray basketball shorts reaching below his knees, white crew socks, and slightly scuffed black high-top sneakers. Bottom row: four headshots showing a cocky little grin, wide-eyed and impressed watching someone else's shot, a focused shooter's stare with his eyes up at the rim, and a sheepish laugh with his head ducked after losing. Right panel: an oversized plain navy zip-up hoodie open over the same number 7 jersey and gray t-shirt, with knee-length jean shorts and the same black high-tops.
```

### One-line edit of the @Dre17 sheet (preferred)

```
Edit this character sheet to show the same boy at 10 years old: keep his exact face, warm dark brown eyes, brows, nose, lips and deep brown skin, with short faded sides and a soft curly top, but make him a skinny, long-limbed 10-year-old about 5'0" with a narrower, more boyish face, dressed in an oversized white sleeveless jersey with black trim and a large black number 7 on the front and back with no name, hanging to mid-thigh over a plain gray crew-neck t-shirt, long gray basketball shorts below the knees, white crew socks and scuffed black high-tops, with the four headshots changed to cocky little grin, wide-eyed impressed, focused shooter's stare and sheepish laugh, and the right panel changed to an oversized open navy zip-up hoodie over the jersey with knee-length jean shorts.
```

Generation notes:
- **No name on the back.** The teen jersey reads COLEMAN 7; at 10 it is only the number, which also keeps readable text off the sheet.
- The gray tee under the jersey makes it read as a hand-me-down and keeps the sheet modest. Reject takes where the jersey fits.
- Check the hair against `ep01_73s.jpg`: a fade with a soft curly top. A bald fade or a flat-top breaks the match.
- If the @Dre17 sheet still shows the plain "short fade", first apply the curly-top update that `bible/tags.md` already calls for, then de-age from the updated sheet.

### @CoachRay2011: decision

**Its own sheet, @CoachRay2011.** A wardrobe note on @CoachRay won't hold, for the same reason @Dre17Hoodie got its own tag: in Seedance the reference image beats the text. Attach the built @CoachRay sheet (gray hair, gray goatee, slight belly) and the gray comes back whatever the prompt says "less gray". The kid shots also put him next to two de-aged kids, so a 60-something Ray would date the scene wrong. 2011 is about 15 years back, which is too much for a text tweak.

Age flag: his sheet says "mid-60s" in 2026, which makes him about 50 in 2011. "About 53" would make him 68 in 2026, still inside the bible's "60s" but older than "mid-60s". The prompt says **early 50s**, which works either way. If Will wants an exact birth year for Ray, it belongs in the bible.

Not the Ep 40 photo: the young-Ray frame on @RecCenterWall is "thirty years younger" (mid-30s, a GPT Image prop). @CoachRay2011 sits between that photo and the built sheet. Keep all three faces in line.

### Full prompt (house format)

```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: Coach Ray Brooks in his early 50s, Black man from Compton, California, youth basketball coach at a public park, 6'2", a sturdy, fuller build that is broad and strong through the chest, shoulders and arms with a thick but firm middle, dark brown skin, short black hair with gray only at the temples, a black goatee with a few flecks of gray, fewer lines around the eyes, reading glasses hanging from his collar, a whistle on a lanyard. Top row: full-body front, three-quarter, side profile, back, wearing a maroon coach's polo that is newer and less faded, khaki pants and white sneakers. Bottom row: four headshots showing a stern coaching look, a proud small smile, laughing, and the whistle in his teeth mid-blow with his eyes on the court. Right panel: the same polo with a clipboard tucked under one arm and a basketball held against his hip.
```

### One-line edit of the @CoachRay sheet (preferred)

```
Edit this character sheet to show the same man about 15 years younger, in his early 50s: keep his exact face, features, dark brown skin, height, whistle, glasses on his collar and outfit, but make his short hair black with gray only at the temples, his goatee black with a few gray flecks, his face firmer with fewer lines, and his build fuller and stronger through the chest, shoulders and arms instead of a soft belly, with the maroon polo newer and less faded and the white sneakers cleaner, with the four headshots changed to stern coaching look, proud small smile, laughing, and whistle in his teeth, and the right panel changed to the same polo with a clipboard under one arm and a basketball on his hip.
```

## How to use them in the trailer shots

- **Generate as edits.** Upload the teen sheet (or @CoachRay), paste the one-line edit, and generate 4 takes. Keep the take whose face matches best. Use the full prompt as an edit too if the one-liner doesn't stick. Generate from scratch only as a last resort.
- **Order:** @Dre17 curly-top update first (already flagged), then @Dre10, @Nia10 and @CoachRay2011.
- **References per shot:** @Nia10 and/or @Dre10, plus @CoachRay2011 if he's in it, plus @RowleyPark with the daylight and era described in the text: summer afternoon, cracked faded asphalt, old bent rims with chain nets (before the Ep 11 rims). **Never attach a teen or adult sheet in the same shot.** Two Nias split the vote and the 17-year-old wins.
- **Descriptor lines for the Seedance text:** "the small girl with two braids in the oversized red tee", "the tall skinny boy in the oversized #7 jersey", "the coach in the maroon polo with the whistle".
- Kids stay in the modest outfits above in every shot. No fitted, cropped or sleeveless-only tops.

## Proposed registry rows (for `bible/tags.md`; not edited here)

| Tag | Type | Episodes | Notes |
| --- | --- | --- | --- |
| @Nia10 | character | Season 1 trailer (2011 flashback) | needed. Prompt in `reference/new-assets/kids-2011.md`; generate as an edit of @Nia17 |
| @Dre10 | character | Season 1 trailer (2011 flashback) | needed. Oversized #7 with no name; edit of @Dre17 (after the curly-top update) |
| @CoachRay2011 | character | Season 1 trailer (2011 flashback) | needed. Early 50s, less gray, fuller build, same maroon polo and whistle; edit of @CoachRay |

## Flags for Will

- **Trailer canon:** `reference/trailer.md` currently says "nothing new needs to be generated except the title card". These kid shots change that. The trailer doc needs a new line, and 2011 at Rowley becomes canon: Nia and Dre knew each other at about 10, and Ray coached them both.
- **Ray's age:** "about 53" in 2011 against "mid-60s" in 2026 (see above). The prompt uses "early 50s".
- **Nia's earrings at 10:** the tiny silver studs are kept so she matches at 17. Drop them if you'd rather she gets them later. That's the only optional detail.

### @RowleyBoys2011
Episodes or slots: Season 1 trailer only, 2011 flashback. K1 (the pickup run: the swiper, the wing boy clapping for the ball, bodies in the lane) and K4 (the defender). Also the left-foreground hip and hand in @PlateA_Nia10.
Purpose: the bigger neighborhood boys who won't give the ball back. They make Nia look small without making anyone look bad: ordinary kids at a Saturday run, three silhouettes you can tell apart at a glance even when soft in the background.

```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: a group of three ordinary neighborhood boys from Gardena, California, in the summer of 2011, pickup basketball regulars at a public park, each clearly bigger and older than a small 10-year-old girl, three distinct silhouettes, each with an original face. Boy one: 13 years old, Black, about 5'6", tall and heavy-set with broad shoulders, a soft round middle and thick arms, dark brown skin, a round full face with heavy brows and a bored half-lidded look, a short low haircut with a soft edge-up, wearing a loose faded royal-blue crew-neck t-shirt, long baggy black mesh basketball shorts below the knee, white crew socks and plain gray high-top sneakers. Boy two: 12 years old, Mexican-American, about 5'5", lanky and narrow with long thin arms and bony shoulders, light tan-brown skin, a long narrow face with a few faint freckles across the nose, a fresh buzz cut, wearing a black sleeveless basketball tank layered over a plain white crew-neck t-shirt, long loose olive-green basketball shorts below the knee, white crew socks and plain black-and-white sneakers. Boy three: 11 years old, Black, about 5'1", compact and quick-looking with a stocky little frame, medium-brown skin, a wide cheerful face with dimples and metal braces, short two-strand twists, wearing a plain heather-gray crew-neck t-shirt, long black basketball shorts below the knee, tall white socks and plain white high-top sneakers. Modest, age-appropriate, slightly worn everyday clothes with no prints. Top row: all three boys standing side by side in a lineup in the same order, tallest to shortest, shown as full-body front view, three-quarter view, side profile and back view, so their relative heights stay fixed. Bottom row: four close-up headshots: boy one bored and reaching with a smug little smirk, boy one stunned with his mouth open, boy two shouting and clapping for the ball, boy three laughing. Right panel: boy one alone, full body, in a crouched defensive stance with his feet flat and his right hand reaching forward low, and boy two alone mid-clap with his hands together.
```

Notes:
- Ages: K1's brief says "boys of 12 and 13"; the trailer brief allows 11–13. The 11-year-old (boy three) is still half a head taller than @Nia10 (4'7"); if Will wants all of them 12–13, change "11 years old, about 5'1"" to "12 years old, about 5'3"".
- Boy one is the swiper in K1 and the defender in K4 (and the "biggest boy from the run"). Use "the heavy-set boy in the faded blue tee" in Seedance text. Boy two is the wing boy clapping for it in K1 ("the lanky boy in the black tank over a white tee"). Boy three is a body in the lane.
- No red (Nia's color), no navy (High Rollers), no white uniform look (the road teams): the palette keeps the kids from echoing anything else in the trailer.
- The lanky boy's tank is layered over a tee on purpose, per the kids-2011 modesty rule ("no sleeveless-only tops"). Reject takes where the tee disappears.
- The right panel is a pose panel rather than an alt outfit: these boys never change clothes, and the reaching stance is the exact K4 action and the @PlateA_Nia10 foreground.
- Reject any take with fitted athletic gear, modern phones, visible brand marks on shoes or a face that resembles a real child actor or athlete. Generate four takes; keep the one where all three faces stay consistent across the lineup panels.
- In Seedance, never attach @RowleyBoys2011 to a shot with a teen or adult sheet. K1 references: @Nia10, @RowleyBoys2011, @RowleyPark2011.

### @RoadTeamW
Episodes or slots: Season 1 trailer only. P1 (Nia's hero possession at @Arena): #14 the guard she crosses over, #44 the center she scoops over. Also the "now" side of Pair A.
Purpose: elite, believable WNBA opponents who make Nia's possession mean something. They have to read as real pros (real size, real defensive posture) while staying anonymous and neutral against teal and black.

```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: two anonymous professional women's basketball players from the same visiting team, each with an original face, shown together so their heights stay fixed. Player one, the guard: about 27 years old, Black woman, 5'10", quick and compact with strong athletic legs and defined shoulders, deep brown skin, a heart-shaped face with a strong jaw, sharp intense eyes, short natural hair in a neat tapered cut, no jewelry. Player two, the center: about 29 years old, white woman, 6'5", long and powerful with broad shoulders, long arms and a strong frame, fair skin with light freckles, a long angular face, steady pale green eyes, dark blonde hair pulled into a tight braided low bun, no jewelry. Both wear the same away uniform: a plain white sleeveless basketball jersey with charcoal gray collar and armhole trim and a large charcoal block number on the front and back with no name, white basketball shorts with a charcoal side stripe, plain white socks and plain white-and-charcoal basketball shoes with no logos, no crest, no lettering, no manufacturer marks; the guard wears number 14 and the center wears number 44. Top row: both players standing side by side, guard on the left and center on the right, shown as full-body front view, three-quarter view, side profile and back view. Bottom row: four close-up headshots: the guard in a fierce defensive stare, the guard frustrated after being beaten, the center calm and focused, the center straining upward contesting a shot. Right panel: the guard alone in a low defensive stance with her hands active and her weight slightly on her heels, and the center alone jumping straight up with both arms fully raised, vertical, contesting at the rim.
```

Notes:
- Seedance descriptors: "the guard from @RoadTeamW in white number 14", "the tall white-uniformed center number 44".
- Jewelry is off for game footage (the choreography's §5 rule), so no earrings, no chains.
- Distinct from our women at a glance: no braids, no ponytail (Nia), no curly puff (Tasha), and neither wears teal.
- White with charcoal trim is neutral against both the Vipers' teal and the High Rollers' navy. Charcoal, not black: black trim would read as a Vipers alternate.
- The right panel is a pose panel (the P1 defensive stance and the center's verticality), not an alt outfit; they never appear off the court.
- Reject takes with any crest, wordmark, sponsor patch or swoosh-like mark on jersey or shoes, or a number in a font that mimics a real league's.

### @RoadTeamM
Episodes or slots: Season 1 trailer only. P2 (the catch-and-shoot) and P3 (the step-back three) at @ArenaHighRollers: #9 the wing who trails and contests, #31 the big in drop coverage. The "now" side of Pairs B and D.
Purpose: the men's version of the same visiting team: a long, elite defender who does almost everything right, and a true 7-foot big sitting in the paint, so Dre's shots are made over real NBA size.

```
Character reference sheet, photorealistic cinematic style, soft even studio lighting, plain light gray background, 16:9 landscape layout, consistent face and body across every panel, no text, no labels, no logos. Subject: two anonymous professional men's basketball players from the same visiting team, each with an original face, shown together so their heights stay fixed. Player one, the wing defender: about 26 years old, mixed Black and Puerto Rican man, 6'6", long and lean with a long wingspan, wiry defined arms and narrow hips, light brown skin, a narrow face with high cheekbones and a thin mustache, alert hooded eyes, short dark two-strand twists, no jewelry. Player two, the big: about 28 years old, white man, 7'0", massive and heavy-shouldered with a thick chest and long powerful arms, pale skin, a broad square face with a short brown beard, deep-set gray eyes, close-cropped brown hair, no jewelry. Both wear the same away uniform: a plain white sleeveless basketball jersey with charcoal gray collar and armhole trim and a large charcoal block number on the front and back with no name, white basketball shorts with a charcoal side stripe, plain white socks and plain white-and-charcoal basketball shoes with no logos, no crest, no lettering, no manufacturer marks; the wing wears number 9 and the big wears number 31. Top row: both players standing side by side, wing on the left and big on the right, shown as full-body front view, three-quarter view, side profile and back view. Bottom row: four close-up headshots: the wing locked in on defense, the wing reaching late with a grimace, the big calm and watchful, the big shouting a defensive call. Right panel: the wing alone lunging forward to contest a jump shot with one hand straight up, no contact, and the big alone in a deep drop-coverage stance in the paint with his arms wide.
```

Notes:
- Same uniform wording as @RoadTeamW, word for word, so the two sheets read as one club.
- Seedance descriptors: "the defender from @RoadTeamM in white number 9", "the 7-foot center in white number 31".
- Distinct from Dre at a glance: no low fade with full beard, no navy. The big's beard is short and brown; Dre's is full and black.
- The right panel poses are the P3 contest (late, straight up, no foul) and the P2 drop coverage.
- The choreography lists "a 6'6" wing, #9, and a 7'0" big, #31". The user brief calls them a defender and a big; it's the same pair.

---

#### Trailer 2. Locations

### @RowleyPark2011 (Season 1 trailer: K1, K2, K3, K4; @PlateA_Nia10 and @PlateB_Dre10)
Story purpose: the warmest memory in the show. The court where Nia learned to pass because nobody gave her the ball back, where Ray built Dre's jumper, where they first played for popsicles. It must be instantly the same place as @RowleyPark and @Rooftop, just younger and more worn in a different way: same court, same roof, same palms, same light pole, seven years before the promise.
Real-world grounding: a South LA city-park outdoor court beside a one-story stucco rec center, the kind with chain nets, weeds in the cracks and a gap in the fence the kids use; a time variant of @RowleyPark, not a new build.

Daytime (K1 pickup run, K2 morning-to-midday lesson, K4 one-on-one):
```
Photorealistic cinematic still, vertical 9:16 composition. An outdoor public basketball court at a neighborhood park in Gardena, California, on a bright summer afternoon in 2011. Old weathered steel rims, one slightly bent down at the front, hanging chain nets, one net with a few snapped links dangling loose, on steel poles with rectangular steel backboards in chipped white paint. The green and red painted court surface sun-faded and cracked, thin weeds growing in the cracks, the white lines worn almost away. A tall chain-link fence around the court with one corner curled back into a gap at child height, a weathered green metal bench along the sideline. Directly behind the court, the one-story tan stucco rec center with its flat roof, low parapet, a newer clean white metal AC unit with no rust, and a metal access ladder at one corner. One tall floodlight pole on the rec-center side, switched off. Tall palm trees behind the building, power lines, a pale bleached blue sky. High summer sun, hard bright light with soft halation in the highlights, short crisp shadows, faded warm colors with only the court's green and red holding their color. Nostalgic, warm, sunlit memory. Shot on 35mm film, soft film grain. No people, no text, no logos. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
```

Late afternoon (K3 H-O-R-S-E for popsicles; also usable for K4):
```
Photorealistic cinematic still, vertical 9:16 composition. An outdoor public basketball court at a neighborhood park in Gardena, California, in the late afternoon of a summer day in 2011, the game over and the court empty. Old weathered steel rims, one slightly bent down at the front, hanging chain nets, one net with a few snapped links dangling loose, on steel poles with rectangular steel backboards in chipped white paint. The green and red painted court surface sun-faded and cracked, thin weeds in the cracks, worn white lines. A tall chain-link fence with one corner curled back into a gap, a weathered green metal bench along the left baseline in the foreground. Behind the court, the one-story tan stucco rec center with its flat roof, low parapet, a newer clean white metal AC unit with no rust and a metal access ladder at one corner; one tall floodlight pole on the rec-center side, switched off; tall palm trees and power lines. Warm, lower afternoon sun from the side, long soft shadows of the fence and palms stretching across the court, a warm amber haze in the air, the sky still pale and bright, not yet sunset. Lazy, warm, end-of-summer-day mood. Shot on 35mm film, soft film grain. No people, no text, no logos. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
```

Variants: for the K1 opening, add: "Seen from just outside the chain-link fence at a child's eye height, about 1.1 m, the fence links soft in the foreground, the curled-back gap at the left edge of the frame." For K4's background, add: "Low frontal view at about 40 cm from the top of the key, the tan stucco rec-center wall and fence filling the background, no rim in frame."

Blocking notes for Seedance:
- K1: the run is on the full court; the camera starts outside the fence and enters through the curled-back gap. Rim and chain net at the top of the 9:16 frame, kids below.
- K2: Dre at the right elbow, about 12 feet out; Ray crouches beside him. The hero angle ends directly behind Dre, slightly low, the bent rim and chain net centered at the top against the bleached sky. A small girl soft on the bench in the far background.
- K3: the green bench on the left baseline holds the popsicles (props added in Seedance). Locked side-on camera along the left baseline at a child's hip height, the rim top-left. Match to the Ep 5 Sc 2 fadeaway frame first.
- K4: top of the key, rim off frame, the rec-center wall behind Nia.

Notes:
- Geography matches `locations-season-v2.md`: the court directly below the rec center (the @Rooftop roof, parapet and ladder), palms behind, chain-link fence, one floodlight pole on the rec-center side. Lay the result next to the built @RowleyPark and @Rooftop images; the roofline, pole position and palm silhouettes must line up.
- The AC unit is the dating detail: clean and unrusted in 2011, rusty in 2018 (@Rooftop). The rims are old with chain nets; never the shiny Ep 11 rims.
- **Flag:** the brief asks for a court that is *more* faded in 2011 than in 2018. Read literally, that implies a cheap repaint somewhere between 2011 and 2018. It's invisible on screen and fits the sun-bleached memory grade, so the prompt follows the brief. Will can drop "sun-faded" if he'd rather it be fresher.
- Daytime is not golden hour: golden hour belongs to 2018 and the rooftop. 2011 is high sun, bleached and halated (the proposed "Memory: Gardena 2011" look). The late-afternoon version is warmer but still bright, with no orange sunset sky.
- The backboards (chipped white steel) aren't specified in the built @RowleyPark prompt. If the built image shows a different backboard, edit this line to match it before generating.

### @ArenaHighRollers (Season 1 trailer: P2, P3; @PlateB_Dre10 is painted from a P2 frame)
Story purpose: Dre at the peak, at home. The audience has never seen him play a real game; this is the building at full volume in navy and silver, bright and electric, the opposite of the muted @HighRollersBench of his fall.
Real-world grounding: an NBA regular-season home game in spring; the same Las Vegas arena as @Arena (one building, per the continuity anchors), dressed for the men's team.

```
Photorealistic cinematic still, vertical 9:16 composition. A packed professional basketball arena in Las Vegas on a regular-season game night, seen from courtside. The same arena building, now dressed for its men's team: polished hardwood court with a deep navy and metallic silver color scheme, a navy center circle and navy painted lane, glass backboards with silver-padded stanchions, a large scoreboard cube hanging overhead glowing navy and white with no readable numbers, navy and silver LED ribbon boards around the upper fascia showing only abstract light, a scorer's table with an LED front glowing navy. Bright white arena lights with haze hanging in the beams, cool silver highlights on the hardwood. A full home crowd in the stands blurred into the background, most of them in navy shirts, phone lights glittering, the lower rows lit and the upper deck falling into shadow. Electric, loud, high-energy home-team mood. Shot on cinema camera, slight haze in the lights. No recognizable faces, no readable text, no logos. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
```

Variants:
- P2 hero angle, add: "Seen from behind the left-wing three-point line, low, looking at the basket, the rim and net centered high in the frame against the haze and LED glow."
- P3 hero angle, add: "Seen side-on from the right wing at hip height, the basket just off the right edge of the frame, the crowd behind the baseline rising in bokeh."

Blocking notes for Seedance: Dre's shots come from the left wing (P2) and the right wing (P3). The navy bench is in the deep background on the sideline (teammates blurred navy, no sheet). Opponents wear white with charcoal (@RoadTeamM). Hero angle: low, the rim and lights in the upper frame, Dre in the lower half.

Notes:
- Navy is a deep blue, never purple or black; silver stays neutral, not blue (look-bible rule 7). Navy lives on the set, crowd and light, never on faces.
- Not the @HighRollersBench look (muted, underexposed, Ep 26). Not playoff or Finals dressing: the High Rollers missed the 2026 playoffs, so no bunting, no gold, no special floor.
- Grade note for the colorist: the "Arena" row of the look bible with navy and silver in place of teal and black (`arena LEDs with haze, navy and silver accents`).
- Crowd only as blur, phone lights and shirt color. No banners, signs or readable boards.

### @RowleyParkGolden2018 (optional; Season 1 trailer: T1, T2)
Story purpose: the hour before the promise. The same court in the same sun that will light the rooftop above it an hour later, so the trailer can light-match from T2's chain net straight up to the Ep 1 rooftop close-up.
Real-world grounding: the built @RowleyPark (2018, old rims, chain nets) at golden hour; a time-of-day variant, generated only if Seedance can't relight the night plate convincingly with "golden hour" in the text.

```
Photorealistic cinematic still, vertical 9:16 composition. An outdoor public basketball court at a neighborhood park in Gardena, California, at golden hour on a summer evening. Old weathered steel rims with hanging chain nets on steel poles, the cracked green and red painted court surface with faded white lines, a tall chain-link fence around the court, a weathered green metal bench along the sideline. Directly behind the court, the one-story tan stucco rec center with its flat roof, weathered parapet wall, an old rusty AC unit and a metal access ladder at one corner. One tall floodlight pole on the rec-center side, not yet switched on. Tall palm trees behind the building with a low warm orange sun sitting just above the rooftops between them, long shadows of the poles, fence and palms stretching across the court, warm orange light raking the asphalt, rim light glowing on the chain links and the fence, power lines and distant South Los Angeles rooftops. The sky warm gold and orange, just beginning to blush pink at the top. Nostalgic, warm, hopeful, last-hour-of-summer mood. Shot on 35mm film, soft film grain. No people, no text, no logos. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
```

Variants: for T2's make, add: "Looking up at the rim from below, the chain net backlit gold against the low sun, a soft flare through the links, the rec-center parapet at the bottom edge of the frame."

Blocking notes for Seedance: T1 is a one-on-one from the top of the key to the left block; T2 is on the right wing. Hero angle: low, rim and chain net in the upper frame against the gold sky, the parapet (the Ep 1 roof) behind; the sun behind the palms so it can flare between them. Wardrobe as Ep 1 (@Nia17 red tank, @Dre17 white #7).

Notes:
- Matches the Ep 1 rooftop light (`35mm film grain, golden hour`; "Memory: Gardena rooftop" in the look bible): warm orange sun, honey and copper skin, rim light on hair and shoulders. It's slightly earlier than the rooftop's "orange fading into pink and purple", so the sky here is still gold with only a hint of pink.
- 2018 details: the AC unit is rusty (as on @Rooftop); the rims are the old ones with chain nets, never the Ep 11 rims.
- Lay it next to @Rooftop and the built @RowleyPark: the parapet, ladder corner, pole and palms must sit where they do in those images.

---

#### Trailer 3. Match plates (GPT Image edits, used as Seedance end frames, not character references)

General method for both:
1. Generate the pro clip first and lock the take.
2. In FCPX, step to the exact match frame (spec below) and export a full-resolution still at the clip's native vertical size.
3. In GPT Image, upload three images in this order: (1) the pro frame, (2) the kid's sheet, (3) the @RowleyPark2011 daytime image, plus (4) @RowleyBoys2011 for Plate A. Paste the edit instruction.
4. Keep the plate's aspect identical to the clip. If GPT Image returns 1024x1536 (2:3), crop it to 9:16 so the eyes, ball and rim land on the same pixels as the pro frame. Check by stacking the plate over the pro frame at 50% opacity in FCPX: eyes, hands, ball and rim must overlay within a few pixels.
5. Generate four takes; keep the one with the best face match to the kid's sheet *and* the closest overlay. Attach the plate as the **end frame** of the kid clip (K4 for A, K2 for B).

The scale rule from the choreography: the kid is smaller, so the "camera" is closer; the kid's body fills the same frame height as the pro's. Match eyes, hands and ball, not lens distance.

### @PlateA_Nia10 (Pair A: K4 end frame → P1)
Source frame: P1 at about [3.5–4.5s], the real crossover, on the frame where the ball is at its lowest point mid-cross.
Frame spec (from the choreography): low and frontal, lens at ball height (about 40 cm), just behind the defender's right hip. The defender's hip and reaching right hand soft in the left foreground. Nia's face on the upper-third line, frame center, eyes straight down the lens line. The ball at its lowest point mid-crossover, between her feet, crossing from frame left to frame right at about 80% of frame height. Rim off frame.

```
Repaint this exact frame, keeping the composition, camera height, lens angle, framing and every key position identical: the player's eyes on the upper-third line at frame center, the ball at its lowest point between her feet at about 80% of the frame height moving from left to right, the defender's hip and reaching hand soft and out of focus in the left foreground. Replace the professional player with the girl from the second image: the same small 10-year-old with her face, warm medium-brown skin, center-parted two thick braids tied with red, tiny silver studs, oversized faded red t-shirt, long baggy black shorts and worn white high-tops, scaled so her body fills the same space in the frame as the player did, in the same low crossover pose, eyes up and fierce, the ball switching from her right hand to her left. Change the ball to a worn, scuffed outdoor rubber basketball that is a little big for her hands. Replace the white-uniformed defender in the foreground with the heavy-set boy in the faded royal-blue t-shirt and long black shorts from the fourth image, only his right hip and his reaching right hand and forearm visible, soft and blurred, in the same place. Replace the arena with the outdoor court from the third image: the sun-faded, cracked green and red asphalt under her feet, and behind her the tan stucco rec-center wall and chain-link fence, no rim in frame. Relight the whole frame as a bright, sun-bleached summer afternoon in 2011 with high sun, soft halation, faded warm colors and soft 35mm film grain, her skin rich and warm, not washed out. Keep the same slight motion blur on the ball. No text, no logos, no numbers.
```

Notes:
- Reject any take that moves her eyes off the upper-third line, moves the ball out of the bottom fifth, flips the crossover direction or brings the rim into frame.
- Her face must match @Nia10 (lay it next to the sheet and `ep01_61s.jpg`). Center part and two braids, never a ponytail: the pro's high ponytail is the thing most likely to survive the repaint.
- Kids stay in the modest outfit; reject takes where the tee becomes fitted.
- The grade jump (bleached 2011 to clean arena LED) is intended; it's the eight years.

### @PlateB_Dre10 (Pair B: K2 end frame → P2)
Source frame: P2 at about [3.5–5s], on the release: the ball just off his fingertips.
Frame spec (from the choreography): from directly behind the shooter, camera slightly low. His head and shoulders in the lower-middle, his right shooting arm extended up the right side of the frame, wrist snapped, the ball just off his fingertips at frame center, the rim and net centered at the top of the 9:16 frame.

```
Repaint this exact frame, keeping the composition, the low camera directly behind the shooter, the lens angle, framing and every key position identical: his head and shoulders in the lower middle of the frame, his right arm fully extended up the right side of the frame with the wrist snapped and fingers pointing at the rim, the ball just leaving his fingertips at the exact center of the frame, the rim centered at the top of the frame. Replace the professional player with the boy from the second image, seen from behind: the same skinny, long-limbed 10-year-old with deep brown skin and short faded sides with a soft curly top, wearing his oversized white sleeveless jersey with black trim and a large black number 7 on the back with no name over a plain gray t-shirt whose sleeve shows on his raised upper arm, scaled so his head, shoulders and arm fill the same space in the frame as the player's did, in the same release pose with his elbow tucked under the ball. Change the ball to a worn, scuffed outdoor rubber basketball. Replace the arena with the outdoor court from the third image: the old weathered steel rim, slightly bent, with a hanging chain net and a chipped white steel backboard centered at the top of the frame, a pale, bleached summer sky behind it, the tops of palm trees and the tan stucco rec-center roofline low in the background. Remove the defender, the crowd, the arena lights and the haze. Relight the frame as a bright, sun-bleached summer morning in 2011 with soft halation, faded warm colors and soft 35mm film grain, warm light on the back of his neck and arm. No text, no logos, no name on the jersey.
```

Notes:
- Jersey: this follows the locked @Dre10 sheet in `kids-2011.md` (oversized white jersey with black trim and a black 7, no name, over a gray tee). **Flag:** the choreography's K2 Seedance text and its @Dre10 brief still say "a white tank top with a 7 drawn in marker". The sheet wins in the image; update K2's text to "the oversized #7 jersey" so the clip and its end frame agree.
- From behind, the face is hidden, so the match lives in the hair (fade with a soft curly top, never the pro's low fade with a line-up), the narrow kid shoulders, the gray sleeve and the 7. Reject any take with a beard line, a gold chain or a name on the back.
- Remove the trailing defender who flies past in P2; in K2 Dre shoots alone. If he can't be removed cleanly, the frame keeps him off the left edge.
- K2 ends on the release with no net sound; the make belongs to P2. The rim in the plate is empty.
- The same plate also serves the Movement 2 cut (K2 → Ep 4's existing shot from behind), but that cut isn't plate-matched; the editor eyeballs it.

---

## 8. Trailer video inserts (Seedance)

Source: `trailer/seedance.md`, which also has the generation-order table and notes. Generate the pro clips P1 and P2 **first**, then make the match plates @PlateA_Nia10 and @PlateB_Dre10 from their frames, then generate the kid clips K4 and K2 with those plates attached as end frames.

### K1 · "Nobody gave her the ball back" · References: @Nia10, @RowleyBoys2011, @RowleyPark2011

- Choreographed length **8 s**. Generate at **10 s**. **Trim 0:00–0:08**; [8-10s] is a tail handle.
- Slow motion: none in the clip. (In the trailer, a 2x slow on the bounce pass is allowed if K2's release isn't used in the same movement.)
- Trailer slot: v2 0:03–0:05, cut on the pass, out before the layup.

```
Vertical 9:16, photorealistic cinematic, 35mm film grain, sun-bleached summer afternoon, soft halation, faded warm colors. Location @RowleyPark2011, a bright Saturday afternoon in summer 2011: old, slightly bent steel rims with chain nets, the faded and cracked green and red court with weeds in the cracks, the chain-link fence with a curled-back gap, the tan stucco rec center and palms behind; the high sun over the rec-center roof throws short, hard shadows under the players and bounces warm light up off the asphalt into their faces. @Nia10, the small girl with two braids in the oversized red tee, wears the outfit from her sheet; the boys from @RowleyBoys2011 wear plain tees and tanks. One continuous shot, no cuts. No dialogue. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
[0-2s] Handheld street-level camera at a child's eye level, starting just outside the chain-link fence with the links soft in the foreground, the rim and chain net at the top of the vertical frame and @Nia10 small and low in the center. A long shot clanks off the back of the rim and the chain net rattles; two bigger boys from @RowleyBoys2011 go up flat-footed under the rim, while @Nia10, a small 10-year-old girl with two braids tied in red, the only girl in a pickup game of bigger boys on a sun-bleached outdoor court, reads the long rebound off the chain-net rim from the free-throw line and catches it on the first bounce at chest height with two hands.
[2-4s] The camera pushes through the gap in the fence onto the court. The tall heavy-set boy in the faded blue tee from @RowleyBoys2011, a head and a half taller, swipes down at the ball with his right hand; @Nia10 tucks the ball tight under her chin with her elbows out and pivots away on her left foot, the left foot staying planted, and his hand slaps her elbow, not the ball. She fills the lower half of the frame; he looms over her from frame left, his shoulders cut off by the top of the frame, sun flaring past his head.
[4-6s] Handheld, holding low on her. A teammate on the right wing claps for the ball; @Nia10 turns her head and stares straight at him, and every defender's hips and eyes lean toward him.
[6-7s] Without turning her eyes back, @Nia10 whips a one-handed left-hand bounce pass the other way, low between two boys' legs, to a cutter on the far baseline; the camera whips left with the pass, the rim now upper left.
[7-8s] The cutter, soft in the background, lays it in off the glass and the chain net jangles. The tall boy spins around with his mouth open while @Nia10 jogs back on defense without smiling, sharp in the foreground, passing close by the lens.
[8-10s] The handheld camera holds at a child's eye level as the boys turn and jog upcourt past it, the chain net still swaying under the old rim at the top of the frame in the bleached afternoon sun.
Real game speed throughout, no slow motion. No subtitles, no text.
Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only.
```

### K2 · "One summer at a time" · Pair B "then" · References: @Dre10, @CoachRay2011, @RowleyPark2011 · End frame: @PlateB_Dre10

- Choreographed length **8 s**. Generate at **10 s**. **Trim 0:02–0:10**; [0-2s] is a head handle, so the clip still **ends on the release** and the attached end frame lands on the last frame.
- **End frame:** attach @PlateB_Dre10 as the end frame (the way @RooftopSpin was attached to Ep 1's establishing shot). **Generate P2 first**, pull its release frame, make the plate, then generate this clip.
- Slow motion: the release, [8.5-10s] (choreography [6.5-8s] plus the 2 s head).
- Trailer slots: v2 0:06.5–0:08 (Ray's fingers on the elbow only, source 0:02–0:05); v2 0:25–0:26.5 (the slow-motion release, cut to Ep 4 Sc 2); optional flash before P2 (Pair B).
- The small girl on the bench is never tagged and never sharp. Do **not** attach @Nia10 here.

```
Vertical 9:16, photorealistic cinematic, 35mm film grain, sun-bleached summer morning, soft halation, faded warm colors. Location @RowleyPark2011 on a quiet weekday morning in summer 2011, no game: the old, slightly bent steel rim with its chain net, the faded cracked green and red court, the green metal bench, the tan stucco rec center and palms; bright morning sun from the side, the sky pale and bleached. @Dre10, the tall skinny boy in the oversized number 7 jersey over a gray t-shirt, wears the outfit from his sheet; @CoachRay2011, the coach in the maroon polo with the whistle, is in his early fifties with gray only at his temples. One continuous shot, no cuts. No dialogue. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
[0-2s] Three-quarter front close-up at the boy's height on a gimbal, the morning sun side-lighting his face: @Dre10 stands alone at the right elbow, wipes his palms on his shorts and holds his hands out for the ball, eyes on the rim; far in the background a small girl sits on the green bench spinning a ball on her finger, out of focus.
[2-5s] On a sun-bleached outdoor court, @Dre10, a skinny 10-year-old boy in an oversized white number 7 jersey, catches a bounce pass from a man's hands entering the frame, sets his feet with his knees bent and holds the basketball up to shoot with his right elbow flaring out to the side; @CoachRay2011, the coach in the maroon polo, crouches to his height, his big hand on the skinny elbow filling the lower frame, taps the elbow in under the ball with two fingers, turns the ball onto his fingertips and sets his left hand on its side.
[5-7s] @CoachRay2011 stands and steps away out of frame right without a word. @Dre10 exhales, eyes on the front of the rim, as the camera arcs slowly and steadily around his right side to directly behind him, slightly low.
[7-8.5s] From directly behind and slightly low, @Dre10 bends his knees and rises into one smooth jump shot with his elbow tucked under the ball, the ball rising from his forehead up the right side of his face, his guide hand coming off clean.
[8.5-10s] Slow motion: the shot ends on the release, his right arm fully extended up the right side of the frame, wrist snapped, fingers pointing at the rim, the ball just leaving his fingertips at frame center toward the old chain-net rim centered at the top of the frame, the pale bleached sky above it. Hold on the release; the ball never reaches the rim.
Real speed except the one slow-motion release. No subtitles, no text.
Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only.
```

### K3 · "Popsicles" · Pair C "then" · References: @Nia10, @Dre10, @RowleyPark2011

- Choreographed length **9 s**. Generate at **10 s**. **Trim 0:00–0:09**; [9-10s] is a tail handle.
- **Before generating:** pull the Ep 5 Sc 2 fadeaway frame (about [22–27s]) and match this camera to it: side, angle, which way she fades, where the rim sits. As written, beat [5-7s] is side-on from the left baseline with the rim top-left over her fading body. **If Ep 5's frame is frontal, replace only the camera sentence of [5-7s]** with "Low frontal camera at a child's hip height, facing her, the rim at the top of the frame behind her" and keep everything else.
- Slow motion: the peak of the fadeaway, [5.5-6.5s].
- Trailer slots: v2 0:05–0:06.5 (Dre's popsicle point, source 0:00–0:01.5); v2 0:32.5–0:33.5 (the fade's peak, match cut to Ep 5 Sc 2).
- The popsicle wrappers are plain paper with no print.

```
Vertical 9:16, photorealistic cinematic, 35mm film grain, sun-bleached summer afternoon, soft halation, faded warm colors. Location @RowleyPark2011, late afternoon in summer 2011, the pickup run over: the old chain-net rim, the faded cracked green and red court, the green metal bench, palms; the lower, warmer sun comes from behind the palms and lays long soft shadows across the court, with soft halation on the chain net. @Nia10, the small girl with two braids in the oversized red tee, and @Dre10, the tall skinny boy in the oversized number 7 jersey, wear the outfits from their sheets. One continuous shot, no cuts. No dialogue. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
[0-3s] Locked side-on camera along the left baseline at a child's hip height, the rim and chain net in the upper frame, the kids below, the green bench at the frame's edge: @Dre10 grins and points at two wrapped popsicles waiting on a green bench, then at himself, then tries a showy one-handed hook shot from the right block that rolls around the chain-net rim and out.
[3-5s] Same locked camera. @Nia10 takes the ball from him without a word and walks to the left baseline about ten feet out; @Dre10 jogs out and holds one hand up in front of her, teasing.
[5-7s] Locked side-on camera, the rim at the top left over her fading body, the sun rimming her braids: @Nia10 jab-steps with her right foot and rises off both feet into a small fadeaway jumper, leaning back with her legs kicked forward, releasing it high over @Dre10's teasing raised hand; in slow motion at the peak of the fade, the ball arcs up toward the rim at the top of the frame.
[7-8s] Back to real speed: the ball drops through the chain net. @Dre10's jaw drops.
[8-9s] The camera tracks a few steps with them to the bench: @Nia10 picks up both popsicles from the bench and hands him one, and @Dre10 takes it, laughing in disbelief.
[9-10s] Hold the side-on frame on the two kids at the bench in the low warm sun, the old rim and chain net above them.
Real speed except the one slow-motion moment. No subtitles, no text.
Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only.
```

### K4 · "The crossover, age 10" · Pair A "then" · References: @Nia10, @RowleyBoys2011, @RowleyPark2011 · End frame: @PlateA_Nia10

- Choreographed length **5 s**. Generate at **5 s**. **Trim 0:00–0:05** (all of it). No handle: the clip must end exactly on the crossover bounce, which is the attached end frame.
- **End frame:** attach @PlateA_Nia10 as the end frame. **Generate P1 first**, pull its crossover frame (the ball at its lowest point mid-cross, about 0:03.5–0:04.5 of P1), make the plate, then generate this clip.
- Slow motion: none (the editor may ramp the last 6 frames into the cut).
- Trailer slot: v2 0:45–0:45.5, cutting on the bounce to P1's crossover on the beat drop.

```
Vertical 9:16, photorealistic cinematic, 35mm film grain, sun-bleached summer afternoon, soft halation, faded warm colors. Location @RowleyPark2011, a bright afternoon in summer 2011: the faded cracked green and red court at the top of the key, the tan stucco rec-center wall behind her, the rim off frame; high sun from behind the camera, warm light bouncing up off the asphalt onto her face. @Nia10, the small girl with two braids in the oversized red tee, wears the outfit from her sheet; the tall heavy-set boy in the faded blue tee is from @RowleyBoys2011. One continuous shot, no cuts. No dialogue. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
[0-2s] Low frontal shot at ball height on a sun-bleached outdoor court, the lens just behind the boy's right hip: @Nia10 dribbles low with her right hand at knee height at the top of the key against a much taller boy from @RowleyBoys2011, his hip and reaching hand blurred in the left foreground, her face on the upper third at frame center and her eyes up on his chest, not the ball.
[2-3.5s] Same low frontal frame. @Nia10 hesitates with her shoulders and eyes as if she's going right; he straightens and reaches in with his right hand from the left foreground.
[3.5-5s] Same low frontal frame. @Nia10 snaps a low, hard crossover from her right hand to her left under his reach, the ball crossing low from frame left to frame right; the shot ends on the ball's low bounce between her feet as his hips turn the wrong way, her eyes still up, held on that frame.
Real speed throughout, no slow motion. No subtitles, no text.
Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only.
```

---

## Era 2: TEENS · summer 2018 · Rowley Park at golden hour · both 17

Look words: `35mm film grain, golden hour` ("Memory: Gardena rooftop (golden hour)" brought down to court level). Wardrobe is Ep 1's. **Do the @Dre17 curly-top sheet fix before generating T1 or T2.** If Seedance won't relight the night @RowleyPark plate convincingly, the fallback is a golden-hour still, `@RowleyParkGolden2018` (choreography §6).

### T1 · "Next bucket" · References: @Nia17, @Dre17, @RowleyPark

- Choreographed length **9 s**. Generate at **10 s**. **Trim 0:00–0:09**; [9-10s] is a tail handle.
- Slow motion: the reverse leaving her left fingertips, [6.5-7.5s].
- Trailer slot: v2 0:08–0:10, from the hesitation to the reverse (source about 0:02–0:08).

```
Vertical 9:16, photorealistic cinematic, 35mm film grain, golden hour. Location @RowleyPark at golden hour in summer 2018, low sun behind the palms, long shadows across the green and red court; the old steel rims with chain nets, the tan stucco rec center with its parapet and roofline behind the court. @Nia17 wears the faded red tank top, black shorts with white trim and worn high-tops, two long braids; @Dre17 wears the white sleeveless number 7 jersey with black trim, gray shorts and black high-tops. One continuous shot, no cuts. No dialogue. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
[0-2s] Handheld low tracking shot at hip height, backpedaling ahead of her, @Dre17's back soft in the foreground, @Nia17's face sharp, the rim top right of the frame, the low sun rimming her braids and shoulders: golden hour at @RowleyPark, long shadows on the old court with chain nets; after the check ball, @Nia17 in her red tank top attacks @Dre17 in his white number 7 jersey in a one-on-one with a low right-hand dribble at knee height and a quick in-and-out dribble; his feet shuffle and he holds.
[2-4s] Same backpedaling handheld. At the elbow @Nia17 hesitates, stopping her feet and lifting her eyes and shoulders to the rim, and the hesitation makes @Dre17 rise out of his stance to contest, hands up.
[4-5.5s] As he comes up, @Nia17 snaps a quick between-the-legs crossover from right to left and explodes low past his right hip, the ball on her left side away from him; @Dre17 turns and recovers with two long strides.
[5.5-6.5s] The operator swings to the left baseline under the basket, looking up: the backboard and rim fill the top third against the golden sky and the rec-center parapet. @Nia17 gathers with two hands on her right foot at the left block, takes off off her left foot and carries the ball under the rim to the right side, rising in the lower left.
[6.5-8s] Slow motion as @Nia17 finishes a left-handed reverse layup high off the glass and the ball leaves her fingertips, @Dre17's long right arm reaching from the other side and entering from the left, the rim shielding the ball; back to real speed as the ball kisses the glass.
[8-9s] Camera at eye level on her: the ball drops through the chain net, @Nia17 lands balanced and backpedals grinning with her eyebrows up, the low sun flaring behind her; @Dre17, soft beside her, laughs with his hands on his head.
[9-10s] Hold at eye level on @Nia17's grin, backlit gold, the sun flare drifting across the lens.
Real game speed except the one slow-motion moment. No subtitles, no text.
Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only.
```

### T2 · "The answer" · Pair D "then" · References: @Dre17, @Nia17, @RowleyPark

- Choreographed length **8 s**. Generate at **10 s**. **Trim 0:00–0:08**; [8-10s] is a tail handle.
- **Pair D:** generate P3 first and pull its landing frame (P3 about 0:04.0); check that this clip's landing (about 0:04.5–0:05) has the same composition: hip height, perpendicular, his shooting-hand side, rim off frame right, landing in the lower third, defender lunging in from frame right. The editor finds the frames; there is no plate.
- Slow motion: the ball dropping through the chain net with the low sun flaring through the links, [6.5-7.5s].
- Trailer slots: v2 0:10–0:12 (the step-back and the slow-motion net, then the light-match cut to the Ep 1 rooftop); v2 1:00–1:00.5 (the landing only, into P3).

```
Vertical 9:16, photorealistic cinematic, 35mm film grain, golden hour. Location @RowleyPark at golden hour in summer 2018, low sun behind the palms, long shadows across the green and red court; the old steel rims with chain nets, the rec-center parapet behind. @Dre17 wears the white sleeveless number 7 jersey with black trim, gray shorts and black high-tops; @Nia17 wears the faded red tank top, black shorts with white trim and worn high-tops, two long braids. One continuous shot, no cuts. No dialogue. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
[0-2.5s] Camera at hip height, side-on from his shooting-hand side about four meters away, the low sun raking across both of them: golden hour at @RowleyPark; @Dre17 in his white number 7 jersey, a cocky little smile, shows off with a right-hand dribble and a behind-the-back dribble from right to left and straight back with a crossover to his right on the right wing against @Nia17 in her red tank top, who stays in front, laughing, hands active.
[2.5-4s] The camera glides sideways with the drive: @Dre17 drives with two hard right-hand dribbles toward the right elbow and @Nia17 slides with him, low.
[4-5s] Same perpendicular hip-height frame, the rim off frame right: @Dre17 plants his right foot, gathers the ball with both hands on the last dribble and hops back behind the three-point line, landing on both feet square to the rim, centered, his landing in the lower third.
[5-6.5s] @Nia17 lunges in from frame right to contest with a high hand, no contact, and @Dre17 rises over her into a smooth jump shot with his elbow tucked and his follow-through held, the ball's arc leaving the top right of the frame as the camera tilts up after it.
[6.5-8s] Tilted up to the rim and chain net at the top of the frame, backlit gold: slow motion as the ball drops through the chain net with the low sun flaring through the links; back to real speed as the camera tilts down to the two of them, @Dre17 holding his follow-through a beat too long and looking at her, and @Nia17 shoves his shoulder, laughing.
[8-10s] Hold at hip height on the two of them laughing in the low gold sun, long shadows stretching across the court.
Real game speed except the one slow-motion moment. No subtitles, no text.
Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only.
```

---

## Era 3: PROS · 2026

Game wardrobe rule (choreography §5): no jewelry in a game. **@Dre25 plays without the gold chain and the diamond stud** (keep the low fade, line-up and full beard); **@Nia24 plays without earrings, braids in a high ponytail.** Uniforms show numbers only. Opponents are @RoadTeamW / @RoadTeamM: plain white uniforms with charcoal trim, numbers only. Every pro prompt says "no readable text, no logos" (rule 8).

### P1 · "The hero possession" · Pair A "now" · References: @Nia24, @RoadTeamW, @Arena

- Choreographed length **10 s**. Generate at **10 s**. **Trim 0:00–0:10** (all of it).
- **Generate first.** Pull the Pair A frame (the ball at its lowest point mid-crossover, crossing frame left to frame right, about 0:03.5–0:04.5) for @PlateA_Nia10.
- Slow motion: the scoop leaving her left fingertips above the center's hand, [7.5-8.5s]. Nothing else is slowed.
- Trailer slot: v2 0:45.5–0:49.5, on the beat drop.
- The teal teammate in the right corner is untagged and out of focus (it reads as Tasha only in the alt ending, which attaches @Tasha).

```
Vertical 9:16, photorealistic cinematic, arena LEDs with haze, saturated teal and black, high energy. Location @Arena on game night in summer 2026, third quarter: the teal and black court, polished hardwood reflecting the overhead LED lights, haze hanging in the light, the crowd in shadow and bokeh. @Nia24 wears her teal and black number 3 game uniform, her long braids up in a high ponytail, no earrings and no jewelry; the opponents from @RoadTeamW wear plain white uniforms with charcoal trim, numbers only. One continuous shot, no cuts. No dialogue. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
[0-2.5s] Low-angle tracking shot on a gimbal at ball height, just behind the defender's right hip, her hip and reaching hand soft in the left foreground, the overhead LEDs giving a hard top light and a sheen on foreheads: arena lighting with haze in @Arena; @Nia24, the woman with braids in a high ponytail in the teal and black number 3 jersey, sizes up a defender from @RoadTeamW (white uniform, number 14) at the top of the key with two low between-the-legs dribbles, ball below the knee, eyes up on the rim; her face sits on the upper third at frame center and the defender crouches, hands active, shading her right.
[2.5-3.5s] Same low frame. @Nia24 hesitates, stopping her feet and lifting her eyes and shoulders to the rim, to freeze her; the defender in white freezes, weight on her heels.
[3.5-4.5s] Same low frame. @Nia24 fakes with an in-and-out and snaps a hard, low crossover from right to left that turns the defender's hips, the ball crossing low from frame left to frame right at its lowest point; the defender is beaten by half a step.
[4.5-7s] The camera swings with her down the left side of the lane as @Nia24 drives left at full speed, ball in her left hand, shoulder low, the beaten defender sliding out of focus and out of frame; the tall white-uniformed center, number 44 from @RoadTeamW, steps up to the edge of the restricted area with her arms straight up.
[7-7.5s] Low under the left side of the basket looking up, the backboard and rim in the top third against the arena LEDs and haze, the center's raised hands mid-frame: @Nia24 gathers at the left block on her right foot and takes off early off her left foot, rising in the lower left.
[7.5-8.5s] Slow motion only as the ball leaves her fingertips: @Nia24 lifts a high left-handed scoop off the glass at a steep angle over the raised hands of the tall white-uniformed center, who jumps a fraction late, straight up, no contact.
[8.5-10s] Back to full speed: it drops through the net and @Nia24 lands balanced, left foot then right, and turns upcourt without looking back as the crowd erupts; medium shot holding on her face turning upcourt, crowd bokeh behind.
Real game speed except the one slow-motion moment. Low-angle tracking camera at ball height, then low under the basket with the rim and arena lights at the top of the frame; no readable text, no logos. No subtitles, no text.
Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only.
```

### P1-ALT (optional) · "The no-look dime" · Pair A "now" · References: @Nia24, @Tasha, @RoadTeamW, @Arena

- **Generate only if Will picks the pass** over the scoop (choreography §9, item 3; the choreographer recommends the scoop). Beats [0-7s] are P1's, unchanged, so the Pair A crossover frame is identical; if this replaces P1, pull @PlateA_Nia10 from this clip instead.
- Choreographed length **10 s**. Generate at **10 s**. **Trim 0:00–0:10**.
- Slow motion: the choreography's alt gives none, so I moved P1's one slow moment to the pass leaving her hand, [7.5-8.5s]. Tasha's finish plays at real speed.
- Wardrobe: @Tasha's gold nameplate necklace comes off for the game (the same no-jewelry rule).

```
Vertical 9:16, photorealistic cinematic, arena LEDs with haze, saturated teal and black, high energy. Location @Arena on game night in summer 2026, third quarter: the teal and black court, polished hardwood reflecting the overhead LED lights, haze hanging in the light, the crowd in shadow and bokeh. @Nia24 wears her teal and black number 3 game uniform, her long braids up in a high ponytail, no earrings and no jewelry; @Tasha wears her teal and black number 21 game uniform with her big curly puff and no necklace; the opponents from @RoadTeamW wear plain white uniforms with charcoal trim, numbers only. One continuous shot, no cuts. No dialogue. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
[0-2.5s] Low-angle tracking shot on a gimbal at ball height, just behind the defender's right hip, her hip and reaching hand soft in the left foreground, the overhead LEDs giving a hard top light and a sheen on foreheads: arena lighting with haze in @Arena; @Nia24, the woman with braids in a high ponytail in the teal and black number 3 jersey, sizes up a defender from @RoadTeamW (white uniform, number 14) at the top of the key with two low between-the-legs dribbles, ball below the knee, eyes up on the rim; her face sits on the upper third at frame center and the defender crouches, hands active, shading her right; @Tasha, the woman with the big curly puff in number 21, is spaced in the right corner, out of focus.
[2.5-3.5s] Same low frame. @Nia24 hesitates, stopping her feet and lifting her eyes and shoulders to the rim, to freeze her; the defender in white freezes, weight on her heels.
[3.5-4.5s] Same low frame. @Nia24 fakes with an in-and-out and snaps a hard, low crossover from right to left that turns the defender's hips, the ball crossing low from frame left to frame right at its lowest point; the defender is beaten by half a step.
[4.5-7s] The camera swings with her down the left side of the lane as @Nia24 drives left at full speed, ball in her left hand, shoulder low, the beaten defender sliding out of focus and out of frame; the tall white-uniformed center, number 44 from @RoadTeamW, steps up to the edge of the restricted area, and @Tasha slides from the corner to seal on the right block.
[7-7.5s] Low under the left side of the basket looking up across the lane, the rim at the top of the frame against the arena LEDs and haze: at the restricted area the center commits to her, arms up.
[7.5-8.5s] Slow motion only as the ball leaves her hand: @Nia24, eyes still on the rim, flips a left-handed no-look bounce pass behind the center to @Tasha sealing on the right block.
[8.5-10s] Back to full speed: @Tasha goes up strong and finishes through contact off the glass as the center recovers into her, the ball drops through the net, and @Nia24 is already turning upcourt without looking back as the crowd erupts; hold on @Nia24's face, crowd bokeh behind.
Real game speed except the one slow-motion moment. No readable text, no logos. No subtitles, no text.
Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only.
```

### P2 · "The picture-perfect jumper" · Pair B "now" · References: @Dre25, @RoadTeamM, @ArenaHighRollers

- Choreographed length **8 s**. Generate at **10 s**. **Trim 0:00–0:08**; [8-10s] is a tail handle.
- **Generate before K2.** Pull the Pair B frame (from directly behind, the ball just off his fingertips at frame center, rim centered at the top, about 0:04.0–0:04.3, in the slow-motion section, so there are plenty of frames to choose from) for @PlateB_Dre10.
- Slow motion: the follow-through and the ball in flight, release to the net, [4-5.5s].
- Trailer slot: v2 1:04.5–1:06 (optionally after a 0.5 s K2 release flash).
- The screener and passer are blurred navy teammates, untagged.

```
Vertical 9:16, photorealistic cinematic, arena lighting with navy and silver accents and haze, high energy. Location @ArenaHighRollers on game night in spring 2026, fourth quarter: polished hardwood with navy and silver paint, a full crowd in shadow with phone lights, white arena LEDs cutting through the haze. @Dre25 wears his navy and silver number 7 game uniform, low fade, line-up and full beard, no gold chain and no earring; the opponents from @RoadTeamM wear plain white uniforms with charcoal trim, numbers only; his teammates are blurred navy uniforms. One continuous shot, no cuts. No dialogue. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
[0-2s] Steady low tracking shot from behind and to the left of him, the LEDs rimming his shoulders through the haze: arena lighting with navy and silver accents and haze in @ArenaHighRollers; @Dre25, the bearded man in the navy and silver number 7 jersey, walks his defender from @RoadTeamM (white uniform, number 9) into the lane with a jab step, then sprints off a screen at the left elbow, his defender clipped by the screener's set shoulder.
[2-3.5s] The camera settles directly behind him, slightly low. A chest-high pass arrives from a blurred passer at the top of the key and @Dre25 hops into the catch behind the three-point line on the left wing, both feet landing together, square to the rim.
[3.5-4s] Directly behind him, slightly low: in one smooth motion @Dre25 rises straight up with his elbow tucked under the ball, the ball rising from his shooting pocket up the right side of his face.
[4-5.5s] Slow motion from the release: @Dre25 releases at the top with his guide hand off clean and his follow-through held, his right arm extended up the right side of the frame, the ball just off his fingertips at frame center and arcing toward the rim and net centered at the top of the frame against the LEDs and haze; the defender in white flies past late with a high hand, no contact.
[5.5-8s] Back to real speed, a quick push-in on his face: @Dre25 lands on the same spot, follow-through still held, and turns his head toward the crowd before it drops cleanly through the net as the arena roars and the navy bench in the background comes off its seats.
[8-10s] Hold close on @Dre25's face, calm and certain, as he jogs back upcourt, the crowd's phone lights in bokeh behind him.
Real game speed except the one slow-motion moment. Steady low tracking camera settling directly behind him; no readable text, no logos. No subtitles, no text.
Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only.
```

### P3 · "Over the contest" · Pair D "now" · References: @Dre25, @RoadTeamM, @ArenaHighRollers

- Choreographed length **8 s**. Generate at **10 s**. **Trim 0:00–0:08**; [8-10s] is a tail handle.
- **Generate before T2.** Pull the Pair D frame (both feet landing, about 0:04.0) and use it to check T2's camera.
- Slow motion: both feet landing and the rise over the contest, [4-5s], so T2's landing cuts straight into slow motion.
- Trailer slot: v2 1:00.5–1:02.5, after T2's landing.
- The shot clock and scoreboard stay out of frame; the horn is heard only.

```
Vertical 9:16, photorealistic cinematic, arena lighting with navy and silver accents and haze, high energy. Location @ArenaHighRollers on game night in spring 2026, late fourth quarter, tie game: polished hardwood with navy and silver paint, a full crowd in shadow with phone lights, white arena LEDs cutting through the haze. @Dre25 wears his navy and silver number 7 game uniform, low fade, line-up and full beard, no gold chain and no earring; the defender from @RoadTeamM wears a plain white uniform with charcoal trim, number 9. One continuous shot, no cuts. No dialogue. HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle.
[0-2s] Camera at hip height, side-on from his shooting-hand side, perpendicular to him, the overhead LEDs giving a hard top light through the haze: arena lighting with navy and silver accents and haze in @ArenaHighRollers; on the right wing, @Dre25, the bearded man in the navy and silver number 7 jersey, holds the ball in triple threat and jab-steps hard with his right foot at a defender from @RoadTeamM (white uniform, number 9), who drops a step.
[2-3.5s] The camera glides sideways with the drive: @Dre25 drives with two hard right-hand dribbles toward the right elbow, his shoulder lightly into the defender's chest, low.
[3.5-4s] Same perpendicular hip-height frame, the rim off frame right: @Dre25 plants his right foot, gathers with both hands on the last dribble and hops back.
[4-5s] Slow motion: @Dre25 lands on both feet behind the three-point line, square to the rim, centered, his landing in the lower third, as the defender lunges back in from frame right with a high hand, and @Dre25 rises over the contest with his elbow tucked.
[5-6s] Back to real speed: @Dre25 releases at the top, follow-through held, no contact; the camera tilts up with the ball's arc to the rim and net at the top of the frame, arena LEDs and haze behind it.
[6-8s] The ball drops through the net as the arena rises to its feet; a low wide shot as @Dre25 lands in balance, follow-through held, and walks backward toward half court without expression, the crowd rising behind him in bokeh.
[8-10s] Hold the low wide on @Dre25 still walking backward, expressionless, the standing crowd's phone lights blurred behind him.
Real game speed except the one slow-motion moment. Camera at hip height, side-on from his shooting-hand side, tilting up to the rim at the top of the frame; no readable text, no logos. No subtitles, no text.
Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only.
```

---
