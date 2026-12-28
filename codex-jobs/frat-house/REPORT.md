# Frat House

## Round 01
- Replaced the Backyard scenery with a two-storey clapboard house, full porch, distressed steps, cracked walk, privet, sidewalk and street trees. Raised and whitened the sun, added a blue sky and updated the build and pack checks.
- 71,672 triangles including the lawn. The build passed the reserved-area check.
- The main columns, door and stair opening line up well. The shaded wall is dark, the steps look streaky and the kick views expose a bare horizon. The magnolia, couch and bikes are still missing.

## Round 02
- Added the flowering magnolia, worn plaid sofa, two bicycles, hip roof and distant foliage. Brightened the porch and separated stair edges. Both comparison sheets show the new framing. The door stays between the two reference heads.
- 97,324 triangles including the lawn. The reserved area passed. Both rounds have their own code and camera images.
- The sofa sits farther back to clear the play area and hides much of the bikes. The siding needs clearer seams, the path edges are too straight and the distant foliage needs inward-facing backing for game culling. Fix a fractional-power warning at the tips of the leaf texture before baking.

## Round 03
- Added continuous lap shadows and chipped lower edges to the porch siding. Reduced and loosened magnolia leaves, changed the highlights and exposed the door. Shifted the street greenery toward summer hues.
- 97,162 triangles including the lawn. The play area passed, both backing rings face inward, and the leaf atlas builds without the fractional-power warning.
- Both sheets show clearer boards and a more open doorway. The sofa still hides the bike wheels, its arm is uneven, and the concrete and stair treads look too uniform.

## Round 04
- Rebuilt the rolled arms and three cushions in lighter tan plaid, angled the sofa and spaced the bikes. Added worn white treads, chipped concrete slabs, grass in the joints and more foot traffic across the lawn.
- 100,606 triangles including the lawn. Both the original and quantized geometry passed the reserved-area check.
- The wheels show more clearly, though the second bike sits in deep shade. The lawn still looks bright in full sun. A precision check also found four reversed path faces and five collapsed paint chips.

## Round 05
- Moved a street tree to bring both bikes into sunlight, smoothed and repositioned the cushions, and deepened the lawn wear with dry clumps. Corrected path winding and the smallest chips of paint.
- 102,632 triangles including the lawn. The reserved area passed at game precision with zero collapsed triangles and all 780 path triangles facing up. Posts, cord and ground geometry are unchanged.
- The sofa sits farther back than in the reference to keep the play area clear. It still hides part of the left bicycle. The distant grass looks flat beyond the hedges in the kick views. Baking and packed-file checks are pending.

## Round 06
- Lowered sun and sky together, adjusted scenery colors and lawn texture levels, and left the table material unchanged. Gave the magnolia oval leaves with midribs, looser rosettes and one fewer bloom. Warmed the treetops and deepened the gaps below.
- 100,436 triangles including the lawn. Across 135,550 tabletop pixels in compare.jpg the mean sRGB was 85.71% red, 84.93% green and 79.85% blue, down from 95.63%, 94.86% and 89.78% in round 05.
- The siding and lawn retained their brightness. Bright clumps in the foreground still need finer blades, and grass past the hedges still reads as a single flat color in the kick views.

## Round 07
- Kept the reduced daylight, widened the magnolia leaves slightly, and refined the lawn with smaller blade patterns and dry clumps. Grass beyond the hedges now catches tree shadows in both kick views.
- 103,258 triangles including the lawn. No collapses at game precision. The 135,550 tabletop pixels inset 8 pixels from the projected edges in compare.jpg average RGB (218.45, 216.48, 203.53), or **85.67%, 84.90%, 79.81%**. The same siding and lawn samples measure 130.8 and 129.7 in luma out of 255, compared with 127.4 and 128.8 in round 05. Reproduce with `python blender/measure.py rounds/07/compare.jpg`.
- Some distant trees still merge in the kick views. The current direction toward the sun is (-0.444706, 0.763982, 0.467512), linear sun RGB is (0.919, 0.846399, 0.742552) and sky strength is 0.641. The game sky RGB, file sizes and packed preview checks await baking.

## Round 08
- Kept the darker, less yellow street trees and warmer grass. The porch stands out more clearly in the kick views and lawn brightness stayed within one level of round 07. Lighting and geometry are unchanged.
- 103,258 triangles including the lawn. The same tabletop area averaged 85.46% red, 84.69% green and 79.91% blue in the Blender comparison.
- The outermost trees still overlap in the distance. The couch stays behind the play boundary, hiding the bottom of the left bicycle. Selected round 08 for baking.

## Final package

Round 08 is in `best/`. The seven camera PNGs, `compare.jpg` and `around.jpg` there were rendered by `packed.py` from the delivered `yard.bin` and PNG maps. The WebP pass used the same binary. The comparison sheets in `rounds/08/` are the Blender previews from before baking.

The tile, hard surfaces, vertex colors and ground were baked sequentially. The packer preserves the walkway texture coordinates, restores contrast between the door panels and frames, softens dark upholstery and brick seams, and keeps tree trunks and the distant foliage backing from washing out. Higher precision in the preview rasterizer removed streaks along the distant curb.

| Mesh | Triangles | Draw calls |
| --- | ---: | ---: |
| hard | 14,458 | 1 |
| soft, including distant geometry | 34,780 | 1 |
| tuft | 30,088 | 1 |
| leaf | 23,930 | 1 |
| lawn | 2 | 1 |
| **Total** | **103,258** | **5** |

| File | Resolution | Phone bytes | Alternate PNG bytes |
| --- | --- | ---: | ---: |
| yard.bin | | 2,185,472 | |
| things.webp | 2048 × 2048 | 456,828 | 3,840,247 |
| ground.webp | 1024 × 1024 | 1,289,984 | 1,699,179 |
| tile.webp | 1024 × 1024 | 1,590,618 | 1,982,348 |
| leaf.webp | 1024 × 1024 | 175,772 | 718,557 |
| **Binary plus four WebPs** | | **5,698,674** | |

The phone payload has 301,326 bytes to spare. PNG alternatives, preview pictures and source are excluded from the phone total. The game draws the players, table and bulbs separately.

### Verification

- `check_pack.py` passed on both `yard/` and the delivered `best/`. Zero triangles collapsed after quantization. No black leaf vertices. The reserved area passed with the posts, cord, low tufts and flat walk. The cord centerline bottoms out at 10 feet.
- The WebP ground and tile channels equal the PNGs byte for byte after decoding. Leaf alpha matches exactly. Across the seven rendered views the mean absolute PNG-to-WebP difference ranged from 0.17 to 0.56 per channel on the 0–255 scale.
- The packed tabletop averaged **85.49% red, 84.31% green and 78.43% blue** in both comparison sheets. This uses all 135,550 pixels inside the projected top with an 8-pixel border removed. The packed siding and lawn samples measured 127.2 and 130.5 in luma versus 127.4 and 128.8 before the light reduction in round 05.

## Numbers the game needs

Use linear RGB throughout unless marked sRGB. World coordinates are in feet with +Y up and +Z toward the player. These are the final binary header values rounded to seven decimal places.

| Header field | XYZ or linear RGB | Meaning |
| --- | --- | --- |
| `dir` | (-0.4447062, 0.7639825, 0.4675117) | Unit direction from a surface toward the sun. Shadows extend the opposite way. |
| `sun` | (0.9190000, 0.8463990, 0.7425520) | Directional color before the normal dot product. The packed proxy uses this times max(0, normal dot dir). |
| `sky` | (0.1805764, 0.2903637, 0.4131563) | Open-sky diffuse light measured on upward-facing ground. |
| `direct` | (0.7470520, 0.7081953, 0.5879894) | Measured direct light on unshadowed upward-facing ground, already including the slope response. |

For lawn pixels, multiply albedo by `sky * ground.g + direct * ground.r`. A live shadow suppresses the direct term. For upward-facing tufts use sky plus the visible direct term. Keep `direct` separate from `sun`. If a lawn shader automatically multiplies a directional constant by `dir.y`, use `direct / dir.y` = (0.9778392, 0.9269785, 0.7696374) there. The game-side table and player lights use the header sun and sky.

### Sky dome and distant ground

The packed renderer interpolates in linear RGB using `smoothstep(0.02, 0.52, max(0, normalizedViewRay.y))`. The middle value is the exact halfway blend of the two stops.

| Dome position | Unit ray Y | Linear RGB | sRGB hex |
| --- | ---: | --- | --- |
| Horizon | ≤ 0.02 | (0.730, 0.790, 0.840) | #DEE6EC |
| Middle | 0.27 | (0.485, 0.625, 0.785) | #B9CFE5 |
| Top | ≥ 0.52 | (0.240, 0.460, 0.730) | #86B5DE |

Beyond the lawn the preview draws baked verge geometry. For a single far-ground fallback use **(0.17860, 0.22853, 0.08586)** linear, **#758353** sRGB, the mean decoded vertex color on the outer grass planes. Their shaded floor is (0.125, 0.157, 0.059) before quantization. The strips behind the hedges have baked shadows in `things`. The ground visible through the lattice is a separate, shaded surface. The packed renderer has no additional flat ground fill.

The earlier Blender lighting sky used a ramp at heights 0, 0.12, 0.32 and 0.75 with sRGB stops #F1F5FA, #DBEDFF, #AACFF6 and #95BDE9 at world strength 0.641. The dome table above matches the final packed previews.

### Lawn and texture integration

- The only lawn shader constant changed from the Backyard is the grass base RGB, from (0.254, 0.366, 0.084) to **(0.277, 0.352, 0.104)**, also stored in `grass`. The dirt shader base stays (0.434, 0.270, 0.147). The existing tile scales of 6 and 17 feet, blend thresholds of 0.34 and 0.66 and ground box (-17.5, -17.5, 35, 41) are unchanged. Use this arena's new tile and wear data.
- Sample `things` and `leaf` as sRGB with linear alpha. Ground and tile are linear data. For leaves, multiply decoded texture and vertex RGB, render both sides, discard alpha ≤ 0.5 and write depth with blending off.

## What is left

No known blocking faults in the packed camera checks. The couch sits farther back than in the reference to keep the play area clear, partly hiding the left bicycle. Distant crowns still overlap in some views. The table and shadow are proxies. Player contrast, leaf mipmaps and performance still need an in-game phone check. No Unity assets or game code were changed.

## light.json (added by Claude, 2026-12-28)
`best/light.json` follows the Unity project's `Resources/Places` format; `best/yard.bytes` is a copy of `yard.bin`.
- `sunFrom` is `dir`, `sun` is `direct / dir.y`, `sky` is `sky`. The Backyard's own file follows the same rule, which was checked.
- `horizon`, `low`, `middle` and `top` sample the preview's sky at the heights the game's sky shader blends between. `beyond` is the far-ground color above.
- `bounce` was NOT measured in the bake. It is an estimate: light reaching the ground times the average lawn and dirt color, times 0.8. `clouds` is a plain near-white. `bulbs` is on because the cord and posts are in the scene.
- Not covered by light.json: the lawn shader's fixed grass color. The previews use (.277,.352,.104); the game has (.254,.366,.084). Without a per-place grass color the lawn will look slightly greener than here.
- The sky light is low compared with the sun, so faces in shade may look dark or blue. Check them in the game.
