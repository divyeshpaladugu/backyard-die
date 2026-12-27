# Job: build the guy with the backwards white hat in 3D

He is one of four characters for a phone game. He is built by code from a four-view picture (`turnaround.jpg`): shapes are described in Python, then the picture is projected on as paint, then a skeleton is attached. The goal is to get the 3D model as close to the picture as possible, by changing the code and rebuilding in rounds.

**Starting point:** `guy.py` and `masks.py` are still the bearded guy's: his `guy.py` is the finished one, with separate ears and collar parts to reuse. The skeleton, the method and the tools carry over. The body, head, hair, clothes and picture regions must be re-measured for this guy. The first build will look like the wrong man wearing smeared paint. That is expected.

Everything you need is in this folder. No network is needed. If `python -c "import bpy"` fails, stop and say so.

## Build and score

    python build.py backwards-hat            # about 1 minute

Results land in `chars/backwards-hat/out/`. LOOK at these after every build, do not go by numbers alone:
- `faces.jpg`: heads up close, picture on top, model below
- `compare.jpg`: whole body, same layout
- `poke.jpg`: worst pose, skin that came through the shirt in magenta
- `scores.json`, `poke.json`: the numbers
- `model.glb` (Unity), `model.bin` + `model-red.jpg` + `model-blue.jpg` (browser game)

`outline`: 1 is a perfect match. `colour_off`: 0 is perfect. `detail`: 1 is perfect.
- `angles.jpg`: six angles no picture was taken from. This is the most useful picture: patches, doubled eyes and seams show here first

**How the paint works now.** Front, side and back go on first. `tools/even.py` takes the studio light out of each picture, so one cheek is not dark and the other pale. `tools/angle.py` then lines up the three-quarter picture with the model and paints the cheeks and sides from it. On the first guy this removed patches that sixteen rounds of hand-tuned shading could not. `even.py` treats hair and skin separately. Define `hair(rgb)` in `masks.py`, returning True where a pixel is hair, if the default rule is wrong. He needs this: the default rule takes dark skin for hair. Do not add hand-made light corrections to `paint.py`: fix the shape, or the regions in `masks.py`.

Because of `even.py`, `colour_off` will not reach 0 and does not matter much. No view is held back any more, so the scores only check shape. Judge the face by eye. Never edit tools/compare.py, tools/poke.py, or `sleeve_x` and `head_bottom` in views.json to get a better score.

## What to build
Start with the body outline from the front and side pictures, then the head, then the clothes, then the paint regions in `masks.py`. Units are pixels of `chars/backwards-hat/views/*.png`, the same scale as the bearded guy, so rows can be compared directly. The centre lines `cx_front`, `cx_back` and `z0_side` in `views.json` are measured estimates; correct them if the overlay is off. `views/hi/` holds the same pictures at full size, and `paint.py` already uses them for sharper paint. Move `J` (the bones) to his own shoulders, elbows, wrists, hips, knees and ankles, and move the matching weight rows in `tools/pack.py`. The rows and columns written into `tools/paint.py` for the head and shoulder were for the bearded guy too.

1. Hat (part 2): a white cap worn backwards. The opening and strap are at the front over the forehead, and the brim points back and down over the neck.
2. Sunglasses (also part 2): solid frames that sit on the nose and ears, with dark lenses. Build them as real shapes, not paint. The orange cord loops from the temples behind the neck and hangs just off the collar.
3. Face: full lips, thin mustache, small chin beard. Those are paint, not shapes. Delete `beard()`. The eyes are never seen.
4. Skin tone: match the picture in every view. Watch for pale or grey edges where parts meet, they show more on dark skin.
5. Shirt: the white collar and cuffs stay white for both teams. Only the red changes colour.
6. Legs and feet: tall socks are part of the legs (part 6), slightly thicker than the ankle, with a clear top edge. Sneakers replace the flip-flops in `flips()` (keep the name). Paint them from the picture, no flat colours. No toes.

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
- Keep his identity: dark brown skin, backwards white cap, black sunglasses on his face with an orange cord, red polo with white collar and white cuffs, cream shorts, tall white socks with two dark stripes, white sneakers.

## Files
`chars/backwards-hat/views/` holds the picture cut into four views, `chars/backwards-hat/guy.py` holds the shapes, `tools/bake.py` trims and unwraps, `tools/paint.py` projects the picture (`chars/backwards-hat/masks.py` says which pixels are skin, shirt and so on), `tools/pack.py` attaches the skeleton, `tools/glb.py` exports for Unity, `tools/compare.py` and `tools/poke.py` score. `tools/poses.json` is 235 real poses recorded from matches. `reference/all-four.jpg` shows him in the group.
