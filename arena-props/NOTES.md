# New table, cups and Big pots

Approved by Divyesh from pictures on Dec 28, 2026. `props.bytes` holds the meshes in the layout from `arenas-job/props/unity-notes.md` (same as `Resources/Booms/meshes.bytes`, flip z and triangle order when loading). `props.png` (2048) is the one picture for all of them. Use the game's `Lit` shader with white vertex color: no sun or shadows are baked in, so every arena's light.json lights them.

| Mesh | Triangles | Origin | Replaces |
|---|---:|---|---|
| table | 1,010 | table center, ground | everything in BuildTable, bolts and center line included. Only the center seam, at y 2.502, is above 2.5 |
| cup | 1,604 | middle of the base | cup, rim, base |
| water | 32 | middle of the disc, radius 0.243 | water in a cup |
| pot | 3,016 | middle of the base | Big pot at level 1, saved at a cup's width: stretch x and z by 2 |
| pot8 | 3,016 | same | Big pot at level 8, stretch x and z by 2.3 |
| potwater | 32 | middle of the disc, radius 0.243 | water in a pot |

`pot` and `pot8` have the same points in the same order. For the levels between, blend positions and normals from pot to pot8 by (level - 1) / 7, then stretch by the level's width as now. That keeps the open hole at 0.86 to 0.88 ft while the pot gets wider.

## Changes needed in the code
- Water should stop lower, so the white inside and the steel rim show. At level 1.0 put it at y 0.52 in a cup and 0.60 in a pot, instead of the very top.
- Water in a pot: scale 1.82 at level 1 and 1.86 at level 8 (blend between). The present `width * .95 / .9` pokes through the new wall.
- A tipped pot may dip slightly into the table because the rim is thicker. Look at it once.
- Bounce sizes, sink sizes and positions stay exactly as they are. Handles are looks only.
- No steam and no stripe at any level.

## Not checked
Never loaded in Unity or seen on a phone. Previews were drawn in Blender in the finished Backyard with its sun and sky.

Rebuild: `python paint.py`, `python models.py`. Preview: `python show.py YARD_CODE_DIR OUTDIR picture picture:1 corner farclose:8`.
