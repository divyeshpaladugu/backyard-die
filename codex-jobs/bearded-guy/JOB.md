# Job: make the 3D bearded guy match his picture

He is one of four characters for a phone game. He is built by code from a four-view picture (`turnaround.jpg`): shapes are described in Python, then the picture is projected on as paint, then a skeleton is attached. The goal is to get the 3D model as close to the picture as possible, by changing the code and rebuilding in rounds.

Everything you need is in this folder. No network is needed. If `python -c "import bpy"` fails, stop and say so.

## Build and score

    python build.py bearded            # about 1 minute

Results land in `chars/bearded/out/`. LOOK at these after every build, do not go by numbers alone:
- `faces.jpg`: heads up close, picture on top, model below
- `compare.jpg`: whole body, same layout
- `poke.jpg`: worst pose, skin that came through the shirt in magenta
- `scores.json`, `poke.json`: the numbers
- `model.glb` (Unity), `model.bin` + `model-red.jpg` + `model-blue.jpg` (browser game)

`outline`: 1 is a perfect match. `colour_off`: 0 is perfect. `detail`: 1 is perfect.
Front, side and back are painted from the picture itself, so they score well even when the shape is wrong. **The `three` (three-quarter) view is never used for painting. It is the honest score. Never use it for painting, and never edit tools/compare.py or tools/poke.py to get a better score.**

## What to fix
The owner's feedback: the face and beard should look more like the picture, and his shoulder comes through the shirt when he runs or throws.

What the first comparison shows:
1. Shoulder: the arm hidden inside the sleeve bends differently from the sleeve and comes through. Tested fix: leaving out the arm surface above about 45% of the way from shoulder to elbow takes `poke` to 0% in every move (keeping it from 40% leaves one bad pose). Do that in `arms()` in `guy.py`, then check that no hole shows when looking up the sleeve or with the arm raised.
2. Beard: in the picture it is a rounded, full shape that tapers to the chin, with chunky clumps, and in side view its front curves out and under. The model's is a flat-fronted block with shallow ripples.
3. Face: faint double lines beside the eyes and on the cheeks, where the front and side paint disagree. Fix the shape first (cheek, eye socket, brow and nose depth), then the blending in `tools/paint.py`.
4. Ears: doubled edges and slightly too wide from the front.
5. Hat: the brim should droop and curve down at the sides. The model's is flat and thin from the side, and the rope and brim paint is smudged.
6. Collar: ragged edge, and it stands too tall at the back.

Done when all of these hold:
- `three`: head_outline at least 0.95, head_detail at least 0.55, head_colour_off at most 8
- front, side and back: every outline at least 0.96
- poke: 0% in every move
- you have looked at faces.jpg and none of the six problems above can be seen

These targets are a judgment, not a known limit. An exact 1-to-1 copy is not possible from four views that do not fully agree with each other. If five builds in a row bring no visible gain, stop and report what is left.

## Each round
1. Look at `faces.jpg` and `compare.jpg`, pick the most visible difference, change the code, rebuild, look again.
2. Copy `faces.jpg`, `compare.jpg`, `poke.jpg`, `scores.json`, `poke.json`, `model.glb`, `model.bin`, `model-red.jpg`, `model-blue.jpg`, plus `guy.py`, `masks.py` and any changed tool, into `rounds/01/`, `rounds/02/` and so on.
3. Add a few lines to `REPORT.md`: what changed, the scores before and after, what still looks wrong.
If a round looks worse, go back to the previous round's files. End `REPORT.md` with the best round and what is left.

## Rules
- Keep the part numbers (1 head, 2 hat, 3 shirt, 4 arms, 5 shorts, 6 legs, 7 shoes) and the bone names. The game needs them. Only the shirt changes color per team.
- Budget per guy: at most 30,000 triangles, 65,000 vertices, one 2048 texture.
- Total height stays 922 picture units and the soles stay on the `ground` row.
- No logos, brand names, text, or drinks on anyone.
- Work only inside this folder. Do not use git.
- Keep his identity: same face, ginger beard, camo hat with a rope, collared shirt, khaki shorts, sandals.

## Files
`chars/bearded/views/` holds the picture cut into four views, `chars/bearded/guy.py` holds the shapes, `tools/bake.py` trims and unwraps, `tools/paint.py` projects the picture (`chars/bearded/masks.py` says which pixels are skin, shirt and so on), `tools/pack.py` attaches the skeleton, `tools/glb.py` exports for Unity, `tools/compare.py` and `tools/poke.py` score. `tools/poses.json` is 235 real poses recorded from matches. `baseline/` is where we started. `reference/all-four.jpg` shows him in the group. `tools/cut_new_pictures.py` is not needed for this job.
