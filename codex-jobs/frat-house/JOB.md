# Job: build the Frat House arena

A second place to play for a phone game. The finished first one, the Backyard, is in `blender/` as code, and `reference/backyard-in-game.jpg` shows it on the phone. Start from that code and turn it into the front lawn in `reference/picture.jpg`, at the same quality. Players must feel it is the same game in a new place. If `python -c "import bpy"` fails, stop and say so.

## Build and look

    cd blender && python look.py --build && cd ..
    python compare.py rounds/01        # add --cpu if the graphics card fails

`compare.jpg` puts the picture beside your scene from the exact game camera, so things should line up. `around.jpg` shows the other views players get. LOOK at both after every build. The blank table is a stand-in: the game draws the table, players and bulbs itself. The first build shows the Backyard, which is where you start.

## What to build, most visible first
1. The house. An old two-storey Southern house filling the back: white lap siding with a little peeling paint, a deep front porch with tall round columns, plank floor and railing, brick piers with lattice between them, wide worn wooden steps, a dark paneled door with side windows, a tall window with dark shutters (one hangs crooked), a wall lantern, and the porch roof edge with small blocks under it. It replaces the back fence and the neighbor's cottage.
2. Light. Bright, clean late morning to midday, clearly different from the golden Backyard: whiter sun, higher and from the front left, blue sky, shorter shadows. The picture came out too golden, so follow this text.
3. The magnolia at the right edge. Large, glossy, dark green leaves in clusters and a few big cream flowers. Trunk mostly out of frame.
4. The worn plaid couch on the grass at the left, and two old bicycles leaning on the porch rail behind it.
5. The lawn: trampled, patchy grass and a cracked concrete path from the steps toward the table.
6. The sides and the area behind the camera, seen when the camera turns: a low hedge, a sidewalk and street trees. Simple, but nothing may look empty or cut off.
Remove the oak, dog, flowers, lawn chairs, hose, fences and cottage.

## Rules
- Never move or resize: the ground at height 0, the light posts and the cord, whose low point is exactly 10 feet. Nothing new inside x -9 to 9, z -11 to 16, except grass blades under 0.25 high and the flat path.
- Units are feet. x is right, y is up, z is toward the player. Far players stand at x -2.4 and 2.4, z -4.9.
- Behind the far players' heads and shirts keep it calm and clearly lighter than dark skin and navy shirts: pale siding and steps, not the dark door or shutters. Check this in `compare.jpg` against the two far players.
- `SUN` in `place.py` may change for this arena. Write the final direction, sun color and sky color in REPORT.md: the game needs them for live shadows.
- Phone budget: at most 105,000 triangles, 5 draw calls (hard, soft, tuft, leaf, lawn), one 2048 texture and three 1024, at most 6 MB in all. Leaves are a hard cut-out, never see-through blending.
- No text, Greek letters, flags, logos, brands, bottles, cans, cups, kegs or coolers.
- Keep the packed files and their layout exactly as the Backyard's: yard.bin, things, ground, tile and leaf.
- Work only inside this folder. Do not use git. Do not edit `reference/` or `compare.py`.

## Rounds
Each round: pick the most visible difference, change the code, build, look at both pictures. Save `compare.jpg`, `around.jpg` and the code in `rounds/NN/`, and add three lines to REPORT.md: what changed, triangle count, what still looks wrong. If a round looks worse, go back.

Stop when the list is done, after 9 rounds, or after 3 rounds with no visible gain. Then bake by following `blender/README.md`, one bake at a time, and check pictures drawn from the packed files. Put the packed files, PNG and WebP textures, `compare.jpg`, `around.jpg` and the code in `best/`. End REPORT.md with triangles per mesh, file sizes, the light numbers and what is left. `reference/backyard-report.md` shows what a finished report covers.
