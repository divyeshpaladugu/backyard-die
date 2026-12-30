# Frat House and Backyard, filled in all the way around

Same places, same approved front views. What was empty to the sides and behind now has something in it.

- `frat-house/`: brick house on the left, blue-grey house on the right, three houses across the street, parked cars, poles and wires, mailboxes, walks.
- `backyard/`: neighbors' houses on the left and behind, poles and wires, a tool shed, firewood, pots, a vegetable bed, sunflowers. The bare trunk over the left fence is now a full tree.

## Putting them in the game
1. In each place's folder, replace `yard.bytes`, `things.png`, `ground.png`, `leaf.png` and `tile.png`. Nothing else changes: same format, same names, same import settings.
2. Keep the game's own `light.json` for both. The light did not change.
3. Make the saved menu pictures of these two places again (`Resources/Menu/play-*`, `place-*`, `climb-*`, `yard.jpg`).

Tailgate, Beach and Rooftop already had something in every direction. Their files are unchanged.

## Limits
Faces that no camera position can see are left out when packing (`bake.py pack`), so both have fewer triangles than before. This assumes the camera stays within x -14 to 14, y 4 to 13, z -8 to 20.5. The game's camera uses x -12.5 to 12.5, y 7 to 10, z -5.8 to 18.5. If a camera ever goes outside the wider box, widen `EYES` in `bake.py` and pack again, or walls will look open from behind.

Nothing comes within 1.3 ft of the camera's space, apart from the light posts and cord that were always there. `clear.py` measures it.

## Checking
- `python3 around.py BEST_DIR OUT.jpg` draws the full circle from both ends of the table, from the packed files.
- `python3 clear.py BEST_DIR` measures the gap to the camera's space.
- To build again: in `blender/`, `look.py --build`, then `bake.py tile`, `hard`, `soft`, `ground` (add `--cpu` without a graphics card), then `pack`.

Not run in Unity or on a phone here.
