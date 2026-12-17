# Swish: agent workspace

Writers' room and production agents for **Swish**, a 40-episode vertical (9:16) micro drama of about 60 seconds per episode. The pipeline: GPT Image (character sheets and @Location images), then Seedance (two 30-second prompts per episode), then ElevenLabs (dialogue and Nia's V.O.), then FCPX.

Episodes 1–22 are done (see `reference/`). Episodes 23–40 need scripts, prompts and narration.

## Layout
- `bible/`: canon and house style. `swish-bible.md` is the source of truth; `beat-sheet.md` is the approved beat sheet. Also `characters-season-v2.md`, `calendar.md`, `tags.md`, `seedance-style.md`, `narration-guide.md`, `creative-direction.md`, `creative-references.md`, and `look-bible.md` (created by the colorist).
- `reference/`: verbatim copies of the as-filmed Eps 1–22 prompts, the narration, character sheets, locations and the trailer. Agents put new asset prompts in `reference/new-assets/`.
- `GENERATION-QUEUE.md`: every image and video prompt ready to generate, with tags, in order.
- `episodes/epNN/`: one folder per episode. Every agent writes its own file there. `PACKAGE.md` is the paste-ready result.
- `.claude/agents/`: the 15 subagents. `.claude/commands/swish-episode.md` runs the whole pipeline.

## Agents
| Stage | Agent | Writes |
| --- | --- | --- |
| Writers' loop | swish-writer-lead (Writer A: draft and reconcile) | script.md, writer-a-notes.md |
| Writers' loop | swish-writer-closer (Writer B: voice, hooks, cliffhangers, punch-up) | script.md, writer-b-notes.md |
| Gate | swish-story-analyst | analyst.md, season-tracker.md |
| Gate | swish-continuity-checker | continuity.md |
| Prep | swish-basketball-choreographer | choreography.md |
| Prep | swish-voice-narration | narration.md |
| Prep | swish-wardrobe-stylist (WNBA and NBA fashion) | wardrobe.md |
| Prep | swish-location-scout | reference/new-assets/@Tag.md |
| Prep | swish-colorist | color.md, bible/look-bible.md |
| Prompts | swish-seedance-builder | seedance.md |
| Prompts | swish-visual-consistency | visual.md, new character sheets |
| Sound | swish-music-supervisor | music.md, music-motifs.md |
| Sound | swish-foley-artist | foley.md |
| Sound | swish-sound-designer | sound.md |
| Release | swish-marketing | marketing.md |

## Usage
- Whole pipeline: `/swish-episode 23` or `/swish-episode 23-25`.
- One agent: "Use swish-writer-closer to punch up Ep 24's dialogue", or "Have the location scout design @HospitalRoom".

## Rules for every session
- **Creative bar:** `bible/creative-direction.md` is Will's brief: Hollywood-level storytelling, professional-level basketball, authentic street culture, a premium vertical look. Every agent reads it.
- As-filmed episodes beat the bible; the bible beats the beat sheet. Agents **propose** bible changes; Will approves them.
- The title is **SWISH**. "Shot Clock" is only Ep 38's title and the graphic motif.
- No real people, brands, logos or license plates in any prompt.
- **Regulation hoop height** in every basketball prompt: the rim is 10 feet, clearly above every player's head (line and negative in `bible/seedance-style.md` rule 19).
- Never write to the Swish docs directly. Will pastes from `PACKAGE.md`.
- The reference music in `refs/music/` is for taste only, not cleared for use.
