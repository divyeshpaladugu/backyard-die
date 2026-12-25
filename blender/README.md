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
