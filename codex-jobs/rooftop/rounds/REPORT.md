# Rooftop arena

Each round includes two triangles for the game lawn. I checked the eight game cameras including rear. Brightness is mean sRGB luma in percent on the right of compare.jpg. The table is the original beige stand-in, with RGB means and the peak channel given separately. White is the predicted upward white RGB under the configured sky and sun, before measuring the packed header. The two head samples cover the left wall and the right door in the reference framing. The two roof samples are in the foreground and beyond the table. See `blender/measure.py` for pixel bounds.

- **01** Replaced the Beach scene with a night skyline on four sides, three building layers, concrete, painted wear and lighting falloff, continuous capped brickwork, stair enclosure and clay planters with cutout leaves. Preserved the court, posts and cord. Updated lighting, preview and pack checks.
- **27,509 triangles.** Preflight passed. Table 69.97% (RGB 75.78 / 69.12 / 61.26%, peak 77.65%). White 84.51 / 80.26 / 77.25%. Left wall 58.35%, right door 32.16%. Near roof 49.26%, far roof 42.96%.
- Short shadows and clear parapet behind the left head in main and defense. No lawn edge. The right door is too dark and bare, the skyline looks like a continuous block, and small blue slivers show between some buildings in angled views. The tower, lamp, outer light strings and side furnishings remain.

- **02** Added a staved water tank on a braced frame, a worn metal door with hardware, a gooseneck lamp and painted light pool, and two gold bulb strings. Varied skyline heights, closed gaps with low roofs, strengthened concrete texture and brightened the far court.
- **55,711 triangles.** Preflight passed. Table 70.01% (RGB 75.82 / 69.16 / 61.29%, peak 77.25%). White 84.51 / 80.26 / 77.25%. Left wall 59.01%, right door 53.86%. Near roof 49.33%, far roof 46.44%. Defense head regions 58.84% and 54.77% using estimated heights of 4.05–5.0 ft and width 0.84 ft.
- All eight views have city coverage, short shadows and no visible lawn edge. Both head positions clear the city in main and defense. The low roofs form blank dark bands, the bulbs need softer painted glows, and the side and rear areas still need vents, pipework, bench and skylight. Paused for review before baking.

- **03** Replaced the flat skyline fillers with adjoining brick buildings, stepped roofs, cornices, fire escapes, chimneys and denser lit windows on all four sides. Warmed the direct light, parapet and concrete while retaining the blue skylight.
- **64,925 triangles.** Preflight passed. Table 70.88% (RGB 76.03 / 70.53 / 59.20%, peak 78.43%). White 84.91 / 81.88 / 75.05%. Left wall 61.67%, right door 53.90%. Near roof 51.57%, far roof 48.54%. Defense 61.55% and 54.82%.
- The rear skyline is filled, shadows stay short and both heads clear the city. A blue wedge is visible past the left parapet in kick_left. No seam on the court. The roof lacks distinct pools and joints, the door looks blotchy, and the bulbs and foliage still need work.

- **04** Brought the west street closer to close the blue gap. Painted soft light pools, cracks, repairs, joints and stains on the roof. Added a recessed metal door panel, moved wear to the edges, raised the lower light strand slightly, and painted opaque gold glows, bright centers and glints on the coping.
- **66,919 triangles.** Preflight passed. Table 70.88% (RGB 76.03 / 70.53 / 59.21%, peak 78.43%). White 84.91 / 81.88 / 75.05%. Left wall 61.70%, right door 54.16%. Near roof 51.52%, far roof 47.28%. Defense 62.70% and 54.47%.
- City now reaches the wall in all eight views. Short shadows, calm head backgrounds and no visible lawn boundary. A few cracks curl into loops and some bulb edges look orange. The plants are stiff and the sides and rear still need furnishings.

- **05** Added a slatted cedar bench, low glazed skylight, roof vents, pipework, drains and pots around the perimeter. Curved the cutout leaves and painted lighter midribs, filled out the smaller plants, softened the bulb edges and removed the looping crack paths.
- **86,421 triangles.** Preflight passed. Table 70.88% (RGB 76.02 / 70.53 / 59.20%, peak 78.04%). White 84.91 / 81.88 / 75.05%. Left wall 61.70%, right door 54.16%. Near roof 51.50%, far roof 47.18%. Defense 62.70% and 54.46%.
- Checked all eight views. No visible ground edge or gap beneath the city. Both head regions remain light, with clear sightlines and short shadows. The skylight frame slopes against its panes in rear, and a side plant is nearly edge-on in house. Paused for review before baking and packed-file checks.
