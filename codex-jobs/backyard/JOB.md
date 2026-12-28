# Job: rebuild the backyard to match the picture

This is the yard around the table in a phone game. It is modelled by code in `blender/yard.py` and lit and packed by `blender/bake.py`. The owner approved `reference/picture.jpg` as the new look. Get the scenery as close to it as a phone can draw, by changing the code and rebuilding in rounds. Everything you need is in this folder. If `python -c "import bpy"` fails, stop and say so.

## Build and look

    cd blender && python look.py --build && cd ..    # about 20 seconds
    python compare.py rounds/01                      # about 1 minute; add --cpu if the graphics card fails

`compare.jpg` puts the picture beside the yard from the exact game camera, so things should line up. `around.jpg` shows the other views players get: the mirrored side, defense, and the turns after a kick. LOOK at both after every build. `baseline/` is where we start. Ignore the plain table block and the missing players: the game draws those, and the hanging bulbs, itself.

## What to change, most visible first
1. Trees. No more smooth balloons. Leaves should read as real clumps: cut-out leaf cards (a few leaves per card, drawn by code with a clear background) scattered over rough inner volumes, lighter on the sun side. Same for the background trees, with fewer, bigger cards, softer and hazier with distance.
2. The oak. Thick trunk with bark at the far left edge of `compare.jpg`, mostly out of frame, not behind a player. One big limb and leaves reach over the top left. Players stand at x -2.4 and 2.4, z -4.9.
3. Fence. Pale, sunlit, silvery-tan cedar with visible grain, knots and nail heads. It must stay clearly lighter than dark skin and navy shirts, in shade too. Close the see-through white slits between boards.
4. Lawn. Mown grass with fine blade texture and uneven color, worn soil with small crumbs under the players' feet, and soft ragged edges between them. Fewer big spiky tufts.
5. House. White lap siding, a gable roof with shingles, a porch with railing and a screen door, at the top right above the fence, instead of the beige block.
6. Props. Woven cream lawn chair by the fence between the two far players, dog at the right edge, a few yellow flowers. No cooler and no grill: the game must never suggest drinking. Remove `cooler()` and `grill()`.
7. Light. Warm late afternoon from the left as now, a little brighter and cleaner, with leaf-shaped shade on fence and lawn.

The picture is the guide for look and mood. Where it clashes with the rules below, the rules win.

## Rules
- Never move or resize: the ground at height 0, the yard edges in `place.py`, the light posts and the cord, whose low point is exactly 10 feet (the game's rules depend on it). Nothing new inside x -9 to 9, z -11 to 16, except grass blades under 0.25 high.
- Units are feet. x is right, y is up, z is toward the player.
- Keep the direction `SUN` in `place.py`: live player shadows use it.
- Phone budget: at most 120,000 triangles in all, at most 7 draw calls, textures at most two 2048 and two 1024, all files together at most 6 MB. Leaf cards use a hard cut-out, never see-through blending, and overlap as little as looks good.
- No text, logos, brands, bottles, cans, cups or coolers.
- The area behind the far players stays plain.
- Keep the packed files the game reads: `yard.bin`, `things.webp`, `ground.webp`, `tile.webp`, with the same layout for `hard`, `soft` and `tuft`. `reference/browser-loader.js` is the loader they feed. Leaves may be added as one new mesh called `leaf` (same layout, with both `u` for texture position and `c` for baked light) and one new file `leaf.webp` with transparency. Note any other format change in REPORT.md.
- Work only inside this folder. Do not use git. Do not edit `reference/` or `compare.py`.

## Rounds
Each round: pick the most visible difference in `compare.jpg`, change the code, build, look at both pictures. Save `compare.jpg`, `around.jpg` and the blender code in `rounds/NN/`, and add three lines to REPORT.md: what changed, triangle count, what still looks wrong. If a round looks worse, go back.

Stop when the seven points are done, after 12 rounds, or after 3 rounds with no visible gain. Then bake the best round by following `blender/README.md`, one bake at a time, and check the packed result: build a preview from the packed files and the baked textures, not from the unbaked scene, and look at it from the same views. Put the packed files, `compare.jpg`, `around.jpg`, the preview pictures and the final code in `best/`. End REPORT.md with triangles per mesh, file sizes, and what is left.
