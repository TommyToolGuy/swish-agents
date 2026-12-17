# QC checklist for generated basketball clips

Extract frames first (`scripts/extract_frames.sh`): 4–8 fps across the clip, and 24 fps around each key moment. Look at the frames. Report each item as PASS, FAIL or N/A, with the timestamp and what you saw.

| # | Check | Fail looks like | Usual fix |
| --- | --- | --- | --- |
| 1 | Correct number of limbs and hands | A third hand on a crossover, merged fingers, a leg swap mid-stride | Simplify the beat (one move per beat), add "two arms, two hands" to the negatives, shorten the move |
| 2 | Consistent identity | Face, hair, build or skin tone drift; wardrobe changes; duplicate characters | Crop references to the face and outfit, use a start frame, add "no duplicates", shorten the clip |
| 3 | Correct possession | The wrong player has the ball; the ball appears in two places | Name the holder and hand in every beat |
| 4 | No teleporting ball | The ball jumps hands or positions between frames | Describe the ball's path ("crosses low in front of her shins"); slow the move |
| 5 | No foot sliding | Feet glide without steps; direction changes without a plant | Write the step sequence and the plant foot; use lower speed or a tighter shot |
| 6 | Realistic hand placement | Palm under the ball mid-dribble (carry); hands not touching the ball | "Hand on top of the ball on every dribble, fingertip pads" |
| 7 | Correct shooting form | Two-hand push, thumb flick, elbow out, no follow-through | Describe the set point, release and held follow-through; one shooting hand |
| 8 | Correct defensive positioning | The defender stands flat, crosses their feet, or is out of frame when they should contest | Give the defender's stance and reaction per beat |
| 9 | Continuous movement | Jump cuts inside a "continuous" shot, frozen frames, morphing | Fewer beats per clip; cut in the edit on a release or whip pan |
| 10 | Correct basket interaction | The ball passes through the rim or backboard; the net doesn't react; the rim floats | "The ball drops through the white net; the net swells and swishes" |
| 11 | Actual make when requested | The ball misses, vanishes near the rim, or the shot cuts away early | State the make literally and hold the shot until the ball falls below the rim |
| 12 | Travel, carry or double dribble | Extra steps after the gather, a two-hand touch, then a dribble | Count the steps after the gather in the prompt |
| 13 | Logos and text | Brand marks, league patches, readable text | A "no logos" clause, plain wardrobe in the references, a blur mask in the edit |
| 14 | Physics | Wrong ball size, a ball that doesn't bounce, wrong arc | Name the arc ("high arc, visible backspin"); add scale references in frame |

**Report format:**

| Check | Result | Time | What I saw | Fix |
| --- | --- | --- | --- | --- |

End with a verdict:
- **Usable as is.**
- **Usable with an edit fix** (say which).
- **Regenerate** (give the revised prompt).

**Hoop height (Will, Dec 17).** The rim reads as 10 feet in every shot: well above standing players' heads, a standing player's raised hand about two feet short of it, and the net bottom (about 8.5 feet) above a 6'5" player's head by a clear margin. A rim at or near head height fails; reshoot with the hoop-height line and a lower camera.
