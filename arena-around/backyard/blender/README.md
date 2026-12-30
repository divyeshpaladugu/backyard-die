# The backyard

Everything around the table is modelled and lit here, then saved to `yard/` for the game. `yard.js` loads it.

- `place.py` sun direction, yard edges, worn dirt
- `yard.py` the models, `kit.py` the modelling helpers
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

Use --reference /path/to/picture.jpg when running a detached copy. The default is the job's reference/picture.jpg. The PNG and WebP paths read the same yard.bin. The renderer applies front-face culling to solids, interpolates decoded colors in linear light, uses double-sided leaf alpha testing and samples ground and tile as linear data. It renders a plain proxy table and sky to match the review layout. Lighting for upward-facing surfaces comes from the exported sky and direct fields. The table shadow is analytic. No game code is changed.
