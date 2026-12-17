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

## Premium cinematography and basketball (from `bible/creative-direction.md`)

13. **Every beat names a camera idea:** a low-angle tracking shot, a slow controlled push-in, an intimate close-up with shallow depth of field, handheld street-level (Rowley Park), or a steady crane. Add the motivated light ("single floodlight from above", "arena LEDs with haze", "golden hour backlight").
14. **Compose for vertical:** use the height of the frame (the shooter below, the rim above; the full arc of the ball), put foreground elements in front for depth (fence, net, shoulder), and fill the frame with faces in close-ups.
15. **Choreograph possessions mechanically.** Spell out the steps of each move: "@Nia24 sizes up the defender with two low between-the-legs dribbles, hesitates at the elbow, crosses hard to her left, plants on her inside foot and rises into a pull-up jumper with a high release and a held follow-through; the defender closes out late with a hand up." Include the defender's believable reaction.
16. **One possession per beat,** 6–10 seconds, continuous. Let it play without cuts. Mark slow motion on one moment only (the release, the swish or the look).
17. **No real-person, film or brand names in prompts.** Translate the references into moves, camera and light.
18. **Use the basketball choreographer's notes** in `episodes/epNN/choreography.md` word for word when they exist.
19. **Regulation hoop height in every basketball shot (Will, Dec 17).** Generators shrink the hoop to fit a 9:16 frame (Ep 4's swat clip put the net at head height). Every prompt with a hoop in it carries this line, word for word: "HOOP HEIGHT: every basketball hoop is regulation height, the rim exactly 10 feet above the floor, clearly high above every player's head; a standing player's raised hand stays about two feet below the rim, and only a jumping player reaches it. Keep this scale in every shot and camera angle." Add "low rim, lowered basket, rim at head height, undersized hoop" to the negative prompt. Prefer camera heights below the rim (knee or waist, looking up) for drives and dunks; a camera level with the rim hides how high it is.
