# Job: build the Rooftop arena

The last and most special place to play in a phone game: a city roof at night. The Backyard, Frat House, Tailgate and Beach are finished. The code in `blender/` builds the Beach. Start from it and turn it into the roof in `reference/picture.jpg`, at the same quality. `reference/backyard-in-game.jpg` shows how a finished place looks on the phone. If `python -c "import bpy"` fails, stop and say so.

## Build and look

    cd blender && python look.py --build && cd ..
    python compare.py rounds/01        # add --cpu if the graphics card fails

`compare.jpg` puts the picture beside your scene from the exact game camera, so things should line up. `around.jpg` shows the other views players get. LOOK at both after every build. The blank table is a stand-in: the game draws the table, players and the main string of bulbs itself. The first build shows the Beach, which is where you start.

## What to build, most visible first
1. Light, the hardest part. It is night, but the table and players must be lit as brightly as by day, by the strings of gold bulbs above. The game has one directional light: use it as those bulbs, warm gold and coming almost straight down (`SUN` about (-.25, .93, .28)), so shadows are short and lie under things. Ignore the long daytime shadow on the table in the picture: it is a mistake. Add a cool blue sky light. The light fades with distance: the roof near the table is warm and bright, its corners are dimmer and bluer, and the city is dark. Bake that fade into the roof, wall and city colors.
2. The roof: flat, pale, worn concrete with thin cracks, a few patches and drain stains, soft warm pools of light around the table. Use the lawn shader with a concrete base color and a concrete tile, and the wear map for stains. No grass blades. No edge may show where the lawn square ends.
3. A low parapet of pale painted brick with a flat stone cap, about 3.5 feet high, running all the way around the roof. Behind the two far players it is the calm, light area: evenly lit, soft brick lines, nothing standing in front of it behind their heads.
4. A stair hut at the right in the same pale brick, with a worn grey metal door, a lamp over the door and its glow painted on the wall.
5. A wooden water tower with a cone roof on a metal frame, at the left, on the next roof, darker and softer than the wall.
6. The skyline: three layers of made-up buildings under a deep blue sky, brick ones near, plain towers far and hazier, with many small warm lit windows in uneven patterns. Soft and low contrast. No famous buildings, no signs, no billboards. Lit windows are painted bright and need no real light.
7. Potted plants along the wall, as leaf cards like the ones in the code: clay pots, one tall leafy plant at the left, a long planter.
8. A second and third string of small gold bulbs, higher and farther back, between the hut, a pole and the tower, with small painted glows. Keep them out of the area in front of the posts.
9. The sides and the area behind the camera, seen when the camera turns: the parapet all the way round, a few metal vents, a pipe, a simple wooden bench, a low skylight, and city on every side. The edge of the ground plane must never show: from every view the roof ends at the parapet and the city stands behind it.
Remove the sea, sand, pier, tower, boards, towel, dunes, fence, umbrellas and palms.

## Rules
- Never move or resize: the ground at height 0, the light posts and the cord, whose low point is exactly 10 feet. Nothing new inside x -9 to 9, z -11 to 16. Cracks and stains are painted.
- Units are feet. x is right, y is up, z is toward the player. Far players stand at x -2.4 and 2.4, z -4.9.
- Behind the far players' heads and shirts keep it calm and clearly lighter than dark skin, navy and black clothes. The dark sky and city start above their heads in the main view: check `compare.jpg`, and the defense view in `around.jpg`.
- Brightness: a white surface facing up near the table is about 75 to 85% white, never above 88%. The wall behind the players is about 50 to 65%, the roof about 45 to 60%. A dark navy or black shirt must still be easy to see against both. Keep the sky light at about linear (.26, .28, .38) or a little more, so shaded faces don't go dark.
- Phone budget: at most 105,000 triangles, 5 draw calls (hard, soft, tuft, leaf, lawn), one 2048 texture and three 1024, at most 6 MB in all. If a mesh would be empty, keep a tiny hidden triangle in it so the loader still works. Leaves are a hard cut-out, never see-through blending. Glows are painted, not see-through cards.
- No text, numbers, logos, brands, bottles, cans, cups, kegs, coolers or people.
- Keep the packed files and their layout exactly as they are: yard.bin, things, ground, tile and leaf.
- Work only inside this folder. Do not use git. Do not edit `reference/` or `compare.py`.

## Rounds
Each round: pick the most visible difference, change the code, build, look at both pictures. Save `compare.jpg`, `around.jpg` and the code in `rounds/NN/`, and add three lines to REPORT.md: what changed, triangle count, what still looks wrong. If a round looks worse, go back.

Stop when the list is done, after 9 rounds, or after 2 rounds with no visible gain. Then bake by following `blender/README.md`, one bake at a time, and check pictures drawn from the packed files. Put the packed files, PNG and WebP textures, `compare.jpg`, `around.jpg`, `light.json`, `yard.bin` copied as `yard.bytes`, and the code in `best/`.

`light.json` has the same format and rules as `reference/beach-light.json`, explained in `reference/beach-report.md`. `grass` is the concrete's base color here. `horizon` is a dim warm blue city glow, `low`, `middle` and `top` go to deep night blue, never black. `clouds` is close to the sky color, so clouds almost vanish. `beyond` is exactly the `horizon` color. `bounce` starts near (.24, .20, .16), and `glow` is 1. End REPORT.md with triangles per mesh, file sizes, the light numbers and what is left.

## Notes for this Mac (added 2026-12-28)
Python with bpy: `/Users/divyeshpaladugu/backyard-die/.venv/bin/python`. Use it wherever this file says `python`. The first build was tested here.

Pause for review: end your turn right after round 2, again after round 5 and after round 8, with `rounds/NN/` and REPORT.md saved. You will be told to carry on in the same conversation. The final message of every turn is under 60 words.

This plan has a 5-hour limit that may run out partway. Finish and save each round fully before starting the next, do several list items per round, avoid printing long files or logs, and do not re-render views you do not need. Delete your own temporary files.

`blender/check_pack.py`, `light.py`, `measure.py` and `palette.py` are still set up for the Beach (sun direction, sand limits, colors, glow, bounce). Update them for this arena and keep all the other checks. Each round, report the brightness of the table top, the wall behind the far players and the roof near the table.

How the game draws things, which the previews must match:
- The sky is four colors by height plus one faint cloud color, all from `palette.py`. No painted sky mesh. Below eye level the sky stays the `horizon` color.
- A flat plane in the `beyond` color lies at height -0.12 out to 390 ft. It shows wherever nothing covers it, so the city must reach down below the top of the parapet from every camera, with no gap.
- The table, the players and the lawn square get the same sun everywhere: they do not dim with distance. Only the baked parts can fade, and the lawn square through its ground map. Where the square meets the outer roof, both must have the same brightness.

Check these every round, in every view including behind the camera:
- Table and players' area as bright as by day, shadows short and straight below.
- A light, calm wall behind the two far players, dark city only above their heads.
- No edge where the lawn square ends.
- City on every side. No signs, letters or famous buildings.
