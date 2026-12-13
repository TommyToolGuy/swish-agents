# Episode 02: Gone · Visual consistency audit

Audited: `episodes/ep02/seedance.md` (Scene 1, the optional fallback pickup, and Scene 2 as filmed). Checked against `reference/character-sheets.md`, `reference/new-assets/Dre17-black-hoodie.md`, `Victor-hand-panel.md`, `SUVBackSeat2018.md`, `episodes/ep02/wardrobe.md`, `color.md`, `continuity.md`, `bible/tags.md`, `bible/seedance-style.md`, and the locked Ep 1 frames in `ref-frames/`. I looked at 0:56, 0:61, 0:63, 0:65, 0:67, 0:69, 0:71, 0:73, 0:75, 0:77, 0:79, 0:80.5, 0:82 and 0:83.5.

**Verdict: Scene 1 is sound and ready to test once the three assets exist.** Tags, era, wardrobe and the left-wrist watch are correct. Six wording changes lower the drift risk. Two of them matter most: the man's quoted line could be lip-synced onto Dre, and the man's hand needs a skin tone in the text. Scene 2 is as filmed, so there is nothing to change there.

---

## 1. What the locked frames show (the targets)

| Who | Locked look in Ep 1 | Prompt matches? |
| --- | --- | --- |
| **Dre, 0:71–0:77** | Deep brown skin, boyish face, no beard (a faint shadow on the upper lip at most). **Short taper on the sides with a fuller, soft, coily-curly top** of about 2–3 inches: clearly more than the sheet's "short fade". Warm dark eyes, full lips, no earrings, no chain. Soft matte black fleece pullover, a high closed neck with thick fabric bunched at the collar, nothing showing under it. | **Yes.** "short fade with a fuller curly top", "plain soft-black heavyweight fleece pullover hoodie, hood down", "no jewelry". |
| **Nia, 0:56–0:83.5** | Warm medium-brown (honey) skin, high cheekbones, bright eyes. **Two thick cornrow (Dutch) braids from a center part**, falling to mid-chest. Small silver studs. Fitted plain white short-sleeve crew tee, light-wash frayed cutoffs, thin brown belt (0:56). Red bike frame with white tires. She reaches with her **right** arm (0:83.5) and her hands are empty. | **Yes.** One small gap: the prompt says "two long braids" where the frames and her sheet say "thick". |
| **The car, 0:67–0:69** | Black full-size SUV, chrome strip at the rear, red taillights, dark tint. Yellow house: white garage door, hoop with a white backboard, chain-link, power poles, palms. | **Yes** (through @SUVBackSeat2018). |

**Small Ep 1 drift to know about (no action in Ep 2):** in 0:65, 0:67 and 0:69, Nia seems to have a small silver **hoop under the stud**. In 0:56, 0:61, 0:63 and 0:79–0:83.5 she has the stud alone. The stud alone is the canon (sheet, wardrobe, continuity). At rear-window size it won't read in Ep 2. It does matter if @Nia17WhiteTee is ever generated, so that prompt should say "small silver stud earrings only, no hoops".

## 2. Tags and era

| Check | Result |
| --- | --- |
| Teen tags for 2018 | **Pass.** @Dre17Hoodie and @Nia17. No @Dre25, @Nia24 or @Victor anywhere. |
| @Dre17Hoodie used instead of @Dre17 (never both) | **Pass.** This is the right call: with @Dre17 attached, the #7 jersey or the navy zip-up comes back. |
| @VictorHand used instead of @Victor | **Pass.** No face to leak, an age that fits 2018, and the reveal stays protected. |
| References at 5 or fewer | **Pass** (four). |
| All tags in `bible/tags.md` | **Pass.** All three new tags are "prompt ready" and none is generated yet. Scene 1 is **blocked until they are**. |
| Fallback pickup references | **Fix.** It says it "uses the same references", which includes @VictorHand. No hand is in that shot, and an attached hand sheet invites one. Attach **@Dre17Hoodie, @Nia17, @SUVBackSeat2018 only**. |
| Scene 2 (@Nia17, @CoachRay, @RowleyPark) | **Pass** (as filmed, verbatim). |

## 3. Faces, hair, braids, earrings

- **Dre's hair: pass in the prompt, a risk in the reference.** The preferred one-line edit in `Dre17-black-hoodie.md` keeps the sheet's face *and hair*, and the sheet says "short fade". If you use that edit, the reference can pull the hair shorter than 0:71–0:77, and the Seedance text alone may not win. **Use the full house-format prompt as an edit of the @Dre17 sheet** (it says "fuller soft curly top"), and compare the result side by side with 0:71 and 0:73. As-filmed wins. The tags.md sheet-fix note already records the hair update for @Dre17.
- **Nia's braids: small fix.** Change "two long braids" to "**two thick cornrow braids**" in Scene 1 (in the wardrobe line and at 0–3s, "braids flying"). This matches her sheet, the frames and the @Nia17WhiteTee prompt.
- **Earrings: small fix.** Change "small silver stud earrings" to "**small silver stud earrings only**". It costs nothing and blocks the Ep 1 hoop drift.
- **Faces:** neither teen face is described in the text, which is correct, because the sheets carry the faces. The man has no face description, which is also correct.

## 4. Wardrobe

| Item | Result |
| --- | --- |
| Dre's hoodie | **Pass.** It matches the locked frames and the asset exactly. Hood down. |
| Dre's lower half | **Pass.** Black straight-leg jeans and black high-tops (continuity #11), so the gray shorts don't appear in the lap inserts. |
| Nia's tee and cutoffs | **Pass.** The white crew tee and light-wash frayed cutoffs come verbatim from `wardrobe.md`, with her hands empty. |
| The man | **Pass.** Black shirt cuff, charcoal sleeve, heavy yellow-gold watch, "no rings". |
| The watch on the **left** wrist | **Pass.** The 19–24s beat says "the heavy gold watch glinting on the left wrist", and the left hand reaching from the front passenger seat over the console is the inboard arm, which is correct. **Optional:** add "on a gold link bracelet" so the text matches the asset's locked bracelet. |
| No rings | **Pass** for the man. Dre is "no rings, no watch" at 24–27s (see drift risk D). |
| No logos or text | **Pass.** |

## 5. Descriptors in two-person beats

`seedance-style.md` rule 2: add a descriptor the first time in a two-man (or two-woman) shot.

- **19–24s (Dre and the man): pass.** "the boy in the black hoodie" and "the man's left hand … from @VictorHand". Strengthen the man's descriptor; see drift risk B.
- **0–16s (Dre and Nia): add.** It's a boy and a girl, so confusion is less likely, but Dre fills the foreground with Nia behind him in the glass. One descriptor each at 0–3s helps keep Nia outside the car: "@Nia17, **the girl in the white tee**, outside on the street behind the car" and "@Dre17Hoodie, **the boy in the black hoodie**". "The teenage boy" is already in the blocking.
- **Fallback pickup:** it's fine. Nia is described as "a small figure in a white tee and denim cutoffs".

## 6. Drift risks in the prompt wording, with fixes

The prompt itself rewrote "backlit" and "silhouette" as positives because negated words still steer Seedance. The same logic applies to the words below.

**A. The jersey coming back (low to medium).** "no collar, shirt or **jersey** showing at the neck" puts the word "jersey" into a prompt whose teen-Dre reference family is all #7 jersey. The @Dre17Hoodie reference does most of the work, but the word is still there. Suggested replacement in the wardrobe sentence: "hood down, **the high closed fleece neckline covering his collarbone**". If Will prefers to keep the wardrobe line verbatim from `wardrobe.md`, keep it, and treat a white edge at the neck as the first thing to check in tests.

**B. A face appearing for the man (medium, the most important).** Three things in the wording invite a head:
1. **The quoted line.** Seedance lip-syncs quoted dialogue to a visible mouth. In 19–24s, the only face in frame is Dre's (his chin above the phone, out of focus), so the line can land on **Dre's mouth**, or the model can add a head to say it. The house format for off-screen voices is allowed, but pin it down: `A man's voice from the front seat, off screen: "No calls. No distractions." @Dre17Hoodie's mouth stays closed and still.` If a test still moves Dre's lips, remove the quote from the prompt and lay the ElevenLabs line (MAN_EP02) in FCPX. The line is recast anyway, so nothing is lost.
2. **"facing the windshield"** is blocking for the actor, not for the camera, and it asks the model to picture a seated man. Cut it from the prompt.
3. **"no head, face, shoulder or reflection of him in any glass"** names every unwanted thing. Make it positive: "**Only the hand and forearm ever enter the frame, from the elbow down; the top of the frame stays on the dark headliner and the rear glass.**" Keep "his face is never in frame" once in the wardrobe line, as the asset recommends. That's enough negation.

**C. The man's hand rendered dark-skinned, or read as Dre's hand (medium).** The text never gives the hand a skin tone, and "Rich, natural dark skin tones" is a global sentence. In a black-on-black insert, with a dark-skinned boy's lap in frame, Seedance can darken the hand or merge it with Dre's. The fix: "Rich, natural dark skin tones **on the two teenagers**", and at 19–24s, "the **grown man's light-skinned** left hand and forearm from @VictorHand, **charcoal sleeve and black cuff**". The colorist wants it "natural, slightly ruddy", and the asset locks a light skin with a faint warm tan.

**D. The watch bleeding onto Dre (low to medium).** At 24–27s, "black hoodie cuff at the wrist, no rings, **no watch**" puts the word "watch" next to Dre's hand, with a gold-watch reference attached. Make it positive: "his **bare wrist** under the black hoodie cuff". The arc note depends on that bare wrist being opposite the gold one, so check every test frame of his hand.

**E. Nia's red tank (low to medium).** @Nia17's default is the faded red tank, and the white tee is only the right-panel alt. Ep 1 held with the text and @Nia17, so try that first (as `wardrobe.md` says). Through the amber tint, look for a red or pink cast on her torso at 0–3s. If it appears, swap in @Nia17WhiteTee (instead of @Nia17, never with it). Also, "warm" and "amber" in the light sentence can tint the white tee peach, which is a grade issue, not a reject, as long as it isn't red.

**F. Smaller wording notes.**
- At 16–19s, the phone "lies face up on his thigh on the black jeans … and **buzzes against the black hoodie**". Two surfaces for one phone. Use "**buzzes on his thigh**".
- At 0–3s, "her mouth wide open **shouting his name**" can make Seedance generate its own "Dre!". That's fine, because the mix replaces it with the locked Ep 1 shout under glass. Just make sure the audio stem is swapped.
- **The bottom row of @Dre17Hoodie** includes "looking back over his right shoulder" (to match 0:71–0:75). With that pose in the reference, Seedance may turn him toward the rear glass in the oner, which the script forbids. The text says "He never turns toward the rear window" and "body square to the camera", so this is a check item in tests, not a change.
- In the asset `SUVBackSeat2018.md`, the main prompt and the insert variant already put the sliver **on the right of the frame**, so the "update first" note in seedance.md's New assets table is stale (the asset is done). Two stale words remain in the asset's blocking notes (not in any prompt): the label "**@Dre17:**" should read **@Dre17Hoodie**, and "soft silhouette of his head" should read "soft, out-of-focus dark shape". These are reading notes only and don't affect the image.

## 7. Scene 2 (as filmed)

No change. One record note: the filmed prompt attaches @Nia17 with no wardrobe line, so the footage may show the red tank at night. As-filmed wins (continuity #8). Will logs whatever the footage shows. @CoachRay's sheet has a **gray goatee** (`color.md` says "gray in his beard"; same thing, so grade the gray neutral either way).

---

## 8. Generation checklist for Will

### Order: build the references first, and test each one before the next

**Step 1. @Dre17Hoodie (first, highest risk).** Upload the existing @Dre17 sheet to GPT Image and paste the **full house-format prompt** from `Dre17-black-hoodie.md` as an edit, so the hair follows Ep 1. Generate 3–4 takes and check each:
- [ ] The face is the same boy as @Dre17 *and* as 0:71/0:73, side by side.
- [ ] The hair is a short taper with a **fuller, soft curly top**, not a flat short fade.
- [ ] The hoodie is plain soft matte black and a pullover: no zip, no drawstrings, no print. Hood **down** in every panel.
- [ ] **The neckline is clean:** no white tee edge, no jersey trim, no chain.
- [ ] Black jeans with no rips, black high-tops. No gray shorts, no white sneakers.
- [ ] Bare wrists, no earrings, no rings.
- [ ] The seated hand-on-knee panel exists (it feeds 24–30s).

**Step 2. @VictorHand.** Generate the standalone hand sheet 4 times. Check each:
- [ ] **No jaw, chin, collar or head** in any panel.
- [ ] The watch is on the **left** wrist only: a round, thick yellow-gold case and a gold link bracelet, the same in every panel.
- [ ] The dial is plain champagne: no numerals, no words, no crown or maker's mark.
- [ ] Black shirt cuff, charcoal sleeve, no cufflinks. Not a white cuff.
- [ ] **No rings** on either hand. Right wrist bare.
- [ ] Light skin with a faint tan, trim, late forties to fifties. No tattoos or spots.
- [ ] The phone in the bottom row is plain black with its screen dark or turned away.
- Don't make the @Victor sheet edit now. It's for Eps 31 and 33.

**Step 3. @SUVBackSeat2018.** Generate at 1024x1536, the main prompt plus the seat-height insert variant (for 24–30s). Check each:
- [ ] The street is **straight**, with a vanishing point in the upper middle and no corner.
- [ ] The yellow house, hoop, chain-link and parked cars are on the **left** of the street.
- [ ] Side-lit and warm, with the sun **not** in the rear window. A reject if the house is backlit or dark against a bright sky.
- [ ] The third row is flat, with **no headrests** blocking the glass.
- [ ] The left-of-frame headrest sits just left of the vanishing point.
- [ ] No screens, ambient light, plates, badges or stickers. The tint isn't green (or is fixable).
- [ ] The faint warm sliver is on the right of the frame (accept either side; reject only backlight).
- After choosing, move all three rows in `bible/tags.md` from "prompt ready" to "built".

**Step 4 (only if needed). @Nia17WhiteTee.** Skip it unless the Step 5 test shows the red tank. If you build it, add "small silver stud earrings only, no hoops".

### Step 5. Test generations in Seedance before the full 30s render

Apply the wording fixes in section 6 first. Then run short, cheap tests of the risky beats, each with the four Scene 1 references:

**Test A: the oner head (0–7s).** This tests Nia and the cut from Ep 1.
- [ ] Nia is outside the glass, in the white tee and cutoffs, **not the red tank**, with two thick braids and her hands empty, reaching with her right arm.
- [ ] Her face is side-lit and warm (not a silhouette). It cuts against 0:83.5: put the frames side by side.
- [ ] Dre is a soft dark shape upper left, black hoodie, nothing white at the neck.
- [ ] There's no third person in the car or on the seats.

**Test B: the rack and the eye slide (3–16s).** This tests Dre's face and blocking.
- [ ] Once he's in focus, his face matches 0:71/0:73: the same boy, curly top, no beard, not gray-blue (the colorist's reject).
- [ ] His eyes slide toward his right shoulder (to the left of the frame) **without his head turning**. He never turns to the rear glass.
- [ ] Nia passes behind his head and doesn't come out the other side. The street ends empty.
- [ ] If the oner drifts past 11s, use the fallback pickup with **@Dre17Hoodie, @Nia17 and @SUVBackSeat2018 only**.

**Test C: the hand-off (16–24s).** This tests the man, the most likely place for drift.
- [ ] **No head, face, shoulder or reflection** of the man anywhere, including in the side glass.
- [ ] The hand is **light-skinned**, adult, the left hand, with the gold watch on the left wrist, a black cuff, a charcoal sleeve and no rings.
- [ ] **Dre's lips don't move** on "No calls. No distractions." If they do, remove the quote and add the line in FCPX.
- [ ] The phone is plain, with a blank white screen. No logo, camera-bump branding or UI.
- [ ] The hand doesn't look at or turn the screen, and it leaves and doesn't come back.

**Test D: the halo insert (24–30s).** This tests Dre's hand.
- [ ] It's Dre's **left** hand on his knee, with deep brown skin, a black hoodie cuff and a **bare wrist** (no gold watch bled over from @VictorHand), no rings.
- [ ] Black jeans. The phone is face down on the middle cushion, with the halo only at the edges.
- [ ] The halo dies and comes back at the same white (about 7000K, not blue).

**Commit to the full 30s render only when all four tests pass.** Generate 2–3 full takes and choose by Tests A and B first (the cut from Ep 1 and his face). The inserts can be swapped in from the best test takes if a full take fails only there.

---

## Summary of changes requested (for the Seedance builder)

| # | Where | Change |
| --- | --- | --- |
| 1 | 19–24s | House off-screen format plus "@Dre17Hoodie's mouth stays closed and still". Cut "facing the windshield". Rewrite "no head, face, shoulder or reflection" as a positive. |
| 2 | Global light sentence and 19–24s | "dark skin tones **on the two teenagers**". The man's hand is "the grown man's **light-skinned** left hand". |
| 3 | 24–27s | "no watch" becomes "**bare wrist**". |
| 4 | Fallback pickup | References are **@Dre17Hoodie, @Nia17, @SUVBackSeat2018** (drop @VictorHand). |
| 5 | Wardrobe sentence | "no collar, shirt or jersey showing" becomes "the high closed fleece neckline covering his collarbone" (optional, Will's call). |
| 6 | Nia | "two **thick cornrow** braids", "stud earrings **only**". At 0–3s add "the girl in the white tee, outside on the street behind the car". |
| 7 | 16–19s | "buzzes against the black hoodie" becomes "buzzes on his thigh". |
| 8 | Optional | The watch "on a gold link bracelet". |

No new tags are needed. @Dre17Hoodie, @VictorHand and @SUVBackSeat2018 are already registered as "prompt ready". @Nia17WhiteTee stays unregistered unless it's used.

> **Rescripted Dec 13 (Will), from 16s on:** the phone rests screen up on Dre's LEFT thigh. Dre picks it up to answer, and the man's hand pushes Dre's hands and the phone back down. The phone is never turned face down. Revisit any cue below that assumes the flip or a face-down phone.

Visual checks for the new beat: Dre's hands reach first; the man's light-skinned hand arrives second; there's no phone flip; the screen is visible 16–22s, then glows between Dre's fingers.
