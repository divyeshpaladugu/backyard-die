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

- **06** Shifted the sun and painted light toward peach gold. Lifted the concrete around the table, narrowed the pools and softened the existing cracks locally. Replaced the inset door with flat warm-grey steel, rain streaks, small dents, scuffs and edge oxidation. Tightened both triangle checks to below 100,000.
- **92,091 triangles.** Preflight passed. Table 69.71% (RGB 75.94 / 68.88 / 59.64%, peak 77.65%). White 84.91 / 79.84 / 76.22%. Left wall 59.21%, right door 50.78%. Near roof 52.69%, far roof 48.24%. Defense 60.23% and 51.45%.
- All eight views have short shadows and no lettering or lawn edges. A close check later found a narrow blue strip in kick_right. The warm wall reads slightly pink, coping joints are faint, and the door wear is subtle. The skylight frame and edge-on side plant still need correction.

- **07** Separated the stone coping blocks with recessed mortar, added a drip groove and chipped paint on a few bricks, and balanced the wall and hut against the reference. Matched the skylight rails to the glass pitch, painted warm light inside and turned the side plant toward the house camera.
- **92,751 triangles.** Preflight passed. Table 69.68% (RGB 75.91 / 68.85 / 59.62%, peak 78.04%). White 84.91 / 79.84 / 76.22%. Left wall 56.50%, right door 50.73%. Near roof 52.63%, far roof 47.97%. Defense 56.38% and 51.44%.
- All eight views are free of lettering and visible lawn boundaries. The thin blue strip in kick_right persists. The skylight now sits inside its frame and the wall behind both heads stays quiet. The bench still looks orange, the front plant is upright and some of the nearest buildings blend into the blue row.

- **08** Lengthened and curved the front leaves, muted the cedar bench, warmed and darkened the nearest brick buildings, softened lit windows and refined the rain tracks around the door. Shifted blue into ambient light while preserving the upward white brightness.
- **92,751 triangles.** Preflight passed. Hard 34,740, soft including city 54,210, tuft 1, leaf 3,798, lawn 2. Table 69.66% (RGB 75.88 / 68.82 / 59.58%, peak 77.65%). White 84.92 / 79.84 / 76.25%. Left wall 56.50%, right door 50.57%. Near roof 52.42%, far roof 47.91%. Defense 56.39% and 51.43%.
- Checked all eight views. No lettering or lawn seams, short shadows, clear backgrounds behind both heads. A pixel check above the coping and enlarged inspection found a 1–3 px blue gap at the extreme right of kick_right, also present in 06 and 07. Bring the east street closer in round 09. Paused before baking and packed-file review.

- **09** Moved the east street closer, extended the lower floors to close steep sightlines, warmed the steel door and softened the rust along its lower and hinge edges. Feathered the direct light near the parapet without changing the crack layout.
- **93,231 triangles.** Preflight passed. Table 69.66% (RGB 75.88 / 68.82 / 59.58%, peak 77.65%). White 84.92 / 79.84 / 76.25%. Left wall 56.50%, right door 50.22%. Near roof 52.42%, far roof 47.02%. Defense 56.39% and 51.27%.
- Reviewed all eight views. The blue gap in kick_right is closed. No lettering, exposed lawn edges or gaps in 221,400 sightlines from the game cameras and their pairwise midpoints at normal height and one foot higher. The door is close to the lower brightness target, so check it in the packed review.

## Final bake and inspection

Delivered [round 09](rounds/09/compare.jpg) in [best/](best/). The [main comparison](best/compare.jpg) and [four phone views](best/around.jpg) use the final binary and WebPs. The eight individual renders are [main](best/picture.png), [aim](best/aim2.png), [defense](best/def.png), [left kick](best/kick_left.png), [right kick](best/kick_right.png), [door](best/dog.png), [side](best/house.png) and [rear](best/rear.png). The [delivery source](best/blender/) includes the final bake calibration and audit scripts.

I ran preflight, tile, hard, soft on CPU, ground, pack and lighting export in order. The initial whole-roof direct lighting estimate produced 89.05% red on white. I rebaked ground using the median from the clear 4 × 2 ft patch at the table center before adding the stand-in. This brought the peak to 85.77%. The final pack scales the measured directional RGB together by 0.967290, preserving its hue and bringing the peak to 85.00%. The other bakes were unchanged.

Both PNG and WebP paths passed `check_pack.py`. I inspected all eight final WebP views. The light pools fade smoothly, all plant groups are present, and the table shadow stays close to the legs. I found no conspicuous bake noise, dark texture seams, lettering, missing leaves or exposed ground boundaries. The packed brickwork is slightly softer than the Blender preview. The mean absolute channel difference between the PNG and WebP renders is under 0.5 of 255 in every view.

The east street now covers the right kick view down to the coping. [The sightline check](best/blender/sightlines.py) tested 1,025 columns at three heights across eight views and 28 halfway views, then repeated them with the eye raised one foot. All 221,400 rays met city geometry before the plane at −0.12 ft in both the build and the quantized pack. The visible concrete is a single continuous lawn shader surface. The wall hides the boundary of the 35 × 41 ft square in all 72 camera positions, so there is no exposed change in color or brightness to a second roof material.

### Packed brightness

The measurements below use the uncompressed [main](best/picture.png) and [defense](best/def.png) drawings rendered with WebPs. Percentages are sRGB. The white row uses the sum of the packed sky and horizontal direct light, converted from linear RGB. The original proxy has a beige base. Its brightest sampled channel was 76.47%.

| Region | Mean RGB % | Luma % |
|---|---|---:|
| Upward white | 85.00 / 79.06 / 75.20 | 80.05 |
| Tabletop | 76.47 / 68.24 / 59.61 | 69.36 |
| Left wall | 65.05 / 55.09 / 45.21 | 56.49 |
| Right door | 55.67 / 49.47 / 42.58 | 50.29 |
| Near concrete | 59.65 / 49.57 / 41.34 | 51.12 |
| Far concrete | 54.72 / 46.16 / 40.44 | 47.57 |
| Defense left | 65.52 / 54.82 / 44.26 | 56.33 |
| Defense right | 56.62 / 50.54 / 43.60 | 51.33 |

### Geometry and files

Five draws total **93,231 triangles**. No triangles collapsed at the 1/256 ft packing precision. The play rectangle is clear except for the original posts, bases and cord. The low point of the cord centerline remains 10 ft.

| Mesh | Triangles |
|---|---:|
| Hard | 34,740 |
| Soft, including the city and painted lights | 54,690 |
| Tuft, hidden | 1 |
| Leaf | 3,798 |
| Lawn | 2 |
| **Total** | **93,231** |

| Texture | Size | WebP bytes | PNG bytes |
|---|---|---:|---:|
| things | 2048 × 2048 | 233,084 | 2,779,995 |
| ground | 1024 × 1024 | 974,246 | 1,358,739 |
| tile | 1024 × 1024 | 1,061,138 | 1,552,916 |
| leaf | 1024 × 1024 | 66,950 | 583,911 |

`yard.bin` and `yard.bytes` are byte-identical at 2,181,676 bytes each. A single binary plus the four WebPs is 4,517,094 bytes. With the 603-byte lighting file the phone loads **4,517,697 bytes**, leaving 1,482,303 bytes of the 6 MB budget. The PNG alternatives, duplicate binary, source and preview images are separate review and development files.

### Lighting

Use the full values in [light.json](best/light.json). Direction and linear RGB are rounded below. The sky stops and cloud tint are sRGB.

| Field | Value |
|---|---|
| sunFrom | −0.249278, 0.927315, 0.279191 |
| sun | 0.454259, 0.322829, 0.127447 |
| Direct on a horizontal surface | 0.421241, 0.299364, 0.118184 |
| sky | 0.270830, 0.288673, 0.407519 |
| bounce | 0.24, 0.20, 0.16 |
| grass, concrete base | 0.507, 0.411, 0.342 |
| horizon / low / middle / top | #30425F / #102344 / #0F203C / #0A1730 |
| clouds | #1B3050 |
| beyond | 0.0295568344378088, 0.05448027644244237, 0.11443537382697373 |
| bulbs / glow | true / 1 |

### Game loading

1. Load one binary with the existing yard loader. Unity can import `yard.bytes` as a TextAsset. The binary begins with the little-endian header length, followed by padded JSON and the mesh buffers. Respect the header offsets and index widths. In particular the soft mesh uses 32-bit indices.
2. Use `things.webp` in sRGB on the unlit hard mesh and the baked vertex colors on soft. Render `leaf.webp` in sRGB with its vertex tint, double-sided alpha cutout at 0.5 and depth writes. Keep the hidden tuft draw. Avoid applying live lighting a second time to the painted meshes.
3. Keep the lawn at y = 0 over x −17.5 to 17.5 and z −17.5 to 23.5. Use the existing lawn shader with the concrete `grass` value. Read ground and tile as linear data. Clamp ground in the existing orientation, with R for direct, G for sky and B for wear. Repeat tile. The PNG and WebP data maps decode identically and the leaf alpha is binary in both.
4. Use the arena lighting file for the game table, players and lawn. Keep live shadows enabled. Use `sunFrom` as the direction toward the source, and `sun` as the directional color. Keep the sky at horizon below eye level. The plane at −0.12 ft extends to 390 ft and uses `beyond`, exactly the linear conversion of the horizon. The game supplies the main bulbs, table, players and clouds.

### What remains

The packed review used the supplied software renderer with the plain table and analytical shadow. It does not exercise Unity, the animated players, the live bulb effects or phone performance. Check those in the game, particularly head contrast during movement and texture filtering on the target handset.
