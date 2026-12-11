# Episode 1: replace the "Nia's eyes" shot

**Problem shot:** the full cut runs 0:28.8–0:32.8 (4 seconds). It's a close-up of @Nia17 smiling at Dre during the rooftop banter. Her eyes don't converge, so she reads as cross-eyed.

**Second problem in the same spot:** an eyeline mismatch. In the Dre close-ups on either side (0:27–0:28.8 and 0:32.8–0:36), Dre looks toward **screen left**. Nia also looks screen left, so they don't seem to be looking at each other. For a correct shot/reverse-shot, **Nia must look toward screen right.** See `eyeline-before.png`, which shows Dre, Nia and Dre in cut order.

Everything else in Episode 1 stays as cut.

## Option A: a straight replacement close-up (recommended)

Generate at 5 seconds and trim to 4.0 in FCPX, using the steadiest stretch (usually seconds 0.5–4.5).

**References:** @Nia17. As a first frame, also attach a still of Nia from the wide rooftop shot at 0:12–0:20, so lighting and braids match.

```
Vertical 9:16, photorealistic cinematic, 35mm film grain, golden hour backlight, shallow depth of field. Location @Rooftop at sunset, the sky behind her glowing orange to pink, softly out of focus. Character: the teenage girl from @Nia17, two long thick braids with a center part, small silver stud earrings, faded red tank top.
[0-5s] Locked-off intimate close-up, framed from the collarbones up, her face in the upper-middle of the vertical frame. She sits on the parapet, her body angled slightly toward screen right. She looks toward screen right at the boy beside her, just off camera. Both eyes look at the same point, parallel and naturally aligned, focused, with relaxed lids and soft catchlights from the setting sun. A slow, teasing smile spreads across her face, then she gives a small single nod and a quick blink. The camera holds still. Her head moves very little.
No dialogue. No subtitles, no text.
Audio: no music, no score, no soundtrack. Natural ambient sound only: light wind.
```

**Why this wording:** "both eyes look at the same point, parallel and naturally aligned" plus a specific, single gaze target ("the boy beside her, just off camera") is the most reliable way to stop the eyes drifting apart. A sideways glance to the edge of frame, as in the original, is what usually produces crossed eyes. A gentler three-quarter eyeline with her body turned toward him avoids the extreme eye position. "Locked-off" and "head moves very little" stop the model inventing head turns, which also cause eye drift.

**Checks before you cut it in:**
- [ ] She looks **screen right**, the opposite direction to Dre in the shots on either side.
- [ ] Her eyes are aligned in every frame. Scrub at 25% speed, because drift often happens mid-blink.
- [ ] The braid count, the center part, the earrings and the red tank match the shots on either side.
- [ ] The color matches the neighboring Dre close-ups (warm golden backlight, same grain). Apply the same FCPX grade.

## Option B: if the eyes keep failing

Generate an **over-the-shoulder** shot instead: from behind Dre's shoulder (the white #7 jersey soft in the foreground, screen left), @Nia17 in three-quarter view, smiling at him. Her eyes are smaller in frame and the shot shows both of them, which also covers the eyeline. Use the same prompt, but change the framing line to:

`Over-the-shoulder shot from behind @Dre17's right shoulder, his white number 7 jersey and the side of his head soft and out of focus in the foreground at screen left; @Nia17 in three-quarter view at screen right, looking at him.`

Add @Dre17 to the references.

## Option C: no new generation

Cut the shot and let the Dre close-ups run together: extend 0:27–0:28.8 into 0:32.8–0:36. Fill the 4-second gap with the tail of the wide two-shot from just before. Use this only if the rhythm still works, because the reaction beat is lost.
