# Beach

The game loads the same five meshes and four texture maps from `yard/`.

- `place.py` sets the sun and the fixed lawn bounds.
- `yard.py` assembles the beach, original light posts and cord.
- `turf.py` makes the sand tile and ground wear data.
- `coast.py`, `dunes.py` and `foliage.py` build the dunes, shell fragments, fences, umbrellas, palms and cutout grass.
- `ocean.py` paints the sea and pier reflections into a strip of the things atlas.
- `station.py` builds the lookout and pier. `boards.py` models the boards and towel.
- `look.py` and `palette.py` set up the preview and sky colors. Clouds come from the game.
- `kit.py` contains the modeling helpers. `bake.py` and `finish.py` bake the light and pack the assets.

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

## Beach review and lighting

Append `rear` to the comparison command to include the dunes behind the main camera. The packed preview includes this view automatically. Run `python measure.py ../yard/compare.jpg` to check the inset table and both sunlit sand patches.

The delivery step `python light.py ../yard` reads the measured header after packing. It writes `yard.bytes` and the game lighting file beside the textures. The light file in the cache is intermediate bake data. The game uses the linear sand base as `grass`, warm sand bounce (0.36, 0.31, 0.24) and glow 0.3. The visible sky uses the four game colors. Distant sand radiance comes from the outer dune atlas.
