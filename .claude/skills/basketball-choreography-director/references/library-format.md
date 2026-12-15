# Library record formats

Two collections: **moves** (`M-####`) and **plays** (combos `C-####`, full sequences `P-####`). One Markdown file per record, named `<ID>-<short-slug>.md`, plus an `INDEX.md` table per library. IDs never get reused. A revision is saved as `<ID>-v2` and the INDEX notes which version is current. Don't overwrite a record without the user's approval.

## Move record

```markdown
# M-0001 · Low crossover into hesitation

Move ID: M-0001
Move Name: Low crossover into hesitation
Category: ball-handling / change of pace
Source Video: <file name or URL> (real player may be named here; never in prompts)
Timestamp: 0:12.4–0:13.6
Description: One-sentence summary of the move and its purpose.
Footwork: Step sequence, plant foot, pivot foot, step length; e.g. "R-L chop, plants L outside his frame, push-off L into R first step" [VERIFIED 0:13.1]
Ball Control: Hand, height, contact point, dribble count and rhythm; e.g. "cross R→L below the knee, ball on fingertip pads, 1 cross + 1 soft hesi dribble" [VERIFIED]
Body Mechanics: Hip height, shoulder sell, head, center of gravity, weight transfer, acceleration/deceleration [VERIFIED/INFERRED tags per claim]
Defender Reaction: Stance, bite, recovery; e.g. "weight shifts R on the cross, lifts on the hesi, late hip-turn" [VERIFIED]
Timing: Beat-by-beat with frame times or counts; e.g. "cross 0.25s, hesi hold 0.4s, burst 0.3s"
Shooting Mechanics: n/a, or set point / release / follow-through / guide hand
Outcome: e.g. "beats defender by a step; no shot in clip"
Animation Instructions: How a generator should perform it, as plain movement language (no player names); include the ball's state in every beat.
Camera Instructions: Best angle to read it (e.g. low frontal at knee height, 35mm; handle stays in frame).
Negative Prompts: e.g. "ball floating between hands, third hand, feet sliding, palm under ball, travel"
Verification Status: observed | adapted | verified-on-screen (<generator, settings, date>) | failed-on-screen (<what broke>)
Evidence Notes: Which claims are [VERIFIED] (frame + timestamp), [INFERRED] (gap filled with standard technique) or [ADAPTED] (changed for character/story).
```

## Play record (combo or full sequence)

```markdown
# P-0001 · High pick-and-roll, pocket pass, lob

Play ID: P-0001  (C-#### for combos)
Play Name:
Type: combo | isolation | one-on-one | pick-and-roll | fast break | defensive contest | rebound | transition | scoring play
Moves Used: M-0001 → M-0004 → M-0009 (in order; [INFERRED] for moves not in the library)
Players: roles (ball handler, screener, on-ball defender, help) and, in production, the character mapped to each
Situation: score/clock if relevant, defense (man/switch/drop/hedge), spacing (court zones)
Sequence: numbered beats, each with offense action + defense reaction + ball state (holder, hand, location)
Transitions: exit state → entry state for every joint between moves
Timing: per beat and total
Outcome:
Camera Instructions:
Ball Physics:
Negative Prompts:
Verification Status: observed | adapted | verified-on-screen (...) | failed-on-screen (...)
Evidence Notes:
```

## INDEX.md

```markdown
| ID | Name | Category / Type | Status | Current version | Source |
| --- | --- | --- | --- | --- | --- |
| M-0001 | Low crossover into hesitation | ball-handling | observed | M-0001 | ref_clip_03.mp4 0:12 |
```
