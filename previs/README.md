# Previs (Blender)

Grey-box blocking for checking shots before spending Seedance credits: stand-in figures, set blocks and 9:16 cameras with real lenses and focus. It's for framing, staging, eyelines, timing and camera moves only, not the look.

- `tools/swish_previs.py`: the helpers (figures, cameras, materials, keyframes, shot markers). Built for Blender 4.x.
- `ep02/build_ep02_sc1.py`: builds Ep 2 Scene 1 (`ep02_sc1_previs.blend`, all three shots).
- `ep02/build_ep02_hands.py`: cuts it down to "The Hands", the 14-second standalone (`ep02_hands_previs.blend`, Scene 1 16–30s, Will's rescript: Dre reaches to answer and the man pushes his hands down).
- `ep02/ep02_hands_previs_animatic.mp4`: the low-res animatic of The Hands.
- `ep02/build_ep02_lookdown.py`: builds "Dre looks down" (`ep02_lookdown_previs.blend`), a 35mm medium close-up on Dre as Nia's call lights his phone (scene 16–20s). His head drops toward the phone on his left thigh after the first buzz. Animatic: `ep02/ep02_lookdown_previs_animatic.mp4`.

## Open in your own Blender
Download the `.blend` file and open it. Press Numpad 0 to look through the active camera, and Space to play. Grey boxes stand in for people and props:
- **Dark figure:** Dre.
- **Gray arm with the gold ring:** the man's forearm and watch.
- **Dark slabs on the lap:** Dre's hands.
- **Glowing slab:** the phone (its screen is on the front only; the back is matte black).

## Rebuild or change a shot (in the cloud session)
```
blender -b -P previs/ep02/build_ep02_sc1.py
blender -b previs/ep02/ep02_sc1_previs.blend -P previs/ep02/build_ep02_hands.py
```
Axes: the SUV faces +Y and the camera looks back (-Y), so frame left is +X (the curb side, Dre's side) and frame right is -X (the sun side). The street group slides -Y to read as driving.
