# Rooftop

The game loads five meshes and four maps from `yard/`. All modeling is in feet with y up.

- `place.py` and `palette.py` set the light, sky and fixed lawn bounds.
- `yard.py` keeps the original light posts and cord, and assembles the roof.
- `masonry.py`, `city.py` and `foliage.py` build the parapet, stair enclosure, city and plants.
- `fixtures.py` models the water tank, steelwork, two light strings, bench, skylight and utility fixtures.
- `turf.py` paints concrete, wear and the distance falloff for the two lighting channels.
- `look.py` and `packed.py` render the build and packed previews.
- `kit.py` contains modeling helpers. `bake.py` and `finish.py` bake and pack the assets.

Needs Python 3.13 with `pip install bpy numpy pillow`. From this folder:

    python look.py --build
    python check_pack.py --preflight
    python bake.py tile
    python bake.py hard
    python bake.py soft --cpu
    python bake.py ground
    python bake.py pack
    python light.py ../yard

Run the two graphics card bakes (hard and ground) one at a time, or it runs out of memory.

## Check the exported yard

Run these after packing from the blender directory. The preview needs Python, Pillow, NumPy and a C++17 compiler. It builds the small software rasterizer in the local cache. It reads camera coordinates from look.py without running Blender.

    python packed.py ../yard ../yard
    python check_pack.py ../yard
    python packed.py ../yard ../cache/webp-preview --webp

For a copy already delivered in best, run from best/blender with the asset root set to the parent folder.

    python packed.py .. ../cache/preview
    python packed.py .. ../cache/webp-preview --webp
    python check_pack.py .. --preview ../cache/preview

Use --reference /path/to/picture.jpg when running a detached copy. The default is the job's reference/picture.jpg. The PNG and WebP paths read the same yard.bin. The renderer applies front-face culling to solids, interpolates decoded colors in linear light, uses double-sided leaf alpha testing and samples ground and tile as linear data. It renders a plain proxy table and sky to match the review layout. Lighting for upward-facing surfaces comes from the exported sky and direct fields. The table shadow is analytic. No game code is changed. Use the grass RGB in the report for the lawn shader. Run `python measure.py ../yard/compare.jpg` to measure the proxy tabletop on the packed preview.

## Rooftop review

Use `python compare.py rounds/NN rear` from the job root to include the view behind the camera. From the blender folder run `python measure.py ../rounds/NN/compare.jpg`. The table is the original beige proxy. The two head samples cover the wall and the door. The roof samples are in front of the table and just behind its far end.

`light.py` reads the packed header and writes the delivery copies. The concrete base remains in the grass field. `pool.png` and `masonry.png` are build inputs only. The pool factors multiply the first two channels of ground, and the brick detail bakes into things.

## Checking the parapet and delivery

Run `python sightlines.py` after building, or `python sightlines.py ../yard` on the exported files. This samples the top of the coping and two levels above it. The test uses all eight game cameras and each pair's midpoint position and halfway orientation. It repeats the sweep one foot higher. It checks that the nearest street covers the lower plane and that rays passing over the wall have cleared the lawn.

For a detached delivery, run `python sightlines.py ..`, `python check_pack.py ..` and `python measure.py ../picture.png` inside the delivered blender directory. The packed audit uses the exported header to compute upward white and the supplied images to measure the actual beige stand-in, wall, door and concrete. A clean rebuild needs a writable sibling cache directory next to blender. The delivery textures are already packed.

Ground lighting uses the median direct light over a clear 4 × 2 ft patch at the table before adding the stand-in. The packer applies a single directional gain if needed to keep an upward white surface at or below 85% sRGB. Use the lighting file emitted by `light.py` after packing. The intermediate file in cache predates this adjustment.
