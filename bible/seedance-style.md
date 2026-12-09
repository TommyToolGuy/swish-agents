# Seedance prompt style guide

Rules taken from the 44 as-filmed prompts for Eps 1–22 (`reference/seedance-eps-01-22.md`). Match them exactly.

## Shape of every episode

```
### Episode NN: <Title>
**Scene 1: <Scene title>** · References: @Char, @Char, @Location
(optional) On-screen text (add in FCPX, 0–6s): ...
(optional) FCPX note: ...
<one prompt in a code block>

**Scene 2: <Scene title>** · References: ...
<one prompt in a code block>
```

## Prompt template

```
Vertical 9:16, photorealistic cinematic[, look/light: e.g. "35mm film grain, golden hour" | "cool fluorescent light" | "arena lighting, high energy"]. Location @Place[, time of day and any change from the base image]. [Optional character line when wardrobe differs from the sheet: "@Nia24 wears ..."] [0-Xs] <shot size + action>. @Char says: "Line." [X-Ys] ... [Y-30s] <final image: the hook or cliffhanger, held>.
Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only.
```

## Rules

1. **Exactly 30 seconds.** Beats are `[a-bs]`, contiguous from 0 to 30, usually 3–5 beats.
2. **Tag every on-screen character every time** they act (`@Nia24`, not "she", in the first mention of each beat). In two-woman or two-man shots, add a descriptor the first time ("@Nia24, the woman with braids"), as Ep 3 does.
3. **Dialogue in quotes** after `says:` or `@Char:`. Off-screen voices: `A man's voice on the phone, off screen: "..."`, `Announcer voice:`, `Agent's voice:`.
4. **Only live dialogue goes in the prompt.** Nia's V.O. never does, because her mouth would move. If a line was "said to herself", it is now V.O.
5. **References:** list every character tag and location tag used. Keep it to about 5 or fewer. Intercuts list both locations (Ep 7, 19).
6. **Wardrobe:** state it when it differs from the default sheet or matters for continuity (jersey numbers, the hoodie and cap disguise, the practice gear tag).
7. **The last beat is a held image** (push-in on a face, a freeze, a phone turned face down). The shot clock graphic, title card and on-screen text go in FCPX, never in Seedance.
8. **Banned in prompts:** readable text other than diegetic short words (SWISH on the ball, ON AIR, a scoreboard number), logos, license plates, real brand or team names, real people. Write "No subtitles, no text." when the shot is text-prone.
9. **Always end with the audio line, verbatim:** `Audio: no music, no score, no soundtrack. Natural ambient sound and dialogue only.`
10. **No conversation runs across the scene cut.** Scene 2 is its own moment.
11. **Camera language that has worked:** extreme close-up, slow push-in, tracking shot walking backward, handheld running, wide shot of a character alone, intercut, slow motion on the shot release, freeze on a face.
12. **Basketball action:** describe it as specific moves (crossover, step-back three, no-look pass, and-one finish through contact, fadeaway), never "plays basketball". Give a montage beat 15 seconds or more.
