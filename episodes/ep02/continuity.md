# Continuity: Episode 02 "Gone"

Checked: `episodes/ep02/script.md` (Writer B's closer pass), `writer-a-notes.md` and `writer-b-notes.md`. Sources: the locked Ep 1 cut (`locked-ep01-match-notes.md` and all 15 frames in `ref-frames/`, viewed), `reference/seedance-eps-01-22.md`, `reference/narration-eps-01-22.md` (Eps 1–6), `reference/character-sheets.md`, `reference/locations.md`, the bible, the beat sheet (rows 1, 2, 6, 7, 23, 31 and 33), the calendar, `characters-season-v2.md`, `tags.md` and `reference/new-assets/SUVBackSeat2018.md`.

**Verdict: FAIL (3 blocking)**

Scene 1 is a strong reverse of the locked Ep 1 ending. These elements are all clean: the straight street, Nia empty-handed, the black hoodie, the SUV seat and hand blocking, the hidden face, no documents and no stated reason. Three things have to be fixed before packaging and generation:
1. The "same call, both ends" edit note breaks the morning-to-night timeline.
2. The writers' recommendation to use Victor's voice would identify him on screen.
3. Two reference images that generation needs don't exist yet.

| # | Severity | Where (scene, beat) | Issue | Source that conflicts | Suggested fix |
| --- | --- | --- | --- | --- | --- |
| 1 | **BLOCKING** | "The cut" note; Sc 1 Hook line; Sc 1 24–30s; writer-b-notes change 3 | The script says the two scenes show **one call from both ends**: "Same call, both ends", "the light seems to pass through the cut", "cut … with no air between them", and the hook is answered by "her phone, ringing out". That can't happen. Scene 1 is early morning, minutes after Ep 1's freeze. Scene 2 is **that night**, after "You've been out here six hours", and Rowley is lit by one floodlight. The call that rings out at the top of Scene 2 comes hours later. The note also makes Scene 1's ending depend on Scene 2, which goes against the rule that each scene is "its own moment … its own ending". | As-filmed Ep 2 Sc 2 ("Night at @RowleyPark"; "six hours"). Bible format rule 5. The beat sheet calls the two phone openings a "deliberate **mirror**", not one call. | Reword it as a mirror across the day: his phone in the morning, hers at night. Delete "Same call, both ends", "The cut answers: her phone, ringing out" and the "light seems to pass through the cut" logic. A graphic match from glow to screen is fine as long as it reads as a jump in time; don't sell it as continuous. Let Scene 1 end on its own hook (he doesn't move; the light comes back). |
| 2 | **BLOCKING** | Writer A flag 1, which Writer B backs ("use Victor's voice, read flatter and quieter") | If the MAN is voiced with Victor's ElevenLabs voice, he can be identified by ear. Ep 2 airs first, and the audience hears Victor from Ep 7 on ("Fix it. Today."). Right after Ep 6 links the line to a shoe company, the voice would name the man about 24 episodes before the watch reveal in Ep 31 and Dre's "Last time you took my phone" in Ep 33. | Brief: the man must not be identifiable as Victor on screen. Beat sheet row 2 ("his face never shown"; the watch "turns out to be Victor's", paid off in Eps 31 and 33). Row 31's cliffhanger depends on the reveal. | Don't use Victor's stock voice for the MAN. Use a different voice or one treated so it doesn't match, and keep him off-axis, facing the windshield, as written. Will makes the final call, but the script and package shouldn't recommend Victor's voice. |
| 3 | **BLOCKING** (for generation) | Sc 1, every beat; New assets | Two references are missing. (a) The **@Victor sheet fix** (a heavy gold watch and charcoal cuff) hasn't been made, and tags.md says it must be done "before Ep 2 is generated". (b) **@Dre17 has no black hoodie**: the sheet shows the #7 jersey and a navy zip-up. Seedance will fall back to those, which goes against the locked cut (frames 0:71–0:77 show a plain black hoodie, hood down). The hoodie isn't in tags.md as built or needed. | `bible/tags.md` (sheet fix; @Dre17 default look). `characters-season-v2.md` §6. Locked frames 71s–77s. | Build the @Victor hand panel: left hand and forearm, about eight years younger, heavy gold watch, charcoal suit cuff (and note the black shirt cuff from his sheet if it shows). Add a @Dre17 black-hoodie panel or wardrobe note and register it in tags.md "Needed" (proposed name @Dre17Hoodie, or a wardrobe note on @Dre17). Don't attach the full @Victor face sheet to the Seedance prompt; use the hand panel only. |
| 4 | NOTE (fix before PACKAGE) | Sc 2 header and [0-5s], [25-30s] | It isn't "byte-for-byte as filmed". The **dialogue matches word for word** (27 words: "You've been out here six hours." / "He promised." / "People promise all kinds of things at seventeen. Your game didn't promise you nothing. Your game just shows up."). The action text was paraphrased: [0-5s] says "a call placed, ringing, unanswered … after it rings out", but the filmed text is "showing unanswered ringing from a call that has been placed … after phone rings". [25-30s] adds "Hold.", which isn't in the filmed prompt. The references line (@Nia17, @CoachRay, @RowleyPark) and the audio line are missing. Writer B's diff was against Writer A's text, not against the source. | `reference/seedance-eps-01-22.md`, Ep 2 Scene 2 | Paste the as-filmed prompt verbatim into the package, including the references and the "Audio: no music…" line. The scene isn't regenerated, so this is about record accuracy, not footage. |
| 5 | NOTE | Sc 1 header and 11–16s, "Low warm sun behind the car … glare"; same as the asset's "Light direction" | The light direction doesn't match the locked frames. In 0:67, 0:69, 0:79 and 0:80.5 the yellow house's façade and Nia's face are **front-lit**, warm and seen from the car's side, with a pale sky and no sun behind them. So the sun is on the SUV's side of the street, not out the rear window. If the sun is in the rear window, Nia and the house would be silhouetted in the hook and wouldn't match Ep 1's last close-up. The Dre window frames (0:71–0:77) are cool and soft, which fits the cool cabin. | Locked frames 67s, 69s, 79s, 80.5s, 82s, 83.5s | Keep the rear-window street warm and front-lit (sun low, ahead of or beside the car), muted by the tint. Drop "glare". If Dre needs a warm rim, take it from the curb-side window. Update the asset's light note to match. |
| 6 | NOTE | Sc 1 11–16s ("walks to the curb … the edge of the glass takes her") | The physics is still off. From a car driving straight away, the whole width of the street, curbs included, sits well inside the rear window at any distance, so a girl walking to the curb never reaches "the edge of the glass". Writer B is right that she can't drop out of the bottom of the frame, but the curb walk doesn't work either. The asset's "drifts to the curb past the edge of the glass" has the same problem. | Locked match notes (straight street, no corner). Beat sheet fallback ("falls out of frame"). | Keep "stops dead" and the turn back toward the bike. Then lose her by occlusion or haze, not at the window edge: she crouches to the bike behind the parked cars or hedge at the curb, or she shrinks into the tint and haze until the street reads empty. |
| 7 | NOTE | Sc 1 0–3s vs the @SUVBackSeat2018 blocking notes | The script and the asset disagree on Nia's size and exit. The script has her "**close**, only a few car lengths behind the bumper", then "stops dead". The asset has her "small, near the vanishing point", "slows and drifts to the curb". The hand, phone and seat blocking all agree (see the table below). | `reference/new-assets/SUVBackSeat2018.md` | Tell the Seedance builder the script wins for Nia's distance and exit, or have the location scout update the asset's @Nia17 note. The script's close start matches Ep 1's last close-up (0:83.5) better. |
| 8 | NOTE | Sc 2 (as filmed); Writer A flag 6 | Nia's wardrobe on the same day isn't confirmed. The locked morning shows her in the white fitted tee and denim cutoffs. The filmed Sc 2 prompt names no outfit, so @Nia17 probably rendered her sheet default (faded red tank, black shorts). If so, she changed between morning and night. That's possible across a day that ends with six hours on the court, but the footage hasn't been checked. | Locked frames 56s–83.5s; @Nia17 default in tags.md; as-filmed Sc 2 prompt | Will checks the filmed Sc 2 footage. As-filmed wins either way, so log whatever it shows in the bible (for example, "changed clothes before Rowley"). Change nothing in Ep 2. |
| 9 | NOTE | V.O. proposals (Sc 1 24–29s lead, "He told me, years later, he counted every one."); Ep 23 row ("he let eleven ring out") | The "eleven" and "counting" lines pull against each other. The filmed V.O. is "I called eleven times. **Then I stopped counting.**" over a call she ends **at night**, so canon says she called **eleven or more** times and the total is open. "He counted every one", together with Ep 23's "eleven", pins the count at eleven and suggests she stopped calling, which the filmed line doesn't say. Scene 1 shows only two calls, which is fine. | `reference/narration-eps-01-22.md` Ep 2 Sc 2; beat sheet row 23 | Narration agent: no line in Scene 1 should fix a total. Suggest that Ep 23 say "let every one ring out", or that the analyst note "eleven" as the number she counted. "He counted every one" is new canon (Dre told her), so list it for Will (see Bible updates). |
| 10 | NOTE | V.O. candidate at 4–10s, "He told me later he could hear me the whole block." | This contradicts the picture: the glass "swallow[s]" her voice ("we see it and don't hear it"). | Script Sc 1 3–11s | Drop it, or change it to something about the glass (for example, that he could see her mouth and not hear her). |
| 11 | NOTE | Sc 1 16–19s and 24–30s (inserts of his lap and knee) | His lower half has no wardrobe. The inserts show his thigh and knee, but the script names only the hoodie, and the locked frames show nothing below the chest. | Locked frames 71s–77s | Wardrobe stylist: set the pants (for example, dark jeans) so the inserts don't come out in gray basketball shorts from the sheet. |
| 12 | NOTE | Sc 1 19–24s (the watch); Ep 31 reveal | **Victor's watch on screen in Eps 7–22 hasn't been checked.** Those episodes were filmed from the old sheet ("expensive watch"). If the filmed Victor already wears something that reads as a heavy gold watch, sharp viewers will connect him to Ep 2 early. If it reads as something else, Ep 31's watch is a change that has to be motivated. A charcoal suit is also his everyday look from Ep 7 on, which is a strong hint, but the beat sheet approves it. | `reference/character-sheets.md` (Victor); beat sheet rows 2 and 31 | Will checks Victor's wrist in the filmed Eps 7–22. Keep the Ep 2 hand's watch unmistakable but plain (no maker's design). |
| 13 | NOTE | Format: word count | There are 32 live words (Sc 1: "Dre!" 1 + "No calls. No distractions." 4 = 5; Sc 2: 6 + 2 + 8 + 6 + 5 = 27). That's 31 clean. It's below 90–120, which Will accepted. | Bible open question: "Ep 2's live word count (about 31) … is the mixer's call" | Flagged, not decided. The count is correct as stated. |
| 14 | NOTE | Format: prompt shape | Sc 1's timecodes run 0–3, 3–11, 11–16, 16–19, 19–24, 24–30: a clean 0–30s. The audio line isn't written yet (that's the builder's job). There's no V.O. inside the scenes, and no logos, plates, real brands or real names. The phone screen is a single mid-scene insert, blank, with NIA added in FCPX. The hook is 0–3s. The cliffhanger matches the beat sheet exactly. | Bible format rules; seedance-style | Builder: end Sc 1 with the verbatim "Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only." |
| 15 | NOTE | Writer A flag 4 (orphaned V.O.) | "Did my braids twice" / "He saw me. I know he saw me." / "He never rolled that window back down" were filmed V.O. for the old Ep 2 Sc 1, which now lives in the locked Ep 1. | `reference/narration-eps-01-22.md` Ep 2 Sc 1 | Narration agent: check the locked Ep 1 mix before reusing any of them in Ep 2. |

## Checks that pass

**The match to the locked Ep 1 ending** (all 15 frames viewed):

| Element | Locked Ep 1 | Ep 2 script | Result |
| --- | --- | --- | --- |
| Street | Straight; pale yellow stucco house, hoop over the garage, chain-link, palms, power poles; no corner (0:67–0:84) | "the straight street … vanishing point"; no corner; beat sheet fallback used | OK (exit mechanics: #6) |
| Nia | White fitted tee, denim cutoffs, two long braids, studs; reaches with her **right** arm, **empty-handed** (0:80.5–0:83.5) | Same, "right arm out … hand open and empty" | OK (studs not mentioned; they won't read through the tint) |
| Red bike | Dropped on its side at the curb in front of the house (0:79–0:80.5) | "her red bike on its side in the street" | OK |
| Dre | Plain **black hoodie**, hood down, short fade with a fuller top, curb-side rear window, looks back over his right shoulder as the tint rises (0:71–0:77) | Black hoodie, hood down, curb-side rear seat; now facing front, eyes sliding back | OK (reference image missing: #3) |
| Light | Early morning, warm and low, pale peach and lavender sky, haze | "Early morning, low warm sun, soft haze" | OK, except the sun direction (#5) |
| SUV | Black, dark tint, chrome trim and sill line; the curb side is the car's right | Rear passenger (right) seat, curb side | OK |

**The SUV interior against @SUVBackSeat2018:** everything agrees.
- The camera looks back from between the front seats, so the car's right side is on the left of frame.
- Dre sits in the left-of-frame seat.
- His **left** (inboard) hand is flat on his left knee, six inches from the **middle cushion**.
- The far rear seat is empty.
- The man is in the front passenger seat, just off frame left. His **left** hand and forearm come from the near foreground on the left, over the console.
- The phone goes face down on the middle cushion.
- No documents, no screens, no badges.

The only mismatches with the asset are #5, #6 and #7.

**The man:** only the hand, heavy gold watch, charcoal cuff and left forearm are shown. "No part of his head or face is ever in frame" and "facing the windshield" are both explicit. He never looks at the screen. Nothing on screen names him, and no V.O. may describe him. There's no giveaway before Ep 6 (the reason), Ep 31 (the watch) or Ep 33 ("took my phone"), as long as #2 and #12 are handled. Victor's age works: mid-50s in 2026 puts him at about 47 in 2018, so "in his forties" holds.

**Timeline:** Sun Aug 12, 2018. Sc 1 is early morning, and Sc 2 is "that night" (as filmed). Nia (born Aug 2, 2001) is 17 and Dre (born Sept 14, 2000) is 17. Dre signed on the night of Aug 11, which fits Ep 6's "sign that night". Rowley has one floodlight, which fits the lights being paid for from fall 2018. Compton to Gardena by bike is plausible.

**Canon:** the reason isn't given (Ep 6 keeps it). "No calls. No distractions." matches Ep 6 word for word. Ep 6's "You were the only thing I'd have turned around for" is set up by "He never turns to look at it."

**Tags:** @SUVBackSeat2018 is in tags.md as needed (prompt ready). @RowleyPark is built. @Nia17 and @Dre17 are the right era. The only gap is the black-hoodie wardrobe (#3).

**Cliffhanger:** "Your game just shows up." / the shot drops through the chain net. It matches the beat sheet exactly.

## Who knows what after this episode (night of Sun Aug 12, 2018)

| Character | Knows | Doesn't know |
| --- | --- | --- |
| Nia | Dre left in a black SUV without a word and didn't come back; her calls ring out (11 or more, "then I stopped counting"); "He promised" | Why he left (Ep 6); the debt and the deal; that he saw her calls light up; that a man took his phone; who the man is (Ep 31/33 for the audience; never stated to her on screen in Eps 1–22) |
| Dre | He signed on Aug 11 (his father's debt); the man is the shoe company's fixer (Victor); Nia chased the car and is calling; he chose not to answer | What Nia does that night |
| Victor | Dre signed; he enforces "No calls. No distractions."; a call came in | Possibly who was calling: he never looks at the screen. He isn't Dre's agent yet (summer 2019) |
| Coach Ray | Nia has been out six hours over Dre's broken promise | Not shown whether he knows about the deal yet. The calendar has him agreeing to route the Rowley money in 2018, but the date he's told is **open** (see below) |
| Tasha | Nothing (not in Nia's life on screen yet) | — |
| Simone | Nothing | — |
| Audience | A man with a heavy gold watch and charcoal cuff took Dre's phone: "No calls. No distractions." Dre let her call ring out | Who the man is (hinted in Ep 6, revealed in Ep 31, confirmed in Ep 33); why Dre left (Ep 6) |

## Bible updates proposed (for Will to approve)

1. **Victor's watch is on his left wrist** (the Ep 2 hand is his left). Carry this into Eps 31 and 33 and the @Victor sheet fix.
2. **The SUV blocking for Aug 12, 2018:** Dre in the rear passenger (curb-side) seat, Victor in the front passenger seat, a hired driver, the middle cushion and the far rear seat empty, no documents in the car.
3. **@Dre17 on Aug 12, 2018:** a plain black hoodie, hood down (from the locked Ep 1). Add the wardrobe row in tags.md, plus the pants (#11).
4. **Dre's 2018 phone:** plain black, dark case, no maker's design. In the car he lets at least two of Nia's calls ring out face down.
5. **The call count:** as filmed, Nia called "eleven times. Then I stopped counting." Decide whether "eleven" is the total (Ep 23's "eleven ring out") or only the number she counted (#9).
6. **If the V.O. "He told me, years later, he counted every one" is used,** it becomes canon that Dre tells Nia this at some point (off screen or in a later episode).
7. **Nia's Scene 2 wardrobe** is whatever the filmed footage shows (#8).
8. **The MAN's voice** isn't Victor's stock voice in Ep 2 (#2), if Will agrees.

## Open bible questions this episode touches

- **"Ep 2's live word count (about 31) … is the mixer's call."** The script has 32, or 31 if "Dre!" is mixed as an effect. Flagged, not decided.
- **When Coach Ray learns about the Rowley money in 2018** isn't fixed by any source. Nothing in Ep 2 contradicts either answer. Don't let the Ep 2 narration imply he already knew that night.

---

## Stage 3 re-check (seedance + narration)

Checked: `seedance.md` (Sc 1, the optional 11–16s pickup, Sc 2) and `narration.md` against `script.md` (FINAL), `wardrobe.md`, `color.md`, my sections above, `locked-ep01-match-notes.md`, the locked Ep 1 frames in `ref-frames/` (viewed again: 56s, 61s, 63s, 67s, 69s, 71s, 75s, 77s, 79s, 80.5s, 82s, 83.5s), `bible/seedance-style.md`, `bible/tags.md`, `bible/swish-bible.md`, `bible/beat-sheet.md` (rows 2, 6, 23, 31, 33), `bible/calendar.md`, `reference/seedance-eps-01-22.md`, `reference/narration-eps-01-22.md` and `reference/new-assets/` (all three files).

**Verdict: PASS WITH NOTES** (0 blocking)

The three blocking items from my first pass are resolved: the cut is now a morning-to-night mirror in both files (#1); the MAN is cast as a different voice, never Victor's (#2); and @VictorHand and @Dre17Hoodie are written and registered in `tags.md` as needed, with prompts ready (#3; they still have to be generated before Sc 1 is, see note S3-1). Notes #4, #6, #7, #9, #10 and #11 are also resolved. #8 and #12 stay open for Will.

### Ruling: the warm sun sliver on frame right

**The builder is right. Frame right is correct; the script's "(frame left)" is wrong against the locked frames.** My own first-pass suggestion (#5, "take it from the curb-side window") is withdrawn: it had the geometry backwards.

- 0:67, 0:69, 0:79 and 0:80.5: the camera stands in the street and the yellow house's front, the garage door and Nia are lit soft and warm, with no shadow side on the façade. The façade faces the street, so the sun is on the street side of the house, i.e. across the road.
- 0:71, 0:75, 0:77: Dre at the curb-side rear window is cool, flat and unlit. No sun on him. A sun on the curb side would have put warm light on his face in those frames and the house front in shade.
- From the back seat looking back, the car's right (curb, house) is on the left of frame, so "across the street" is frame right. The sun can only reach the cabin through the far-side (frame-right) glass.
- As-filmed (the locked Ep 1) outranks the script, and the script's own governing sentence ("Light matches the locked Ep 1 frames … from the side of the street") supports the builder. The colorist (`color.md`, line 99) and the current `SUVBackSeat2018.md` (updated after `seedance.md`) agree.
- Writers: correct the script's "(frame left)" to "(frame right, the far-side window)" for the record.

### Issues

| # | Severity | Where (scene, beat) | Issue | Source that conflicts | Suggested fix |
| --- | --- | --- | --- | --- | --- |
| S3-1 | NOTE (generation gate) | Sc 1, every beat | @SUVBackSeat2018, @Dre17Hoodie and @VictorHand are registered and prompt-ready but not generated. Sc 1 can't be generated until all three exist. | `bible/tags.md` "New tags"; builder's New assets table | Generate the three images first, then Sc 1. Move the rows to built. |
| S3-2 | NOTE (fix before generating) | Sc 1 setup paragraph, last sentence | "No documents, **no screens**, no badges, no license plates anywhere" sits in the same prompt as the 16–19s beat that needs a glowing phone screen. A negated "screens" can suppress or dim the phone, which is the scene's key prop. | Sc 1 16–19s ("The screen lights up …"); my first pass meant dashboard screens | Change it to "no dashboard or seatback screens". |
| S3-3 | NOTE | Sc 1 16–19s | "The phone screen's cold white glow is the **only light source** inside the cabin" contradicts the setup's faint warm sliver through the frame-right window. | Sc 1 setup; `color.md` warm sliver | "the only bright light inside the cabin", or "the only artificial light". |
| S3-4 | NOTE (risk) | Sc 1 prompt length | The Sc 1 code block is about 6,250 characters (1,120 words). The longest as-filmed prompt is about 1,680 characters, and the average is about 640. Late beats (24–30s) may be under-weighted or truncated. | `reference/seedance-eps-01-22.md` (house shape) | Test first. If 24–30s drifts, trim the setup paragraph (the wardrobe and street lists repeat what the references carry), not the beats. |
| S3-5 | NOTE | Sc 1 19–24s | The MAN's line is the only quoted line in a beat where Dre's lower face may be in soft focus at the top of frame. Seedance can lip-sync an off-screen line onto the only visible mouth. | Style rule 4 (logic: a moving mouth reads as the speaker) | Add "the boy's mouth stays closed" to the beat. |
| S3-6 | NOTE | Sc 1 11–16s ("steps left toward the curb") | "Left" is ambiguous after "turns" (her left vs frame left). After she turns away it does mean frame left, which is correct, but a misread sends her to the empty side of the street, away from his head. | Sc 1 blocking: curb, bike and house on frame left | "steps toward the left of the frame, to the curb". |
| S3-7 | NOTE | Narration, Sc 1 16–19s (optional): "My phone was back with the bike. I'd run right past it." | (a) Logic: in locked Ep 1 (0:79–0:80.5) she drops the bike at the curb and sprints **away** from it, so she didn't run "past" it. (b) It creates canon that her phone was with the bike. The locked frames show no basket or bag, so it would have to be on the ground beside the bike. That isn't contradicted, just unseen. (c) It fits the "empty-handed" lock and explains why the call starts late, which is good. | Locked frames 0:79, 0:80.5 | If used: "My phone was back with the bike. I'd left it in the street." Or cut it; the scene plays on the closing line alone. Log canon (b) if it's used. |
| S3-8 | NOTE | Builder's New assets table (@SUVBackSeat2018 row) | Stale. It says the asset still has the sliver "on the left of the frame" and "from @Victor's corrected sheet". The asset (modified Dec 13, after `seedance.md`) already says far-side window, frame right, and @VictorHand. One leftover: the asset's tint note (line 32) has the frame-left (curb-side, shaded) chrome sill "catching a sliver of warm light". | `reference/new-assets/SUVBackSeat2018.md` | Builder: drop the row's action. Location scout: make the curb-side sill a cool glint, not warm. |
| S3-9 | NOTE | Narration "Count canon" table | Stale. Beat sheet row 23 already reads "let every one ring out", and the calendar's Aug 2018 row already reads "Calls him eleven times, then stops counting." Both recommended changes are already done. | `bible/beat-sheet.md` row 23; `bible/calendar.md` | Narration agent: mark as done. No action for Will. |
| S3-10 | NOTE | Sc 1 references (@VictorHand); builder's note "even the reference list shouldn't tie this man to Victor" | There's no bare @Victor in any prompt or reference list (it appears only in the builder's notes, as "never @Victor"). But the tag's name says Victor, which undercuts the builder's own reason. Nothing reaches the audience, but any public BTS, package share or prompt leak before Ep 31 would spoil the reveal. | `tags.md` (tags are never renamed) | Keep the tag. Treat `PACKAGE.md` and the asset files as confidential until Ep 31 airs. |
| S3-11 | NOTE | Sc 1 19–24s (black shirt cuff + charcoal sleeve) | The beat sheet approves "a charcoal cuff". The package adds a **black shirt cuff**, which is Victor's exact sheet look from Ep 7 on ("charcoal suit with a black shirt"). Together with the gold watch, that's two clues on one wrist. It doesn't identify him, but it's a stronger hint than the beat sheet asked for. It ties into open #12 (Victor's wrist in the filmed Eps 7–22). | `tags.md` @Victor; beat sheet row 2 | Will's call. If the hint should be softer, use a white or pale gray shirt cuff in Ep 2 (2018 Victor wasn't yet in his 2026 uniform). Otherwise keep it. |
| S3-12 | NOTE | Optional fallback pickup | It's a 0–5s prompt, not a 30s scene. That's fine as a labelled FCPX pickup outside the scene, and it ends with the audio line verbatim. Not a rule break. | Style rule 1 | None. Keep it labelled as a pickup. |
| S3-13 | NOTE (carried) | #8, #12 | Nia's Sc 2 wardrobe isn't confirmed (as-filmed wins). Note that `wardrobe.md`'s Sc 2 pickup line assumes the morning tee, which is valid only if the footage shows it. Victor's wrist in the filmed Eps 7–22 is still unchecked. | First-pass #8 and #12 | Will checks the footage. |

### Checks that pass

**Format (Sc 1):**
- Beats are 0–3, 3–7, 7–11, 11–16, 16–19, 19–24, 24–27 and 27–30: contiguous and exactly 30s. The 11s fallback point stays a beat boundary.
- The hook lands at 0–3s.
- The last beat is a held image (the hand and the returning light).
- "No subtitles, no text." is present, and the audio line is the last line, verbatim.

**Format (Sc 2):** byte-identical. The code block (both lines) diffed against `reference/seedance-eps-01-22.md` lines 106–107 with zero differences. The references line matches (@Nia17, @CoachRay, @RowleyPark); only Markdown bold was added to the header.

**Tags:**
- Every tag is tagged on first mention in the setup and in every beat: @Dre17Hoodie, @Nia17 and @VictorHand in Sc 1; @Nia17 and @CoachRay in Sc 2.
- The two-male beat (19–24s) has descriptors ("the boy in the black hoodie", "the man's left hand").
- The reference lists match the tags used, and all of them are in `tags.md`.
- **No @Dre17 and no @Victor in any prompt or reference list.**

**No V.O. in the prompts:** none of the V.O. lines appear in any code block. Nia's "Dre!" is described as a mouth shouting and a faint muffled cry, not as quoted dialogue. It's laid in post from the locked Ep 1 take, as `narration.md` says, which is right.

**Every beat against the script:**
- The close start a few car lengths back, the recession, the rack focus, and the eye slide toward his right shoulder (frame left, which is correct: he faces the lens, and it matches his look-back over the right shoulder in 0:71–0:75).
- The stop, and the exit behind his head into the parked cars and haze.
- The phone lights **only after** she's gone.
- The hand lifts it without turning it, sets it face down on the middle cushion, delivers the line and withdraws.
- The fingertip lift, the halo dies, and the light returns.

**The straight street:** "a straight residential street … vanishing point". No corner, per the beat sheet fallback and the match notes.

**Nia:**
- **Empty-handed** ("hand open and empty", "her hands empty").
- White tee, light-wash cutoffs, two braids and silver studs, matching 0:56–0:83.5.
- She reaches with her right arm, matching 0:83.5, where her reaching arm is frame left from the car's side.

**Dre:** a plain **black hoodie**, hood down, nothing at the neck, matching 0:71–0:77. Short fade with a fuller curly top. Black jeans (wardrobe's choice, within the script's "plain dark pants"). Left (inboard) hand on his knee. No jewelry, so his bare wrist faces the gold watch.

**The man:**
- Left hand and forearm only, from frame left over the console, which is correct for the front passenger seat with the camera looking back.
- "No head, face, shoulder or reflection of him in any glass."
- Off screen, facing the windshield.
- Voice: a one-off MAN_EP02, explicitly **not** Victor's. The narration's casting brief avoids every recurring-voice marker, including Victor's "clipped, polished".
- He never sees the screen.
- Nothing on screen or in V.O. names or describes him.

**The phone screen is blank:** "a blank glowing white rectangle with no text, no name, no numbers and no icons". NIA is added in FCPX at 16–19s only. Nothing goes on the face-down phone. (See S3-2 for the one wording risk.)

**Narration against the as-filmed lines:**
- Sc 2 V.O. is verbatim: "I called eleven times. Then I stopped counting." / "So I did what my daddy said. I showed up. For eight years, I showed up." Splitting the last line onto the snap and over black is edit-only and changes no words.
- The Sc 1 closing line, "He told me, years later, he counted every one.", names no total, so eleven-or-more stays open. It hands off to "Then I stopped counting." It gives no reason for his leaving (Ep 6 keeps it) and doesn't point at the man.
- "He told me … later" echoes the filmed Ep 20 V.O. ("He told me that, later"), so it's in her voice.
- The proposed home for that conversation is Ep 13's desert talk, after Ep 6, which fits the filmed "I saw your face through that car window".
- 0–16s and 27–30s stay clean.
- No line reveals anything before Ep 6.
- The old Ep 2 Sc 1 V.O. is routed to Ep 1 and none of it repeats in Ep 2.

**Word count:** live dialogue is unchanged at 32 (31 clean). Sc 1 V.O. is 9 words, or 21 with the optional line. It's below 90–120, which Will accepted; the bible's open question on the count is flagged, not decided.

**FCPX notes against the locked Ep 1 ending:**
- Ep 1 freezes on the handheld close-up of Nia reaching (0:83.5; palms in 0:82), then the end card ("Swish · EPISODE 2 …"). Ep 2 opens cold on the reverse, with no Previously, title or super, which is right for the same minute.
- The match targets (her skin hue 1–1.5 stops under, same hues, same grain, Dre matched to 0:71/0:73) agree with the frames and `color.md`.
- The Sc 1 → Sc 2 hard cut reads as a jump in time.
- The title card goes over black after the net's snap, per bible "Cut on an unanswered question, then the title card", followed by an end card in Ep 1's format pointing to Ep 3.
- Graphics are in FCPX, never Seedance.

**Canon and timeline:**
- Sun Aug 12, 2018, morning, then night. Dre (17) and Nia (17).
- "No calls. No distractions." matches the beat sheet's Ep 6 echo.
- No documents in frame (he signed the night before).
- No logos, plates, real brands or real names anywhere.

### Who knows what

No change from my first-pass table. One addition if the closing V.O. is used: **Nia** (at some point after Ep 6, proposed Ep 13) learns from Dre that he counted every call.

### Bible updates proposed (for Will)

1. **Sun side for the Aug 12, 2018 street:** the sun is across the street from Dre's house (on the driver's side of the parked SUV). The house front is lit, and the curb-side cabin is in shade. Correct the script's "(frame left)" to frame right.
2. If the optional V.O. is used, it becomes canon that Nia's phone was left with her bike that morning (S3-7).
3. Confirm, or soften, Victor's 2018 shirt cuff (black vs pale) (S3-11).
4. Carried: #5 (the call count is now settled in the beat sheet and calendar), #6 (Dre tells her he counted, proposed Ep 13), #7 and #8.
