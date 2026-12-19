# Basketball Move Library · index

Built with the basketball-choreography-director skill (Workflow 1) from two user-supplied highlight files, Dec 15 2026. Records are never overwritten; revisions get `-v2`.

- `moves/`: moves seen clearly enough to animate (status **observed**).
- `moves/pending/`: moves with an unresolved detail (status **needs-inspection**); don't animate these until they're re-checked.
- `plays/`: one record per highlight play, chaining its moves.
- `characters/`: per-character move sets mapped from the library (`dre.md`).

## Moves

| ID | Name | Category | Status | Source | Timestamp |
| --- | --- | --- | --- | --- | --- |
| M-0001 | Stationary low rhythm handle | ball-handling | observed | Ant Edwards.mov #10 | replay 0:10.2–0:10.8 |
| M-0002 | Drive into contact, ball recovered back to the strong side | ball-handling / change of direction | needs-inspection | Ant Edwards.mov #10 | replay 0:11.1–0:12.1 (30 fps window 0:11.3–0:12.17) |
| M-0003 | Mid-range pull-up jumper over a late contest | shooting | observed | Ant Edwards.mov #10 | replay 0:12.2–0:13.2; make confirmed by scoreboard |
| M-0004 | Backcourt crossover vs pressure | ball-handling | observed | Ant Edwards.mov #9 | overhead replay 0:25.75–0:26.75 |
| M-0005 | Full-court speed push | transition | observed | Ant Edwards.mov #9 | overhead replay 0:26.75–0:28.5 |
| M-0006 | Drive and dunk in traffic | finishing / dunk | observed | Ant Edwards.mov #9 | overhead 0:28.5–0:31.0; baseline angle 0:32.0–0:34.25 |
| M-0007 | Chase-down block on a layup | defense / block | observed | Ant Edwards.mov #8 | overhead replay 0:45.4–0:48.4; baseline angle 0:50.6–0:53.0 |
| M-0008 | Help-side contest at the rim | defense / block-or-contest | needs-inspection | Ant Edwards.mov #7 | replay 1:04.25–1:11.75; baseline angle 1:12.5–1:17 |
| M-0009 | Drive through traffic, defender falls; finish | ball-handling / finishing | needs-inspection | Ant Edwards.mov #6 | replays 1:32.8–1:35.6, 1:37.6–1:41.6, 1:42.8–1:49.4 |
| M-0010 | Transition alley-oop catch and one-hand dunk | finishing / alley-oop | observed | Ant Edwards.mov #5 | overhead replay 1:59.3–2:04.9; baseline angle 2:05.3–2:08.3 |
| M-0011 | Face-up spin | footwork / post | observed | Ant Edwards.mov #4 | replays 2:08.8–2:09.5 and 2:23.2–2:24.5 |
| M-0012 | Pump fakes (defender leaves his feet) | fake | observed | Ant Edwards.mov #4 | replays 2:11.2–2:11.8 and 2:24.8, 2:26.5–2:27.2 |
| M-0013 | Mid-range jumper after fakes | shooting | observed | Ant Edwards.mov #4 | replay 2:27.5–2:29.7 |
| M-0014 | Self alley-oop off the backboard | finishing / dunk | observed | Ant Edwards.mov #3 | replays 2:41.6–2:45.1 and 2:51.6–2:54.5 |
| M-0015 | End-of-game contest at the rim | defense | needs-inspection | Ant Edwards.mov #2 | replay 3:14.7–3:22.3 |
| M-0016 | Wing drive and poster dunk over a contesting defender | finishing / dunk | observed | Ant Edwards.mov #1 | replays 3:33.4–3:41.8 and 3:43.0–3:46.8 |
| M-0017 | Finish at the rim off a scramble | finishing | needs-inspection | Ja Morant.mov #10 | live only 0:06.4–0:07.4 |
| M-0018 | Wing crossover / hesitation into the drive | ball-handling | observed | Ja Morant.mov #9 | replays 0:22.0–0:23.8 and 0:27.5–0:29.2 |
| M-0019 | Poster dunk over a help big | finishing / dunk | observed | Ja Morant.mov #9 | replays 0:24.0–0:26.1 and 0:30.6–0:33.2 |
| M-0020 | Transition alley-oop finish | finishing / alley-oop | observed | Ja Morant.mov #8 | replays 0:45.0–0:49.0 and overhead 0:51.0–0:54.0 |
| M-0021 | Low crossover to beat the on-ball defender | ball-handling | observed | Ja Morant.mov #7 | replay 1:05.5–1:06.5 |
| M-0022 | Baseline drive and high-arc finish | finishing / floater-scoop | observed | Ja Morant.mov #7 | replay 1:06.5–1:10.5 |
| M-0023 | On-ball steal | defense / steal | needs-inspection | Ja Morant.mov #6 | replay 1:23.75–1:27.0 |
| M-0024 | Breakaway dunk | finishing / dunk | observed | Ja Morant.mov #6 | replays 1:27.0–1:30.0 and 1:31.25–1:34.5 |
| M-0025 | Half-court alley-oop finish | finishing / alley-oop | observed | Ja Morant.mov #5 | replays 1:47.0–1:51.0 and overhead 1:52.5–1:55.25 |
| M-0026 | Drive and in-air adjustment finish | finishing | needs-inspection | Ja Morant.mov #4 | overhead 2:08.5–2:11.75; side angle 2:12.25–2:15.25 |
| M-0027 | Catch-and-dunk off a teammate's shot or lob | finishing | observed | Ja Morant.mov #3 | replays 2:26.25–2:30.5 and 2:31.5–2:36.5 |
| M-0028 | Self-lob and finish | finishing | needs-inspection | Ja Morant.mov #2 | replays 2:45.5–2:48.5 and 2:50.75–2:55.25 |
| M-0029 | Baseline drive through traffic and finish over a shot-blocker | finishing / dunk | observed | Ja Morant.mov #1 | replays 3:08.5–3:11.9, 3:13.0–3:16.8 and 3:17.9–3:19.9 |
| M-0030 | Wide-stance between-the-legs combo handle | ball-handling | observed | kyrie.mov clip 1 | 0:01.6–0:08.5 (15 fps close-up 0:07.4–0:08.7) |
| M-0031 | Change of direction that drops the defender | ball-handling / change of direction | observed | kyrie.mov clip 1 | 0:08.47–0:09.33 (15 fps close-up) |
| M-0032 | Split between two defenders on the drive | ball-handling / drive | needs-inspection | kyrie.mov clip 2 | 0:12.07–0:17.4 |
| M-0033 | Drive left into a step-back pull-up over a close contest | shooting / step-back | observed | kyrie.mov clip 3 | 0:20.8–0:22.53 (15 fps close-up) |
| M-0034 | Open-court handle into a drive through traffic | transition / drive | needs-inspection | kyrie.mov clip 4 | 0:24.4–0:31.07 |
| M-0035 | Top-of-key drive, second move around help, short shot | drive / finishing | needs-inspection | kyrie.mov clip 5 | 0:31.4–0:39.0 |
| M-0036 | Transition push, very low crossover, lane drive | ball-handling / drive | needs-inspection | kyrie.mov clip 6 | 0:39.4–0:45.57 |
| M-0037 | Top-of-key hesitation, change of direction, layup attempt | ball-handling / drive | needs-inspection | kyrie.mov clip 7 | 0:45.9–0:51.57 |
| M-0038 | Folded hesitation, right-foot jab steps into a wide straddle, lunge-and-go right | ball-handling / jab / change of pace | observed | 2f549436-Kyrie_and_Hesi.mov | 0:02.2–0:05.45 (60 fps feet crop 0:04.75–0:05.55) |
| M-0039 | Hip-hold hesitation, rocker step, push-dribble burst | ball-handling / change of pace / first step | observed | e704854e-Austin_Rivers.mov | 0:02.8–0:04.17 (30 fps feet crop 0:03.1–0:03.85); clip ends before any shot |

## Plays

| ID | Name | Type | Status | Moves |
| --- | --- | --- | --- | --- |
| P-0001 | Iso: rhythm handle → drive into contact → recovery → pull-up jumper | isolation | observed (M-0002 pending) | M-0001 → M-0002 → M-0003 |
| P-0002 | Backcourt crossover → full-court push → dunk in traffic | transition | observed | M-0004 → M-0005 → M-0006 |
| P-0003 | Chase-down block | defensive contest | observed | M-0007 |
| P-0004 | Help-side rim contest | defensive contest | needs-inspection | M-0008 |
| P-0005 | Drive through traffic → finish | scoring play | needs-inspection | M-0009 |
| P-0006 | Transition alley-oop | fast break | observed | M-0010 |
| P-0007 | Elbow iso: spin → pump fakes → mid-range jumper | isolation | observed | M-0011 → M-0012 → M-0013 |
| P-0008 | Shot fake → self alley-oop off the glass | scoring play | observed | M-0014 |
| P-0009 | End-of-game rim contest | defensive contest | needs-inspection | M-0015 |
| P-0010 | Wing drive → poster dunk | scoring play | observed | M-0016 |
| P-0011 | Finish at the rim off a scramble | scoring play | needs-inspection | M-0017 |
| P-0012 | Wing crossover → poster dunk | isolation | observed | M-0018 → M-0019 |
| P-0013 | Transition alley-oop | fast break | observed | M-0020 |
| P-0014 | Wing crossover → baseline drive → high-arc finish | isolation | observed | M-0021 → M-0022 |
| P-0015 | Steal → breakaway dunk | transition | observed (M-0023 pending) | M-0023 → M-0024 |
| P-0016 | Half-court alley-oop | scoring play | observed | M-0025 |
| P-0017 | Drive → in-air adjustment finish | scoring play | needs-inspection | M-0026 |
| P-0018 | Teammate shot/lob → catch-and-dunk | scoring play | observed | M-0027 |
| P-0019 | Self-lob → finish | scoring play | needs-inspection | M-0028 |
| P-0020 | Baseline drive through traffic → finish over shot-blocker | scoring play | observed | M-0029 |
| P-0021 | Wide-stance combo handle → change of direction, defender falls | isolation | observed | M-0030 → M-0031 |
| P-0022 | Hesitations → split two defenders → drive | isolation | needs-inspection | M-0032 |
| P-0023 | Drive left → step-back pull-up over a contest | isolation | observed | M-0033 |
| P-0024 | Transition handle → drive through traffic | transition | needs-inspection | M-0034 |
| P-0025 | Top drive → second move → short shot | scoring play | needs-inspection | M-0035 |
| P-0026 | Transition push → very low crossover → lane drive | transition | needs-inspection | M-0036 |
| P-0027 | Hesitations → change of direction → layup attempt | isolation | needs-inspection | M-0037 |
| P-0028 | Catch → folded hesitation → right-foot jabs and straddle → lunge-and-go → drive → high right-hand floater (make) | isolation | observed | M-0038 → [INFERRED] drive → [INFERRED] floater |
