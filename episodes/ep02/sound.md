# Episode 02: Gone · Sound design and mix plan

Built from: `script.md` (FINAL), `seedance.md` (Scene 1 beats 0–3 / 3–7 / 7–11 / 11–16 / 16–19 / 19–24 / 24–27 / 27–30, the FCPX notes), `narration.md` (V.O. timings, the glass treatment on "Dre!", the MAN), `music.md`, `episodes/music-motifs.md`, `foley.md`, `color.md`, `bible/swish-bible.md`, `bible/creative-direction.md`, `bible/creative-references.md`, `reference/trailer.md`.

**Time base.** Episode time throughout. Scene 1 = 0:00–0:30, Scene 2 = 0:30–~0:59 (as filmed), then black, the title card and the end card. Scene 1 times come from the Seedance beats. **Scene 2 times are targets taken from the filmed prompt. Conform every Scene 2 hit to the footage.** Every "≈" means the picture decides.

**The idea in one line.** Scene 1 is a sealed box: one sound gets in from outside (the muffled "Dre!"), and the loudest thing in the car is a phone nobody picks up. Scene 2 opens the world back up (air, a floodlight, a ball, a warm record) until the chain net snaps and everything stops. Two silences frame the episode's two hooks: the dead air before the relight (0:27–0:29.2) and the black under "For eight years, I showed up."

**Seedance audio is a guide only.** Scene 1's generated audio is replaced wholesale. It will put street sound or footsteps through the glass and break the scene. Scene 2's generated audio is a sync guide for ball contacts only. Its ball and net won't be the old chain. Dialogue comes from ElevenLabs (Scene 1 new; Scene 2 the existing as-filmed takes).

---

## 1. Soundscape per scene

### Scene 1: The Back Seat (0:00–0:30) · sealed SUV cabin, early morning

| Layer | What it is | Perspective | How it changes |
| --- | --- | --- | --- |
| **Cabin bed** (`foley.md` BG) | A large engine at low RPM through the firewall, a soft HVAC whisper, structure-borne tire roar through the floor. No radio, no indicator, no chime. | Interior, medium; the camera sits between the front seats | Starts at full level on **frame 1** (no fade-in). It rises about 2 dB with speed to 0:11, with one soft upshift at ≈0:05.7. At the 0:16 cut to the lap insert, the perspective drops (+2 dB below 200 Hz, the floor gets closer). At the 0:24 seat-height cut, the high end comes down slightly and the leather is close. **0:27.0: it dips 8 dB over 0.5 s to near-silence and holds until the cut.** |
| **Phone-speaker layer of the bed** (new, mine) | An HVAC air hiss and a faint tire hiss at 2–6 kHz, mixed under the bed | Same | Phone speakers can't reproduce the engine and road roar (all below about 250 Hz). Without this layer, phone viewers hear dead digital silence from 0:00 to 0:16, and they can't hear the 0:27 dip because there's nothing there to dip. This layer is what makes the bed, and its dip, exist on a phone. It dips with the bed. |
| **Outside world** | **Nothing**, except the one muffled "Dre!" (0:00.5–0:01.5) | — | No footsteps, no birds, no bike, no street (`foley.md` decision 1). After 0:03 her mouth moves and we hear nothing. |

**The turn:** the scene turns twice, and the sound marks both. At 0:16 the phone lights up and becomes the scene's voice. At 0:27 the phone stops and the car itself goes quiet. That quiet is designed: the car can't really go silent, but the scene can.

### Scene 2: Six Hours (0:30–~0:59) · Rowley Park, night, one floodlight

| Layer | What it is | Perspective | How it changes |
| --- | --- | --- | --- |
| **Floodlight hum** (`ROWLEY_NIGHT_BG`) | Old ballast hum, 60/120 Hz plus a faint electrical buzz on top (the buzz is what survives on phones). Two moth ticks, never on a line: ≈0:34.8 and ≈0:44.6. | Overhead, medium-far | Full level on the cut frame. **Falls away in the slow motion** (0:55.5 on). Cut 2 frames before the snap. |
| **Night ambience** | Sparse crickets, a far boulevard swell, a low freeway wash, a light palm rustle | Far, wide stereo (mono-safe) | Steady. Out in the slow motion. **No dog, no jet** (see Collisions #9). |
| **Court acoustic** | A faint slap echo off the rec-center wall on ball contacts and Ray's consonants (a 60–90 ms single reflection, no tail) | — | It's what puts the dialogue and the ball in the same place. Not on the V.O. |
| **Ringback** (phone speaker) | 440 + 480 Hz two-tone, band-limited 350–3,400 Hz, small and thin | ECU, close | 0:30.0–0:31.2, gap, 0:33.2 to the tap (≈0:34.0), where it cuts dead mid-tone. **No call-ended beep.** |

**The turn:** the court is full of sound while she's furious (ball, rim, chain, fence). It goes quiet while Ray talks (she holds the ball). It empties completely in the slow motion until only her breath, her voice and the motif are left. Then the snap, then nothing.

---

## 2. Signature sounds

### The net "swish": two different nets, on purpose
1. **The story net: the old Rowley chain "chink-swish"** (`ROWLEY_CHAIN_OLD`, the foley hero, ≈0:59). A clean make, no rim, played at **real speed** (not slowed with the picture) so the snap cracks. Sweetening: +2 dB at 3–4 kHz on the snap transient; a pre-silence (everything except the V.O. cut 2 frames before the snap); the tail (layer C) **cut short to 0.5 s and fully decayed (below -60 dBFS) before the V.O. comes back** (Collisions #6). It's the episode's loudest transient: -6 dBFS peak.
2. **The show's audio logo: `SWISH_LOGO`** on the title card. This is the same asset on every episode's title card and in the trailer (open, beat drop, title).
   - **Design:** a close, clean **nylon** net swish (the word the show is named for). A dry ball-through-cord rush of about 0.35 s, with a soft low air "whump" under the front (60–90 Hz, so it lands on headphones) and a bright cord flick at 4–6 kHz (so it lands on phones). No reverb tail, no riser, no music.
   - **Why nylon, and why it differs from the chain:** the chain is Rowley, the story, 2018. The logo is the brand. In Ep 2 they sound about 2.5 s apart, so they must not be confusable. The chain is metal and dry; the logo is cord and air. Nylon also points ahead to Ep 3's Seattle gym (`foley.md`).
   - **Level:** -8 dBFS peak, about -18 LUFS short-term. It's a punctuation mark, not a slam.
   - **If Ep 1 or the trailer already has a title-card swish, reuse that file instead.** Will to confirm. The logo must be one file, forever.

### The shot clock: not used in Ep 2
Nothing in Ep 2 runs against time, and a tick would fight the scene's real clock, the phone's 2.0 s buzz cycle. **If the editor puts the shot-clock graphic on the title card, it plays silent.** No ticks, no buzzer.

### Phones (two phones, one idea each)
- **Dre's 2018 phone (`DRE_PHONE_2018`), vibrate only, never a ringtone.** It buzzes 0.8 s on and 1.2 s off (one pulse every 2.0 s) and has **three textures**:
  - **On denim** (0:16.4, 0:18.4): damped, low, a faint fleece flutter.
  - **In the palm** (0:20.4): smothered, almost a hum.
  - **Face down on leather** (0:22.4, 0:24.4, 0:26.4, and the restart at 0:29.2): hard, chattering, the loudest it gets.
  - **Phone-speaker rule:** the motor's fundamental (150–200 Hz) disappears on a phone speaker. The **case chatter (1–4 kHz) is what carries the buzz**. Keep it in every pulse, even the damped denim ones, at least faintly.
  - **The stop:** pulse 6 (0:26.4) is **cut off at 0:27.0**, about 0.2 s early, mid-buzz, with no motor spin-down. The truncation is the hang-up.
  - **The restart:** at 0:29.2, one long pulse (lay it 1.0 s or longer), so the **0:30.0 picture cut chops it mid-buzz**. A plain 0.8 s pulse would end exactly on the cut frame and lose the chop (Collisions #4).
- **Nia's phone (Scene 2): the ringback only.** A thumb tap on glass, then the ringback cuts dead.

---

## 3. Transitions

| Where | Design |
| --- | --- |
| **Ep 1 → Ep 2 (cold open)** | No "Previously", no swish, no sting. The cabin bed is in at full level on frame 1; the muffled "Dre!" follows at ≈0:00.5. Ep 1 ended on her clean shout in the street. Ep 2 opens on the *same* shout from inside the glass. Recognizing it is the hook. |
| **0:16 / 0:24 internal cuts** | Beds continue across each cut; only the perspective EQ changes (see Scene 1 table). No whooshes. |
| **0:27.0–0:29.2: the silence** | **Silence moment #1.** The buzz is cut off, the bed dips 8 dB over 0.5 s, and all foley is out. No V.O., no music. Then the restart buzz cuts through the dipped bed at full presence. |
| **0:30.0: morning → night (the mirror)** | **A hard sound cut, buzz → ringback, with no music crossing it.** The buzz is chopped on the last frame of Scene 1; the ringback tone, the floodlight hum and the night ambience all start on the first frame of Scene 2. The two phone sounds sit at the same short-term level (-24 LUFS), so the ear hears a match. The surroundings flip at once (sealed dead cabin → open night air), so it reads as hours later, not one call, matching what the grade does (`color.md`). **No pre-lap and no bridge**: the V.O. "I called eleven times" is the bridge, and it starts after the ringback has been heard clean. The Rowley vinyl bed starts at **0:30.5**, not on the cut frame (Collisions #3). |
| **~0:59: the snap → black** | **Silence moment #2.** Every layer except the V.O. is cut 2 frames before the snap. The snap plays in the clear on the cut-to-black frame, and its tail is gone in 0.5 s. "For eight years, I showed up." plays over **true digital silence**: no room tone, no music, no hum. After the line, 0.5 s more of silence, then the title card and `SWISH_LOGO`. |

---

## 4. Treatments

| Element | Treatment |
| --- | --- |
| **Muffled "Dre!" (glass + sealed cabin)** | Per `narration.md`: HP 150 Hz, steep LP 700–1,000 Hz, a further dip at 2–5 kHz (the "D" becomes a thump), **no reverb, no slap**, mono. **Source:** the Ep 1 "Dre!" from Ep 1's **DX stem or the original ElevenLabs file**, not from the Ep 1 full mix (Collisions #8). Level: -26 LUFS short-term, peak about -18 dBFS. That's about 8 dB over the bed, so it's audible on a phone and still reads as "barely got through". |
| **The MAN (off-face, front seat, facing the windshield)** | Per `narration.md`: off-axis, a gentle high shelf down above 8 kHz, a touch of small-cabin early reflection (under 15 ms), no tail. Center-left (he's in front, frame left), never hard-panned. -18 LUFS short-term, 2 dB under the dialogue anchor: present, not leaning in. |
| **Nia V.O. (adult)** | Drier and closer than any live line: no reverb, no court slap, light proximity warmth (+1.5 dB at 150–200 Hz, shelved), de-essed. Center. -16 LUFS short-term (the anchor). |
| **Coach Ray / Nia live (Scene 2)** | The existing takes, with the court slap (see above) and the same floodlight hum underneath, so they're outdoors. Ray -16 to -17, "He promised." -17. |
| **Ringback** | Band-limited 350–3,400 Hz, small-speaker resonance, mono, close. Ducked 4 dB under the V.O. on its second tone. |
| **Slow-motion treatment (≈0:55.5–0:59)** | Per `creative-direction.md`: **the ambience falls away and breath comes forward.**<br>• At the rise, the hum and night ambience drop 10 dB over 0.5 s; the crickets and traffic go out entirely.<br>• Foley slowed 2–4 semitones down with the transients kept crisp: the gather slap, the gritty plant, the push-off, the fingertip roll-off. **Nothing during the flight.**<br>• **Breath, not heartbeat:** a held inhale on the gather and a slowed, close exhale on the release, -26 LUFS short-term, center, dry. A heartbeat would beat against the music's 76 BPM half-time pulse and crowd a V.O. that's already running. Breath sits in the V.O.'s gaps.<br>• The music thins to the held chord plus the motif (see Collisions #5). |
| **Phone/video call, TV, PA, arena reverb** | Not used in Ep 2. |

---

## 5. Mix plan for vertical social

| Element | Target | Notes |
| --- | --- | --- |
| Dialogue and V.O. | **Dialogue-gated -16 LUFS** (V.O. -16, live -16 to -18). Program integrated -16 ±1 LUFS | This is a quiet episode with two designed silences. **Don't compress the silences to chase -14 integrated.** The platforms normalize up or leave it. Intelligibility is anchored to speech. |
| Music | **Ducked 8–12 dB under speech:** -24 to -28 LUFS short-term under any line | Swells to -20/-22 only in the gaps (after "He promised.", the bVI, the motif on the release). See Collisions #2 for the house range. |
| Beds (cabin, court) | -34 to -40 LUFS short-term; Scene 1 dip to -44 | Each carries a 2–6 kHz component so it exists on phone speakers. |
| Hero transients | Chain snap -6 dBFS peak (the loudest moment); the logo -8 dBFS peak; buzz on leather -18 dBFS peak | — |
| True peak | **-1 dBTP** | Brickwall on the master only; nothing limited on the snap except the master ceiling. |
| Loudness range | LRA 6–9 LU | Enough to keep the silences; not so much that phone listeners ride the volume. |
| Mono | Fold-down check required | Many phones are effectively mono in portrait. Glass "Dre!", the MAN, V.O., the buzz and the ringback are all mono at the source. The ambience width must not phase-cancel. |
| Playback checks | iPhone speaker, a mid-range Android speaker, AirPods, laptop | On the phone speaker, check: "Dre!" is audible; the bed and its 0:27 dip are audible; the buzz is audible on denim; "No calls. No distractions." is intelligible over the leather buzz; M1 can't be named as music. |
| Deliverables | Stems: DX, VO, FX (designed), FOL, BG, MX (with the reverb on its own stem, per `music.md`), plus an M&E | The MX stem is hard-cut on the snap with no baked tail. |

### Mute test
- **Sound off, the episode must read from picture plus burned-in captions.** It does: the chase, the eye slide, the lit phone (NIA added in FCPX), the hand flip, the face-down halo, her phone ringing out, Ray, the shot.
- **Caption list** (burned in, in the 9:16 safe zone above the bottom platform UI). **Keep captions clear of the phone in the lap at 0:16–0:19 and the halo at 0:24–0:30**; the editor sets the height per shot.

  | Time | Caption |
  | --- | --- |
  | 0:00.5 | `[muffled, through the glass] Dre!` |
  | 0:16.4 | `[phone buzzing]` |
  | 0:20.5 | `[from the front seat] No calls. No distractions.` |
  | 0:24.0 | *He told me, years later, he counted every one.* (V.O. in italics) |
  | 0:29.2 | `[buzzing]` |
  | 0:31.3 | *I called eleven times. Then I stopped counting.* |
  | Scene 2 | Ray's and Nia's lines as written |
  | ≈0:56 | *So I did what my daddy said. I showed up.* |
  | Over black | *For eight years, I showed up.* |

  The black is the one place the caption *is* the beat. It stays up for the whole line.
- **Sound on, it must grab in the first second.** The cabin bed is at full level on frame 1 (no fade-in), and her shout lands at ≈0:00.5: a voice the audience heard clean seconds ago in Ep 1, now behind glass. That recognition is the grab. Don't push the shout louder to "help" it; push it earlier (sync to the first frame her mouth opens).

---

## 6. One-page timeline (0:00–1:00 and tail)

Levels are LUFS short-term unless marked "pk" (dBFS peak). "—" means nothing on that layer. Scene 2 rows are targets; conform them to picture.

| Time | Dialogue | V.O. | Foley | Ambience | Music | SFX / design |
| --- | --- | --- | --- | --- | --- | --- |
| **0:00–0:03** | "Dre!" muffled through glass 0:00.5–1.5, -26 | — | Dre's seat leather settles 0:00.3–1.0, -40 | Cabin bed in on frame 1, -36 (+ the 2–6 kHz air layer) | — | — |
| **0:03–0:11** | Her mouth moves, **no sound** | — | — (no exterior, no eye-slide cloth) | Bed rises to -34 with speed; upshift ≈0:05.7 | — | — |
| **0:11–0:16** | — | — | — | Bed -34. "Tires, engine, nothing else" | — | — |
| **0:16–0:19** | — | *(optional, alt only)* "My phone was back with the bike…" 0:16.3–18.9, -16 | Buzz on denim, pulses 0:16.4 / 0:18.4, -30 (-34 under the alt V.O.); fleece micro 0:17.5, -46 | Lap perspective: bed -34, +2 dB lows | M1 "Cabin" fades up from 0:18.5 (inaudible to -40) | — |
| **0:19–0:20.5** | — | — | Front-seat creak 0:19.2, -34; sleeve whisk 0:19.3–19.8, -36; watch chink #1 0:19.6, -32 pk; lift off denim 0:19.9, -36 | Bed -34 | M1 -34 | — |
| **0:20.5–0:23** | MAN: "No calls." 0:20.5–21.2 · "No distractions." 0:21.6–23.0, -18 | — | Buzz in palm 0:20.4, -36; **set-down 0:21.3 and watch chink #2 0:21.4 in the gap between his sentences**, -32 pk; buzz on leather 0:22.4, -29 (ducked 3 dB) | Bed -35 | M1 -36 under the line (A2 high-passed, see Collisions #7) | — |
| **0:23–0:24** | — | — | Sleeve withdraw and bracelet 0:22.3–23.0, -40; front seat settles 0:23.3, -40 | Bed -35 | M1 bends A→Ab ≈0:23.3; **out by 0:24.0** | — |
| **0:24–0:27** | — | "He told me, years later, he counted *every* one." 0:24.0–**26.8**, -16 | Buzz on leather 0:24.4 / 0:26.4, -31 (ducked 5 dB); pulse 6 **cut dead at 0:27.0**; fingertip press 0:26.0, -56 (or mute) | Seat-height perspective, bed -35 | — | — |
| **0:27–0:29.2** | — | — | **None** | **Bed dips 8 dB over 0.5 s → -44. Near-silence.** | — | — **(SILENCE #1)** |
| **0:29.2–0:30** | — | — | Restart buzz on leather, -24 (full), one long pulse, **chopped by the cut at 0:30.0** | Bed held at -44 | — | — |
| **0:30–0:31.3** | — | — | — | **Hard cut:** floodlight hum -38, night ambience -40 | **Nothing on the cut frame**; vinyl bed from 0:30.5, up to -38 by 0:31.5 | **Ringback** 0:30.0–31.2, -24 (the sound match to the buzz) |
| **0:31.3–0:35** | — | "I called eleven times." 0:31.3–32.6 · "Then I *stopped* counting." 0:33.0–34.5, -16 | Thumb tap ≈0:34.0, -30 pk; phone lowers 0:34–35, -40; moth tick ≈0:34.8 | Hum -38, ambience -40 | Vinyl -38; **Rhodes Abm9 on the tap** ≈0:34.0, -28 | Ringback 2nd tone 0:33.2, -28 (ducked), **cut dead on the tap** |
| **0:35–0:43** | Ray: "You've been out here six hours." ≈0:37–39, -17 | — | Dribbles (worn ball, asphalt, grit) -22 / -12 pk; release zips; old-rim clanks + chain jangle on misses -14 pk; rebounds; sneaker scuffs (no squeaks); fence only if seen | Hum -38, ambience -40, court slap | M2 half-time enters at 0:35 (kick, rim-tap, sub; **no snare**), -24 in the gaps, -28 under Ray | — |
| **0:43–0:45** | Nia: "He promised." ≈0:42.5–43.3, -17, **a hard dribble under "promised", not ducked** | — | Dribble -12 pk; last bounce as Ray starts | Hum -38; moth tick ≈0:44.6 | **Swish motif 5–1–2 (fragment)** in the gap after the line ≈0:43.5, -22, hangs on the 2 | — |
| **0:45–0:55** | Ray: "People promise all kinds of things at seventeen. Your game didn't promise you nothing. Your game just *shows up*." ≈0:45.5–53.5, -16. **Nothing over it.** | — | Ball silent (she's holding it); a grip squeeze only if seen | Hum -38, ambience -40 | **Drums out.** Rhodes pad + sub -26; bVI (Fbmaj7) under "shows up" ≈0:53 | — |
| **0:55–0:56.5** | — | "So I did what my daddy said." ≈0:55.3–56.9, -16 | Wipe ≈0:55.2, -42; gather slap and gritty plant (slowed), -24 | **Slow motion begins ≈0:55.5: hum and ambience -10 dB over 0.5 s, crickets and traffic out** | Held chord only, -30 under the V.O. | Breath: held inhale on the gather, -26 |
| **0:56.5–0:59** | — | "I *showed* up." ≈0:58.4–59.0, **"up" on the snap** | Push-off, fingertip roll-off (slowed) ≈0:57.3, -24; **nothing during the flight** | Hum -48, nothing else | Motif 5–1–2 in the V.O. gap: Eb ≈0:57.0, Ab ≈0:57.4, Bb ≈0:57.8 held as Absus2, -24 → -30 under "I showed up" | Slowed exhale on the release, -26 |
| **≈0:58.9** (snap −2 fr) | — | (V.O. continues) | **All out** | **All out** | **All out** (hard cut, no tail) | Pre-silence, 2 frames |
| **≈0:59.0 CUT TO BLACK** | — | "…up" | **Chain-net snap** -6 pk (the episode's loudest moment); swish layer B; tail C ≤0.5 s, gone by ≈0:59.5 | — | — | — |
| **≈0:59.6–1:01.3** (black) | — | "For eight years, I *showed* up." -16, **over true silence** | — | — | — | **SILENCE #2** (digital black) |
| **≈1:01.3–1:01.8** | — | — | — | — | — | Silence |
| **≈1:01.8** title card | — | — | — | — | — | **`SWISH_LOGO` only**, -8 pk; the shot-clock graphic (if used) is silent |
| **≈1:03 →** end card | — | — | — | — | — | Silent, unless Ep 1 has a house end-card sting (Will). It never plays under the V.O. |

**Runtime:** the picture ends at the snap, ≈0:59 as filmed. The V.O. over black, the title card and the end card run on to about 1:03 plus the end card. That's within the bible's "about 60 seconds" and well under the as-cut Ep 1 (about 90 s). **Don't squeeze the black to save time:** it's the cliffhanger. If Will needs a hard 60, trim about 1 s from the head of the Scene 2 phone ECU (the ringback can start mid-tone anywhere) and about 1–2 s from the misses at 0:35–0:43. Never trim from Scene 1's silence or the black.

---

## 7. Collisions between departments, and how they're resolved

| # | Collision | Between | Resolution |
| --- | --- | --- | --- |
| 1 | The bible says "one music bed across the minute" (`swish-bible.md`, Edit row). `music.md` leaves Scene 1 unscored except the M1 plant. | Bible ↔ music | **Keep the music plan.** The unscored cabin is the scene. Logged as a deliberate departure for Will to approve; propose the bible read "one music bed per episode, which may sit out of a scene". |
| 2 | `music.md` and `creative-references.md` put music under dialogue at -18 to -22 LUFS short-term. With dialogue at -16, that's only 2–6 dB under speech, not the 8–12 dB duck the mix spec requires. | Music ↔ mix spec | **Music under any line sits at -24 to -28.** -18 to -22 is the level for music *in the gaps* and alone. Proposal for Will: amend the line in `creative-references.md` to say so. |
| 3 | `music.md` brings the vinyl bed in at 0:30.0 on the cut frame. The brief and `foley.md` decision 7 want the cut to be buzz → ringback (+ the floodlight hum) with nothing musical crossing it. | Music ↔ sound/foley | **The vinyl bed starts at 0:30.5** (fading to -38 by 0:31.5). The first half second after the cut is the ringback, the hum and the night, alone. The Rhodes still waits for the tap, as the music plan already says. |
| 4 | `foley.md` wants the restart buzz "chopped by the hard cut", but with a 0.8 s pulse starting at 0:29.2 it ends exactly at 0:30.0, so there's nothing to chop. | Foley ↔ picture | **Lay the restart as one pulse of 1.0 s or more**, so the cut takes it mid-buzz with no spin-down. The relight stays at 0:29.2. |
| 5 | In the slow motion (0:55–0:59), the V.O. ("So I did what my daddy said. I showed up."), the motif rising "one note per beat", the slowed foley and the creative direction's "heartbeat or breath" all land on the same four seconds. | Music ↔ narration ↔ foley ↔ direction | **(a)** The motif fragment plays in the motif's own written rhythm (two eighths, then the held 2): Eb ≈0:57.0, Ab ≈0:57.4, Bb ≈0:57.8 held. That puts it **in the gap between "said" and "I showed up"**, not under the words. Music supervisor to confirm this replaces "one note per beat". **(b)** Breath, not heartbeat (a heartbeat would fight the 76 BPM pulse). **(c)** Foley carries only contacts. Nothing plays during the ball's flight. |
| 6 | `foley.md` lets the chain tail ring 1.0–1.5 s over black **under** "For eight years, I showed up". The brief, `music.md` and `narration.md` want that line over silence ("the black is silent"). | Foley ↔ music/narration/brief | **The tail is cut short to 0.5 s and is below -60 dBFS before the V.O. starts (≈0:59.6).** The line plays over true digital silence. The foley's alternate (one far ball bounce after the line) is **not used**: it would crowd the 0.5 s silence before the logo. |
| 7 | `music.md` says "hard cut on the snap frame"; `foley.md` wants the bed cut 2–3 frames *before* the snap for a pre-silence. If the music sustains to the snap frame, there's no pre-silence. | Music ↔ foley | **All music, beds and foley are cut 2 frames before the snap**; only the V.O. ("I showed…") carries through. The snap is then the first sound in the clear. The MX stem must have no baked tail. |
| 8 | `narration.md` asks to lift "Dre!" from the **locked Ep 1 mix**. That mix almost certainly has music and BG baked in under 1 kHz, which the glass filter would keep. | Narration ↔ mix | **Use Ep 1's DX stem or the original ElevenLabs "Dre!" file.** If only the full mix exists, use a fresh full-volume ElevenLabs shout (line 1 of the line sheet), not the mix. |
| 9 | `foley.md` offers a far dog bark and a distant descending jet at Sc 2 ≈8–9 s (≈0:38–0:39), where Ray's first line sits. | Foley ↔ dialogue | **Both are out.** The gaps are spoken for by the dialogue and the motif. A plane is also the season's airport-ending image (Ep 22), and it shouldn't be planted by accident. |
| 10 | The MAN's line (0:20.5–23.0) overlaps the set-down, the second watch chink and leather buzz pulse 4. The watch plant (for Eps 31/33) would be masked by speech, and the buzz could mask the line on a phone. | Foley ↔ narration | **Conform the set-down (0:21.3) and watch chink #2 (0:21.4) into the half-beat between "No calls." and "No distractions."** The buzz under "distractions" is ducked 3 dB, never below audible. Watch chink #1 (0:19.6) plays clean before the line. |
| 11 | The M1 drone's low A2 (110 Hz) sits right in a mid-baritone's fundamental range under "No calls. No distractions." and near the buzz motor (150–200 Hz). | Music ↔ dialogue/foley | **High-pass M1 at 140 Hz while the MAN speaks** (0:20.5–23.0); the glassy A5 partial carries it. If the pad still beats against the buzz, nudge the buzz's pitch (re-pitch the foley ±30 cents), not the motif. |
| 12 | `narration.md` puts the closing V.O. at 24.0–27.0 and "out before the halo dies (about 27.5s)". `foley.md` and the brief put the buzz stop and the dip at **27.0**. | Narration ↔ foley/brief | **The buzz stops and the halo dies at 0:27.0** (conform the picture to it). **The V.O. must end by 0:26.8.** If the A-take's aside runs long, use the B-take ("Years later, he told me he counted every one."). |
| 13 | The ringback: standard North American cadence is 2 s on, 4 s off, but `foley.md` needs a second tone at ≈0:33.2 so the tap can cut it mid-tone inside a 4–5 s shot. | Foley ↔ realism | **Conform the cadence to the picture** (1.2 s tail, 2 s gap, second tone). The 440 + 480 Hz pitch carries the identity, and nobody measures a gap in a 4-second shot. The V.O. starts at 0:31.3, after the first tone has been heard clean, so the sound match at the cut isn't buried. |
| 14 | `script.md` says "For eight years, I showed up." trails "over black **and the end card**"; `seedance.md` puts the title card over the black after the snap. A logo swish under the last line would step on it. | Script ↔ edit ↔ sound | **The order is snap → black + V.O. → 0.5 s silence → title card + `SWISH_LOGO` → end card.** The V.O. never runs under the title card or the end card. |
| 15 | `seedance.md` mentions "the shot clock graphic" on the title card; the shot-clock sound design (ticks, last tick on the cut to black) would add a second signature next to the logo. | Edit ↔ sound | **Silent in Ep 2.** The brief is "the net swish only" on the title card. |
| 16 | The optional 16–19 s V.O. ("My phone was back with the bike…") lands on the first two denim buzzes, the fleece micro and M1's entry, and must be out before the front seat creaks at 0:19.2. Its delivery note in `narration.md` also mentions "Right past it", which isn't in the line. | Narration ↔ foley/music | **Primary mix: without it.** The first buzz on his thigh is the scene's turn, and it plays best unexplained. The line is mixed as an **alt** (buzz ducked 4 dB, out by 0:18.9) for Will. Narration agent: fix the stray "Right past it" note. |
| 17 | The word-count question (`script.md` / `narration.md`: is the muffled "Dre!" a word or an effect?) is left to the mixer. | Script ↔ mix | **Ruling: it's dialogue.** It's on the DX stem, it's captioned, and it counts: **32 words**. In the M&E it stays out with the rest of the dialogue. |
| 18 | Captions vs on-screen action: the bottom-safe caption zone overlaps the lap insert (NIA on the screen, 0:16–0:19) and the halo shot (0:24–0:30). | Mix/mute test ↔ edit/color | **The editor sets caption height per shot** so captions never cover the phone or the hand. |

---

## 8. Hand-offs and open items

- **To `swish-foley-artist`:** the restart pulse is 1.0 s or more (#4); the set-down and watch chink #2 move into the MAN's half-beat (#10); the chain tail is cut to 0.5 s (#6); no dog, no jet, no post-make bounce (#6, #9). Everything else in `foley.md` stands.
- **To `swish-music-supervisor`:** the vinyl bed starts at 0:30.5 (#3); the music duck is -24 to -28 under lines (#2); the slow-motion motif moves into the V.O. gap in its own rhythm (#5); all music cuts 2 frames before the snap (#7); M1 is high-passed under the MAN (#11). Ask the composer for **stems with no baked tails**.
- **To `swish-voice-narration`:** the closing V.O. must end by 0:26.8, or use the B-take (#12); fix the "Right past it" delivery note (#16).
- **To the editor (FCPX):** the halo dies at 0:27.0 and relights at 0:29.2; snap → black → V.O. → silence → title → end card (#14); the shot clock is silent if used (#15); caption heights (#18); the runtime note in §6.
- **For Will:**
  1. Is there an existing title-card swish from Ep 1 or the trailer? If yes, it becomes `SWISH_LOGO`.
  2. Does Ep 1's end card carry a sting? If it does, it plays after the black only.
  3. The Ep 1 DX stem or the original "Dre!" file is needed (#8).
  4. Approve the departure from "one music bed across the minute" (#1) and the music-level wording in `creative-references.md` (#2).
  5. Approve the "Dre!" word-count ruling (#17).
- **Season library (new, from this episode):** `SWISH_LOGO` (every title card) and `EP02_CABIN_BG` (with its phone-speaker air layer, for any return to this car, including the Eps 31/33 watch reveal). These sit alongside the foley artist's `ROWLEY_CHAIN_OLD`, `ROWLEY_NIGHT_BG`, `DRE_PHONE_2018` and `VICTOR_WATCH`.

> **Rescripted Dec 13 (Will), from 16s on:** the phone rests screen up on Dre's LEFT thigh. Dre picks it up to answer, and the man's hand pushes Dre's hands and the phone back down. The phone is never turned face down. Revisit any cue below that assumes the flip or a face-down phone.

Re-time: the man's line now plays while his hand holds Dre's down (about 22–26s). The phone buzzes muffled under two hands. The 27–29.2s near-silence is now the call ringing out under his fingers, then the relight and buzz.
