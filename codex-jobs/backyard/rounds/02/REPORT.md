# Backyard rebuild

## Round 01 · Rejected
- Added a procedural cut-out leaf atlas, rough crowns and baked leaf colors. Removed the cooler and grill, cleared two shrubs and shortened the grass.
- 74,092 triangles across the four packed mesh groups, plus 2 for the game lawn.
- The crown material was missing, leaving white centers across the views. Five leaf vertices crossed the play boundary. The trunk was still too central.

## Round 02 · Kept for review
- Restored green crown interiors, added finer distant leaf clusters, rebuilt the oak at the left edge with roots and bark, and verified play clearance including card corners.
- 83,835 scenery triangles (29,291 hard, 19,040 soft including distant trees, 16,380 tuft, 19,124 leaf), plus 2 for the game lawn.
- The dark fence and light leaks stand out most. Bark cracks are heavy, distant foliage still looks sharp, the lawn is flat, the house lacks detail and the cream chair is missing from the main view.

## Unity integration
- Add the optional JSON entry `leaf` with `n` vertices, `i` indices, byte offsets `p`, `u`, `c`, `x` relative to the end of the padded header, and `w` for 32-bit indices when true (otherwise 16-bit). Read signed 16-bit XYZ divided by 256, normalized unsigned 16-bit UV, and four bytes per color with sRGB RGB and an unused fourth byte.
- Draw both sides in one depth-writing cut-out pass, culling off, blending off. Keep texture alpha above 0.5. Read leaf.png as sRGB with linear alpha, decode vertex RGB from sRGB, and multiply texture RGB by vertex RGB in linear space. Use no live light. Ignore vertex alpha.
