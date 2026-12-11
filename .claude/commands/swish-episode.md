---
description: Build a full Swish episode package (writers' loop → prompts → sound/color/wardrobe → marketing) for one or more episode numbers, e.g. /swish-episode 23 or /swish-episode 23-25
argument-hint: <episode number or range>
---

Build the Swish episode package for: **$ARGUMENTS**

For a range, run each episode in order, finishing one before starting the next, because each episode reads the one before it. Work in `episodes/epNN/` (zero-padded, for example `ep23`). Call the subagents by name with the Agent tool, give each the episode number and folder, and wait for each stage that a later stage depends on.

## Stage 1: Writers' loop (at most 3 rounds)
1. `swish-writer-lead`: DRAFT `script.md` from the episode's row in `bible/beat-sheet.md`.
2. `swish-writer-closer`: revise `script.md` and write `writer-b-notes.md`.
3. In parallel: `swish-story-analyst` writes `analyst.md`, and `swish-continuity-checker` writes `continuity.md`.
4. If the analyst verdict is **PASS** and continuity has **no BLOCKING** issues, go to step 5. Otherwise send the notes back to `swish-writer-closer` (round 2), then re-review. Stop after round 3 even if it hasn't passed, and flag it.
5. `swish-writer-lead`: RECONCILE into the final `script.md`.

## Stage 2: Department prep (in parallel)
`swish-basketball-choreographer` (choreography.md, whenever the script has basketball action), `swish-voice-narration` (narration.md), `swish-wardrobe-stylist` (wardrobe.md), `swish-location-scout` (only if the script lists new locations), and `swish-colorist` (color.md).

## Stage 3: Prompts
1. `swish-seedance-builder` writes `seedance.md`.
2. In parallel: `swish-visual-consistency` (visual.md, plus any new character sheets), and `swish-continuity-checker` re-run on `seedance.md` and `narration.md` (appending to `continuity.md`). Fix blocking issues with the builder once.

## Stage 4: Sound (in order)
`swish-music-supervisor` (music.md), then `swish-foley-artist` (foley.md), then `swish-sound-designer` (sound.md).

## Stage 5: Marketing and package
1. `swish-marketing` writes `marketing.md`.
2. You (the main session) assemble `episodes/epNN/PACKAGE.md`: the final script, the Seedance prompts (in the doc's exact format, ready to paste into "Swish — Beat Sheet & Scripts"), the narration tables (ready to paste into "Swish — Nia's Narration"), new assets needed, and one-paragraph summaries of the wardrobe, color, music, sound and foley plans.
3. Report to Will: the analyst score, the number of loop rounds, any unresolved continuity issues, proposed bible updates (don't apply them without approval), and the new assets to generate.

Never edit the Google or Claude Docs directly. Will pastes from PACKAGE.md after review.
