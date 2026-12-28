# Job: build the Beach arena

The fourth place to play in a phone game. The Backyard, Frat House and Tailgate are finished. The code in `blender/` builds the Tailgate. Start from it and turn it into the beach at sunset in `reference/picture.jpg`, at the same quality. `reference/backyard-in-game.jpg` shows how a finished place looks on the phone. If `python -c "import bpy"` fails, stop and say so.

## Build and look

    cd blender && python look.py --build && cd ..
    python compare.py rounds/01        # add --cpu if the graphics card fails

`compare.jpg` puts the picture beside your scene from the exact game camera, so things should line up. `around.jpg` shows the other views players get. LOOK at both after every build. The blank table is a stand-in: the game draws the table, players and bulbs itself. The first build shows the Tailgate, which is where you start.

## What to build, most visible first
1. The ground: warm pale sand everywhere, with soft low dunes and footprints. Use the lawn shader with a sand color as its base and a sand tile (small ripples and dimples), and the wear map for trampled, slightly damp sand around the table. No green ground, no grass blades on the play area. The change from the lawn square to the outer sand must not show from any view.
2. The sea: a flat strip from the far shore to a straight horizon, painted in calm bands: wet sand, thin foam, turquoise shallows, one or two low waves with white tops, then grey-blue with a soft pink shine. It does not move.
3. Sunset light. Low warm gold sun, soft lilac-blue shade, a peach and pink sky with a few soft pink clouds near the horizon. It must look clearly different from the golden late afternoon Backyard: pinker, softer, more open.
4. A pale wooden lifeguard tower on crossed legs at the far left, with a small deck and railing. No signs, letters or numbers.
5. A long wooden pier at the far right, reaching out over the water, soft in the haze.
6. Two surfboards standing in the sand, one left and one right, in faded stripes, and a striped towel lying behind the right player. Invented patterns, no brands.
7. Clumps of dune grass at both sides, as leaf or tuft cards like the ones in the code.
8. The sides and the area behind the camera, seen when the camera turns: low dunes with grass, a weathered slat fence, a few closed plain umbrellas, more shoreline, and distant palms or low trees. Nothing may look empty or cut off, and the sea must end naturally at both sides.
Remove the tents, trucks, stadium, grill, football, fall trees and leaves, rope and parking.

## Rules
- Never move or resize: the ground at height 0, the light posts and the cord, whose low point is exactly 10 feet. Nothing new inside x -9 to 9, z -11 to 16, except the flat towel (under 0.03 high) and small shells or tufts under 0.25 high. The ground is flat inside that area: footprints there are painted.
- Units are feet. x is right, y is up, z is toward the player. Far players stand at x -2.4 and 2.4, z -4.9.
- Behind the far players' heads and shirts keep it calm and clearly lighter than dark skin and navy shirts: open sand and pale sea. No surfboard, wave top or pier leg behind a head.
- `SUN` in `place.py` may change. A white surface facing up must stay below about 88% white, and the sunlit sand below about 80%, so pale shirts and the die stay easy to see. Keep enough sky light that shaded faces don't go dark: linear sky about (.32, .33, .42) or a little more, warmed toward pink if it helps.
- Phone budget: at most 105,000 triangles, 5 draw calls (hard, soft, tuft, leaf, lawn), one 2048 texture and three 1024, at most 6 MB in all. Fewer triangles are welcome: this place is simpler. Leaves are a hard cut-out, never see-through blending.
- No text, numbers, logos, brands, bottles, cans, cups, kegs, coolers or people.
- Keep the packed files and their layout exactly as they are: yard.bin, things, ground, tile and leaf.
- Work only inside this folder. Do not use git. Do not edit `reference/` or `compare.py`.

## Rounds
Each round: pick the most visible difference, change the code, build, look at both pictures. Save `compare.jpg`, `around.jpg` and the code in `rounds/NN/`, and add three lines to REPORT.md: what changed, triangle count, what still looks wrong. If a round looks worse, go back.

Stop when the list is done, after 8 rounds, or after 2 rounds with no visible gain. Then bake by following `blender/README.md`, one bake at a time, and check pictures drawn from the packed files. Put the packed files, PNG and WebP textures, `compare.jpg`, `around.jpg`, `light.json`, `yard.bin` copied as `yard.bytes`, and the code in `best/`.

`light.json` has the same format and rules as `reference/tailgate-light.json`, explained in `reference/tailgate-report.md`. `grass` is the sand's base color here, `bounce` starts near (.36, .31, .24) because sand is warm and bright, and `glow` is 0.3. End REPORT.md with triangles per mesh, file sizes, the light numbers and what is left.
