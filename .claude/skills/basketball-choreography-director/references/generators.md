# Generator notes (check before writing any prompt)

Generators change often and differ by host platform, so treat everything here as a starting point and confirm the current limits with the user or the platform's own docs. If you don't know whether a control exists, don't assume it does: write it as plain prose that works anywhere, and list the settings the user should set manually.

## What to establish first
1. **Which generator and which host** (the same model can expose different controls on different sites).
2. **Clip length** per generation, and whether the clip can be extended.
3. **References:** image references (how many, and how they're referred to: @tags, numbered images, or not named at all), start or end frames, video references, voice references.
4. **Audio:** native sound and dialogue lip-sync, or silent.
5. **Negative prompt** field: yes or no.
6. **Camera controls:** a preset menu, or prompt text only.

## What we've seen in this project (re-check before relying on it)
- **Seedance (as used for SWISH Eps 1–26):** about 30s scenes written as timecoded beats, characters and locations attached as image references and named in the prompt with @tags, dialogue in quotes for mouth movement, the audio line "no music, no score".
- **HappyWan (Alibaba):** listings describe 2–45s per pass with native audio. In SWISH it worked from prose prompts with full written character and location descriptions (no @tags), image references cropped to the needed outfit, voice references mapped by naming the speaker on each line ("in Nia's voice"), and an optional negative prompt. A full character sheet with a uniform panel caused a duplicate character in one test, so attach cropped references or a generated start frame.
- **Plain Wan 2.5:** reported elsewhere at up to 10s per clip.
- **Others (Kling, Veo, Runway, Pika and so on):** unknown for this project. Ask.

## Portable prompt rules (work on any generator)
- **Beats:** timecoded, one continuous action per beat, with the ball's state written in every beat.
- **Outcomes stated literally:** "the ball drops cleanly through the white net and falls below the rim".
- **Counts written out:** dribbles, steps, the pivot foot, and which hand.
- **Camera in plain words**, in the beat where it happens: "low tracking shot at knee height, moving alongside her".
- **Regulation hoop height, always.** Video models shrink the hoop to fit a vertical frame. Put this line in every prompt that shows a hoop: "HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle." Negative: "low rim, lowered basket, rim at head height, undersized hoop". If there's no negative field, add "the rim is never at head height".
- **Constraints as "no …" clauses** if there's no negative field: "no extra people, no logos, the ball never floats".
- **One hard action per beat.** Split a combo across beats instead of cramming it.
- **Fit the length.** If the sequence is longer than one clip, split it at a natural cut point (a release, a catch, a whip pan) and say where the FCPX cut goes.
