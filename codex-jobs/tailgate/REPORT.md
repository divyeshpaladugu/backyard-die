# Tailgate

- **01** Replaced the house and street with two folding shelters, a shared cream windbreak, a curved stadium, fall trees and a field with worn tracks. Lowered the sun and updated the pack checks.
- 70,318 triangles including the lawn. Play area clear. Tabletop RGB mean 77.31%, 75.04%, 68.90%. The 95th percentiles were 78.04%, 75.69%, 69.41%.
- Both far heads have a light backdrop. Pickups, grill, football, fallen leaves and side parking are missing. The lawn boundary shows under the tents, the branches are angular and the stadium underside looks flat.

- **02** Added two original pickups with open tailgates, empty ribbed beds and blank plates. Widened the right shelter over the teal pickup, warmed the foliage and refined the stadium shadows.
- 85,090 triangles including the lawn, leaving 19,910. Play area clear. Tabletop RGB mean 77.21%, 74.94%, 68.80%. The 95th percentiles were 78.04%, 75.69%, 69.41%.
- The teal pickup still touches the right head outline and both trucks are dark. The lawn edge and bare horizon show in side views. The grill, football, fallen leaves, rope and outlying parking remain to be built.

- **03** Strengthened and turned the pale-gold sun, narrowed the horizon haze, added a blue sky, and continued the dry grass shader across the lawn edges. Moved the teal pickup clear of the right head and lifted both paint colors.
- 81,558 triangles including the lawn. Play area clear. Tabletop RGB mean 85.07%, 81.97%, 74.61%. The 95th percentiles were 85.49%, 82.35%, 74.90%.
- The near grass edge blends and both heads now sit against cream. A distant color change remains at the bare horizon. The tree clumps look solid, the grill and ball are missing, and the stands still need more shadow detail.

- **04** Added a kettle grill with coals, a laced football, folded leaves on the grass and open branch clusters. Kept the props behind the protected play area.
- 83,473 triangles including the lawn. Play area clear. Tabletop RGB mean 84.97%, 81.88%, 74.52%. The 95th percentiles were 85.49%, 82.35%, 74.90%.
- The bare side horizon and distant grass boundary stand out. The stadium needs deeper gaps, the foliage looks papery, the red truck is pink in sun and the football needs more separation from the far player.

- **05** Added twelve distant pickups, ten shelters, low rope lines and two layers of trees around the field. Deepened the red paint and warmed the concrete. Rendered and checked the new rear camera as well as both review sheets.
- 96,823 triangles including the lawn. Play area clear. Tabletop RGB mean 85.08%, 81.98%, 74.62%. The 95th percentiles were 85.49%, 82.35%, 74.90%.
- The parking rows fill the side and rear views, but the pale tree line looks too dense at ground level and covers the lower stadium. The upper deck still lacks definition, the near crowns look sharp and the field is too green.

- **06** Opened the stadium sightline, added recessed joints and slanted supports, and rebuilt the near tree sprays with finer leaves. Changed grass to linear (0.279, 0.334, 0.070) and carried the turf to the far edge. Turned the ball and moved it 0.51 ft left and 0.116 ft closer.
- 100,279 triangles including the lawn. Play area clear. Tabletop RGB mean 84.82%, 81.72%, 74.36%. The 95th percentiles were 85.49%, 82.35%, 74.90%.
- The stadium ramps read better. Tall distant foliage crowds the left tree and the low brush looks like a grey wall in the rear view. The lawn still needs straw patches, and the distant trucks have flat windows.

- **07** Opened small gaps in the maple, lowered the distant canopy behind it, and broke up the brush to reveal trunks in the rear view. Added straw patches, more distinct grill bars and recessed pickup windows. Checked the main, side and rear views.
- 103,129 triangles including the lawn, leaving 1,871. Play area clear. Tabletop RGB mean 84.84%, 81.74%, 74.38%. The 95th percentiles were 85.49%, 82.35%, 74.90%. Maximum inset PNG values were 86.27%, 83.14%, 75.69%.
- The distant tree line remains dense in places. The grill and ball sit higher in frame than in the picture to keep play clear. Paused before baking. Packed image quality and payload size remain unverified. Use grass (0.279, 0.334, 0.070), initial bounce (0.32, 0.33, 0.18) and glow 0.05 for the game lighting file.

- **08** Staggered the pale gold and light green trees behind the maple, brightened nearby autumn foliage and moved the lawn slightly toward green with linear grass (0.276, 0.353, 0.073). Checked both sheets and the rear view. Selected 08 over 07 for the clearer maple silhouette.
- 103,129 triangles including the lawn. Play area clear. Tabletop RGB mean 84.91%, 81.81%, 74.45%. The 95th percentiles were 85.49%, 82.35%, 74.90%. Maximum inset PNG values were 86.67%, 83.14%, 75.69%.
- The far crowns still overlap in places. The protected play area keeps the grill and football farther back than their positions in the picture.

## Packed delivery

Round 08 is the source for [best/](best/). The [main comparison](best/compare.jpg), [side views](best/around.jpg) and [rear view](best/rear.png) were drawn from the delivered binary and PNGs. The WebP verification render is in `cache/webp-preview/`. The table and its shadow are stand-ins. The game supplies the final table, players, bulbs and grill smoke.

The bakes ran one at a time in README order. The first packed preview showed that filtering had smoothed the grass outside the lawn. The atlas finish now restores fine straw and blade detail from the tile on those strips while preserving their baked shadows. The packer discards six zero-area triangles at the tips of the football after positional rounding. The packed table preview uses the same direct-light conversion as the game lighting file.

### Geometry and size

| Draw call | Vertices | Triangles |
|---|---:|---:|
| Hard | 7,174 | 8,390 |
| Soft, including stadium | 41,646 | 44,984 |
| Tuft, including fallen leaves | 46,286 | 30,919 |
| Leaf, hard alpha cutout | 37,656 | 18,828 |
| Lawn, game quad | 4 | 2 |
| **Total** | **132,766** | **103,123** |

Five draw calls leave 1,877 triangles under the limit. The original posts and cord are unchanged. The cord centerline reaches its low point at 10 ft. The build and decoded play-area checks passed.

| Texture | Pixels | PNG bytes | WebP bytes |
|---|---:|---:|---:|
| things | 2048 × 2048 | 2,592,799 | 270,940 |
| ground | 1024 × 1024 | 1,967,545 | 1,661,262 |
| tile | 1024 × 1024 | 2,049,336 | 1,642,948 |
| leaf | 1024 × 1024 | 705,615 | 213,696 |

`yard.bin` and the byte-identical `yard.bytes` are each 2,097,712 bytes. One binary plus the four WebPs totals **5,886,558 bytes**. With the 569-byte `light.json`, the total is **5,887,127 bytes**. The PNG alternatives, duplicate binary, code and review images are excluded from phone payload accounting.

`python -B best/blender/check_pack.py best` passed. No faces collapsed in the delivered binary. PNG and WebP ground and tile data matched exactly, as did the leaf alpha channel. The PNG and WebP tabletop means and 95th percentiles both measured **87.84%, 83.53%, 75.69%** in RGB order. No pixel in the inset tabletop exceeded 87.84% in either lossless review render.

### Game lighting

The [lighting file](best/light.json) retains full precision from the header. The values below are linear RGB except for the direction and hex colors.

| Field | Value |
|---|---|
| sunFrom, header direction | −0.704982, 0.542294, 0.457076 |
| Header direct | 0.631381, 0.561363, 0.444755 |
| sun, direct divided by direction y | 1.164278, 1.035164, 0.820137 |
| sky | 0.314972, 0.363418, 0.449723 |
| bounce, specified estimate | 0.32, 0.33, 0.18 |
| grass | 0.276, 0.353, 0.073 |
| beyond, area-weighted outer field | 0.208462, 0.211588, 0.060905 |
| horizon at 0 | `#FAF1DC` |
| low at 0.13 | `#C7E1F8` |
| middle at 0.32 | `#A2CDF4` |
| top at 0.9 | `#74ACDF` |
| clouds | `#FAFCFF` |
| bulbs | true |
| glow | 0.05 |

### What is left

The field gets softer beyond the lawn, most visibly when looking back across the rope. Some far crowns overlap. The protected area puts the grill and ball higher in the main view than in the reference. These checks used the packed software previews. Player contrast in motion, leaf mipmaps, string-light glow and performance still need a phone check.
