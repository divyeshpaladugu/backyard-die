# Backyard rebuild

## Round 01 · Rejected
- Added a procedural cut-out leaf atlas, rough crowns and baked leaf colors. Removed the cooler and grill, cleared two shrubs and shortened the grass.
- 74,092 triangles across the four packed mesh groups, plus 2 for the game lawn.
- The crown material was missing, leaving white centers across the views. Five leaf vertices crossed the play boundary. The trunk was still too central.

## Round 02 · Kept for review
- Restored green crown interiors, added finer distant leaf clusters, rebuilt the oak at the left edge with roots and bark, and verified play clearance including card corners.
- 83,835 scenery triangles (29,291 hard, 19,040 soft including distant trees, 16,380 tuft, 19,124 leaf), plus 2 for the game lawn.
- The dark fence and light leaks stand out most. Bark cracks are heavy, distant foliage still looks sharp, the lawn is flat, the house lacks detail and the cream chair is missing from the main view.

## Round 03 · Fence and neighboring house
- Added backed cedar pickets, knots, nail heads, lighter shade and a white clapboard house with a shingled porch roof, gable, railing and screen door.
- 80,116 scenery triangles plus 2 for the lawn. Play clearance passed.
- The lawn lacks surface detail, the bark reads as plates and the fence has too many knots. The cream chair is still missing.

## Round 04 · Lawn, bark and chair
- Shared the grass and dirt tile, wear mask and game blend formula between preview and bake. Added fine blades, softer vertical bark, a woven chair and subtler knots.
- 88,452 scenery triangles plus 2 for the lawn. Play clearance passed.
- The background has exposed round cores and strong yellow highlights. The chair back is too high and dark, the blades too black and the soil too uniform.

## Round 05 · Kept for review
- Softened distant trees with cooler, hazier leaf clusters and matching core colors. Enlarged and brightened oak leaves, lowered the cream chair back, lightened grass tips and broke up the soil edges.
- 99,022 scenery triangles plus 2 for the lawn. Play clearance passed.
- Some smooth canopy patches remain, especially in the kick views. The lawn still looks flatter than the reference. The preview shares the game texture inputs and blend formula, with Cycles lighting until the final bake.

## Round 06 · Late afternoon, cedar and lawn
- Warmed the direct light, matched rail and post materials to the pickets, deepened the grain and added golden blade tips, dry grass and more soil contrast. SUN and all fixed lawn shader numbers are unchanged.
- 99,022 scenery triangles plus 2 for the lawn. Play clearance passed.
- The smooth oak interiors stand out on turns. Distant crowns merge into a muted strip and the fence shadows still have broad, plain edges.

## Round 07 · Oak canopy and distant crowns
- Reduced and roughened oak cores, layered shaded cut-outs inside the larger sprays and separated the distant crowns with brighter tops and darker gaps. Checked the kick-left oak against round 6.
- 100,328 scenery triangles plus 2 for the lawn. Play clearance passed.
- A few exposed light patches remain on the far tree in the right turn. The oak is a little bright and leaf shadows still blend together.

## Round 08 · Dappled shade · kept for review
- Extended oak branches and added leaf sprays on a tree beyond the left fence. Narrowed the sun angle to make leaf shadows clearer, darkened the oak and increased coverage on distant crowns.
- 102,464 scenery triangles plus 2 for the lawn. Play clearance passed.
- Shade covers more of the left lawn than in the picture. The grass still reads a little greener, and distant leaves have sharper outlines. Final bake and packed previews are pending.

## Round 09 · Selected for baking
- Thinned the overhang on the left, warmed and lightened the grass, lifted the shaded cedar, reduced distant leaf contrast and layered leaves across the bright eastern crown.
- 103,450 scenery triangles plus 2 for the lawn. Play clearance passed.
- The grass is still more uniform than in the picture. The far right crown has a small opening near the top and the dog is more stylized.

## Unity integration
- Add the optional JSON entry `leaf` with `n` vertices, `i` indices, byte offsets `p`, `u`, `c`, `x` relative to the end of the padded header, and `w` for 32-bit indices when true (otherwise 16-bit). Read signed 16-bit XYZ divided by 256, normalized unsigned 16-bit UV, and four bytes per color with sRGB RGB and an unused fourth byte.
- Draw both sides in one depth-writing cut-out pass, culling off, blending off. Keep texture alpha above 0.5. Read leaf.png as sRGB with linear alpha, decode vertex RGB from sRGB, and multiply texture RGB by vertex RGB in linear space. Use no live light. Ignore vertex alpha.

## Final package (assembled 2026-12-27 after Codex reached its plan limit; the bake, pack and previews are Codex's)
- Round 09, baked and packed. The pictures in `best/` are drawn from the packed PNG files, not from the unbaked scene. No seams, black leaves or missing parts seen in the main, mirrored, defense and two kick views.
- Triangles: hard 27,958, soft 29,362, tuft 24,886, leaf 21,244: 103,450 in all, plus 2 for the lawn.
- Draw calls for the yard: hard, soft, tuft, leaf and lawn = 5 (sky, bulbs and glow are the game's own).
- Phone files: 5.83 MB (yard.bin 2.06, tile.webp 1.79, ground.webp 1.27, things.webp 0.52, leaf.webp 0.20). Textures: one 2048 (things) and three 1024 (ground, tile, leaf).
- Not tested in Unity or on a phone.

### Unity changes needed (from reading the Unity code)
1. `yard.bin` goes in as `yard.bytes`; the PNGs replace things, ground and tile, and `leaf.png` is new. `tile` is now 1024, not 512.
2. `Art.cs`: add `leaf` to `YardHead` and draw it with a new cut-out version of `Painted` (alpha cut-off 0.5, both sides, depth writing, no blending, picture x `c`).
3. `Setup.cs` imports only `things.png` as color (sRGB). `leaf.png` needs that too, or the leaves will look washed out. Keep its alpha, and check leaves do not thin out in the smaller mip levels.
4. Light: the bake is warmer than before, but `Yard.hlsl` has the light fixed. To match the previews, lawn and tufts need sun x slope = (.947,.621,.348), so SunLight about (1.69,1.11,.62) instead of (1.3,1.04,.73), and SkyLight about (.35,.40,.44) instead of (.50,.50,.47). Those numbers also light the players and the table, so judge them with players in view.
5. The lawn shader's grass, dirt, tile repeat and map numbers are unchanged.

### Left
- The lawn is a little greener and more even than in the picture, the far trees are one soft mass, and the dog is simpler. The big far tree has a small gap near its top in the right kick view.
