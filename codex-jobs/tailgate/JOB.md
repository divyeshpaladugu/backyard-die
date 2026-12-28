# Job: build the Tailgate arena

The third place to play in a phone game. The Backyard and the Frat House are finished. The code in `blender/` builds the Frat House. Start from it and turn it into the stadium parking field in `reference/picture.jpg`, at the same quality. `reference/backyard-in-game.jpg` shows how a finished place looks on the phone. If `python -c "import bpy"` fails, stop and say so.

## Build and look

    cd blender && python look.py --build && cd ..
    python compare.py rounds/01        # add --cpu if the graphics card fails

`compare.jpg` puts the picture beside your scene from the exact game camera, so things should line up. `around.jpg` shows the other views players get. LOOK at both after every build. The blank table is a stand-in: the game draws the table, players and bulbs itself. The first build shows the Frat House, which is where you start.

## What to build, most visible first
1. Two plain cream pop-up tents with thin metal legs behind the table. The nearer one has a cream back wall: use it, and keep it wide, as the calm light area behind the far players.
2. Two older square-shaped pickup trucks backed in with tailgates down, dark red at the left and dark teal at the right. Invented shapes, no real model, no badges, blank plates, empty beds. Keep them to the sides, not behind the far players' heads: the picture is a bit busy there.
3. A large concrete stadium far behind, curved, with open ramps and light towers, soft in the haze.
4. Light. Crisp fall morning: clear pale gold sun, a little lower than midday, cool blue shade, thin mist only in the distance. It must look clearly different from the golden late afternoon Backyard and the midday Frat House.
5. Fall trees in orange, rust and yellow, as leaf clumps like the ones already in the code, with some fallen leaves on the grass.
6. A round charcoal grill at the left with its lid off and nothing on it but coals, and a football in the grass nearby. No smoke: the game adds it.
7. The ground: short, dry field grass with two worn tire tracks and soil around the table.
8. The sides and the area behind the camera, seen when the camera turns: more parked trucks and tents, simple and farther away, a low rope line and trees. Nothing may look empty or cut off.
Remove the house, couch, bicycles, magnolia, path, hedges and street.

## Rules
- Never move or resize: the ground at height 0, the light posts and the cord, whose low point is exactly 10 feet. Nothing new inside x -9 to 9, z -11 to 16, except grass blades and leaves under 0.25 high.
- Units are feet. x is right, y is up, z is toward the player. Far players stand at x -2.4 and 2.4, z -4.9.
- Behind the far players' heads and shirts keep it calm and clearly lighter than dark skin and navy shirts. Check in `compare.jpg` against the two far players.
- `SUN` in `place.py` may change. A white surface facing up must stay below about 88% white, so pale shirts keep their detail. Keep enough sky light that shaded faces don't go dark: linear sky about (.30, .36, .44) or a little more.
- Keep the lawn shader's grass base at (0.254, 0.366, 0.084), the game's own number, and get the dry look from the tile, wear map and blades.
- Phone budget: at most 105,000 triangles, 5 draw calls (hard, soft, tuft, leaf, lawn), one 2048 texture and three 1024, at most 6 MB in all. Leaves are a hard cut-out, never see-through blending.
- No text, numbers, team names, school colors, flags, logos, brands, bottles, cans, cups, kegs or coolers.
- Keep the packed files and their layout exactly as they are: yard.bin, things, ground, tile and leaf.
- Work only inside this folder. Do not use git. Do not edit `reference/` or `compare.py`.

## Rounds
Each round: pick the most visible difference, change the code, build, look at both pictures. Save `compare.jpg`, `around.jpg` and the code in `rounds/NN/`, and add three lines to REPORT.md: what changed, triangle count, what still looks wrong. If a round looks worse, go back.

Stop when the list is done, after 9 rounds, or after 3 rounds with no visible gain. Then bake by following `blender/README.md`, one bake at a time, and check pictures drawn from the packed files. Put the packed files, PNG and WebP textures, `compare.jpg`, `around.jpg`, `light.json` (same format and rules as `reference/frat-house-light.json`, explained at the end of `reference/frat-house-report.md`), `yard.bin` copied as `yard.bytes`, and the code in `best/`. End REPORT.md with triangles per mesh, file sizes, the light numbers and what is left.
