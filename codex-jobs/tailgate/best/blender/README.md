# Tailgate

The game loads the packed scene from `yard/`.

- `place.py` sun, lawn edges, worn soil and tire tracks
- `yard.py` assembly, light posts and cord
- `canopy.py` folding tents and windbreak
- `pickup.py` squared pickups and open tailgates
- `cookout.py` grill and football
- `parking.py` outlying parking rows and rope
- `stands.py` stadium and lighting towers
- `field.py` field extension and trees
- `foliage.py` cut-out leaves
- `grass.py` and `turf.py` blades and lawn data maps
- `kit.py` modelling helpers
- `look.py` light and preview pictures
- `bake.py` bakes the light and packs the files

Needs Python 3.13 with `pip install bpy numpy pillow`. From this folder:

    python look.py --build
    python bake.py tile
    python bake.py hard
    python bake.py soft --cpu
    python bake.py ground
    python bake.py pack

Run the two graphics card bakes (hard and ground) one at a time, or it runs out of memory.

## Check the exported yard

Run these after packing from the blender directory. The preview needs Python, Pillow, NumPy and a C++17 compiler. It builds the small software rasterizer in the local cache. It reads camera coordinates from look.py without running Blender.

    python packed.py ../yard ../yard
    python check_pack.py ../yard
    python packed.py ../yard ../cache/webp-preview --webp

For a copy already delivered in best, run from best/blender with the asset root set to the parent folder.

    python packed.py .. ../cache/preview
    python packed.py .. ../cache/webp-preview --webp
    python check_pack.py ..

Use --reference /path/to/picture.jpg when running a detached copy. The default is the job's reference/picture.jpg. The PNG and WebP paths read the same yard.bin. The renderer applies front-face culling to solids, interpolates decoded colors in linear light, uses double-sided leaf alpha testing and samples ground and tile as linear data. It renders a plain proxy table and sky to match the review layout. Lighting for upward-facing surfaces comes from the exported sky and direct fields. The table shadow is analytic. No game code is changed. Use the grass RGB in the report for the lawn shader. Run `python measure.py ../yard/compare.jpg` to measure the proxy tabletop on the packed preview.

## Tailgate review and lighting

From the job root, append `rear` to the compare command to inspect the parking row behind the original camera. The packed preview includes this view automatically.

Use the packed header's `grass` for the optional grass entry in the game lighting file. The current preview uses linear RGB (0.276, 0.353, 0.073). Set `glow` to 0.05 and use (0.32, 0.33, 0.18) as the initial bounce estimate. Use the measured sky, normalized direction, and direct light divided by vertical sun direction for the game lighting file. The visible gradient comes from the camera ramp in look.py.

Generate the game lighting and byte copy from the completed pack with
`python light.py ../yard`, or `python light.py ..` from a delivered copy.
This reads the binary header, samples the camera gradient and averages
the far field texture in linear light. The bake's intermediate lighting
file in the cache is separate from the delivery file.
