# Job: build the blond guy with sunglasses on a string in 3D

He is one of four characters for a phone game. He is built by code from a four-view picture (`turnaround.jpg`): shapes are described in Python, then the picture is projected on as paint, then a skeleton is attached. The goal is to get the 3D model as close to the picture as possible, by changing the code and rebuilding in rounds.

**Starting point:** `guy.py` and `masks.py` are still the bearded guy's: his `guy.py` is the finished one, with separate ears and collar parts to reuse. The skeleton, the method and the tools carry over. The body, head, hair, clothes and picture regions must be re-measured for this guy. The first build will look like the wrong man wearing smeared paint. That is expected.

Everything you need is in this folder. No network is needed. If `python -c "import bpy"` fails, stop and say so.

## Build and score

    python build.py blond            # about 1 minute

Results land in `chars/blond/out/`. LOOK at these after every build, do not go by numbers alone:
- `faces.jpg`: heads up close, picture on top, model below
- `compare.jpg`: whole body, same layout
- `poke.jpg`: worst pose, skin that came through the shirt in magenta
- `scores.json`, `poke.json`: the numbers
- `model.glb` (Unity), `model.bin` + `model-red.jpg` + `model-blue.jpg` (browser game)

`outline`: 1 is a perfect match. `colour_off`: 0 is perfect. `detail`: 1 is perfect.
- `angles.jpg`: six angles no picture was taken from. This is the most useful picture: patches, doubled eyes and seams show here first

**How the paint works now.** Front, side and back go on first. `tools/even.py` takes the studio light out of each picture, so one cheek is not dark and the other pale. `tools/angle.py` then lines up the three-quarter picture with the model and paints the cheeks and sides from it. On the first guy this removed patches that sixteen rounds of hand-tuned shading could not. `even.py` treats hair and skin separately. Define `hair(rgb)` in `masks.py`, returning True where a pixel is hair, if the default rule is wrong. He needs this: the default rule takes blond hair for skin. Do not add hand-made light corrections to `paint.py`: fix the shape, or the regions in `masks.py`.

Because of `even.py`, `colour_off` will not reach 0 and does not matter much. No view is held back any more, so the scores only check shape. Judge the face by eye. Never edit tools/compare.py, tools/poke.py, or `sleeve_x` and `head_bottom` in views.json to get a better score.

## What to build
Start with the body outline from the front and side pictures, then the head, then the clothes, then the paint regions in `masks.py`. Units are pixels of `chars/blond/views/*.png`, the same scale as the bearded guy, so rows can be compared directly. The centre lines `cx_front`, `cx_back` and `z0_side` in `views.json` are measured estimates; correct them if the overlay is off. `views/hi/` holds the same pictures at full size, and `paint.py` already uses them for sharper paint. Move `J` (the bones) to his own shoulders, elbows, wrists, hips, knees and ankles, and move the matching weight rows in `tools/pack.py`. The rows and columns written into `tools/paint.py` for the head and shoulder were for the bearded guy too.

1. Hair: big swept-back waves that rise above the forehead, cover the tops of the ears and flick out at the neck. Thick smooth locks, not noise. Hair belongs to part 1.
2. Face: long with a strong straight nose, square chin, no facial hair. Delete `beard()`.
3. Sunglasses: he has no hat, so part 2 is the hanging sunglasses and their cord. They hang from the neck in front of the shirt and follow the chest bone (`part2_bone` in `views.json` does this). They must not sink into the shirt or float away from it when he bends.
4. Body: slimmer and longer-legged than the bearded guy. Do not reuse the belly. The shorts are short, so the thighs show: check that they do not come through the shorts in `poke.jpg`.
5. Boat shoes: closed shoes with a pale sole and laces, replacing the flip-flops in `flips()` (keep the name). Paint them from the picture, no flat colours. No toes.

The owner wants the 3D guys to look like the pictures, above all in the face. On the first guy they disliked skin coming through the shirt when running or throwing, so keep the bearded guy's shortened arm inside the sleeve.

Done when all of these hold:
- every head_outline at least 0.95, and front, side and back body_outline at least 0.96
- poke: 0% in every move
- you have looked at faces.jpg and angles.jpg and every item above is right

An exact 1-to-1 copy is not possible from four views that do not fully agree with each other. Stop after 10 rounds, or after three in a row with no gain you can see, and report what is left.

## Each round
1. Look at `faces.jpg` and `compare.jpg`, pick the most visible difference, change the code, rebuild, look again.
2. Copy `faces.jpg`, `angles.jpg`, `compare.jpg`, `poke.jpg`, `scores.json`, `poke.json`, `model.glb`, `model.bin`, `model-red.jpg`, `model-blue.jpg`, plus `guy.py`, `masks.py` and any changed tool, into `rounds/01/`, `rounds/02/` and so on.
3. Add a few lines to `REPORT.md`: what changed, the scores before and after, what still looks wrong.
If a round looks worse, go back to the previous round's files. End `REPORT.md` with the best round and what is left.

## Rules
- Keep the part numbers (1 head, 2 hat, 3 shirt, 4 arms, 5 shorts, 6 legs, 7 shoes) and the bone names. The game needs them. Only the shirt changes color per team.
- Budget per guy: at most 30,000 triangles, 65,000 vertices, one 2048 texture.
- Total height stays 922 picture units and the soles stay on the `ground` row.
- No logos, brand names, text, or drinks on anyone.
- Work only inside this folder. Do not use git.
- Keep his identity: long swept-back blond hair, clean-shaven face, plain polo, sunglasses with yellow frames hanging on a dark cord, sea-green shorts, brown boat shoes.

## Files
`chars/blond/views/` holds the picture cut into four views, `chars/blond/guy.py` holds the shapes, `tools/bake.py` trims and unwraps, `tools/paint.py` projects the picture (`chars/blond/masks.py` says which pixels are skin, shirt and so on), `tools/pack.py` attaches the skeleton, `tools/glb.py` exports for Unity, `tools/compare.py` and `tools/poke.py` score. `tools/poses.json` is 235 real poses recorded from matches. `reference/all-four.jpg` shows him in the group.
