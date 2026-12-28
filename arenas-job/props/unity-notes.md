# How the table, cups, water and Big pots are made in the Unity game

Read on Dec 28, 2026 from the Unity project at commit 3915a5c. Nothing there was changed. Sizes and rules below come from the code. Lines marked **Suggestion** are advice, and none of it has been tried in Unity.

## 1. What makes each one

No model files at all. Everything is a mesh built by code when the game opens.

| Thing | Made by | Called from |
|---|---|---|
| Table | `Art.BuildTable` in `Game/Art.cs:95` | `Game.Awake`, `Game/Game.cs:58` |
| Cup and water | `Art.BuildCup`, `Game/Art.cs:113` | `Game/Game.cs:64`, four times |
| Big pot | `Art.Pot`, `Game/Art.cs:121` | same line, one per cup, hidden until used |
| Lids power-up | `Art.Lid`, `Game/Art.cs:170` | `Game/PowerLooks.cs:17` |

- Movement of cups, pots and water: end of `Game.Draw`, `Game/Game.cs:263-274`.
- Sizes: `Core/Toss.cs:8` (table and cups) and `Core/PowerUps.cs:73-78` (pots). The match physics uses the same numbers, and so does the server.
- **The Unity pot already has no red stripe.** It is plain steel.
- All four cups are red on both sides. The blue colors in `BuildCup` are never used.

## 2. Sizes

**Units: feet. 1 Unity unit = 1 foot.** y is up, ground is y = 0, the table's middle is x = 0, z = 0.

The match is right-handed with z towards your own end. Unity is left-handed, so z is flipped when drawn: match (x, y, z) becomes Unity (x, y, -z). In Unity your own end is at -z.

### Table

| Part | Size x, y, z | Center |
|---|---|---|
| Top | 4 x 0.1 x 8 | (0, 2.45, 0), so its surface is y = 2.5 |
| Center line | 3.96 x 0.006 x 0.045 | (0, 2.504, 0) |
| End aprons (2) | 4 x 0.42 x 0.13 | (0, 2.19, ±3.935) |
| Side aprons (2) | 0.13 x 0.42 x 7.74 | (±1.935, 2.19, 0) |
| Legs (4) | 0.36 x 1.98 x 0.36 | (±1.80, 0.99, ±3.80) |
| End braces (2) | 3.28 x 0.3 x 0.14 | (0, 0.72, ±3.80) |
| Side braces (2) | 0.14 x 0.3 x 7.28 | (±1.80, 1.12, 0) |
| Bolts (32) | radius 0.026, length 0.03 | on the aprons at y = 2.27 and 2.10, by each leg |

Must stay: the surface at y = 2.5, flat, exactly 4 x 8. The die bounces on it and falls at that edge. These flat pictures sit just above it, so nothing in the top may rise more than about 0.01: scorch mark 0.011, last-toss ring 0.012, die shadow 0.016. The center line's top is 0.007.

### Cup

| | |
|---|---|
| Height | 0.62 |
| Radius at the top | 0.27 |
| Radius at the bottom | 0.1998 (0.74 of the top) |
| Rim | diamond-shaped ring, ±0.028 around radius 0.27 and y = 0.62, so 0.298 at its widest and 0.648 at its highest |
| Base | radius 0.1998, 0.03 thick, center y = 0.02 |
| Opening in the physics | the die's center must be within 0.2322 (0.86 of the radius) |
| Centers | x = ±1.62, z = ±3.6, standing on y = 2.5 |

The physics treats the cup as a straight cylinder of radius 0.27.

### Big pot

The size depends on the card level. Level 1 is twice a cup's width.

| Level | Width | Radius | Opening radius (physics) | Center x | Center z |
|---|---|---|---|---|---|
| 1 | 2.0 cups | 0.540 | 0.389 (0.72 of the pot) | ±1.460 | ±3.460 |
| 8 | 2.3 cups | 0.621 | 0.404 (0.65 of the pot) | ±1.379 | ±3.379 |

- Levels between go in equal steps. The height is always 0.775 (1.25 cups).
- The center moves inward so the pot's wall just touches both table edges.
- The mesh is built at a **cup's** radius, 0.27, and the game stretches it sideways by 2 to 2.3. Today's outline before stretching: wall radius 0.2619 at the bottom and 0.27 at the top, rim ±0.017 wide and ±0.03 tall, handles at x = ±0.29, y = 0.589.
- After stretching at level 1, today's handles reach about 0.73 from the middle, so they hang about 0.19 past the table's edge.
- Only the two pots at the end being aimed at appear, and only while the tosser's Big pots is on.

**The approved picture and the physics differ.** The picture's plan had an opening of about 0.8 of the pot's width. The physics uses 0.72 for the die's center at level 1. A die is about 0.11 from center to side in the physics, so 0.8 can look right without a rule change. Actually making sinks easier means changing `PowerUps.Opening` or the 0.86 for cups in `Core/Toss.cs:124`, on the server and the apps together. New models alone change nothing about how hard it is.

## 3. Shader, pictures and light

All of these use `BackyardDie/Lit` (`Shaders/Lit.shader`). Color = vertex color x `_Color` x `_MainTex`, then lit by this, from `Shaders/Yard.hlsl`:

```hlsl
half3 Daylight(half3 color, half3 normal, float3 world, half sun, half open)
{
    Light main = GetMainLight(TransformWorldToShadowCoord(world));
    half3 sky = lerp(_PlaceBounce, _PlaceSky, normal.y * .5 + .5);
    return color * (sky * open + _PlaceSun * saturate(dot(normal, main.direction)) * main.shadowAttenuation * sun);
}
```

- `light.json` gives `sun`, `sky` and `bounce`. `Art.BuildPlace` sets them as the global shader values `_PlaceSun`, `_PlaceSky` and `_PlaceBounce`, in linear light. `sunFrom` turns the one directional light, which also casts the shadows. Its own color is not used.
- So new models that use `Lit` match every arena by themselves. **Don't bake sun or shadows into them.** Soft darkening in corners is fine.
- `Lit` has no shine, no reflections, no normal map and no roughness. Steel will look like flat gray paint unless soft light and dark bands are painted into its picture, or a new shader is made. A new shader also has to be added to the list in `Editor/Setup.cs`.
- Pictures used today: only the wood, painted by code. Top 512 x 1024 (`#dccfb6` with `#9a7f5c` grain and a seam down the long middle), sides 128 x 512 (`#e6ddcb`, `#94795a`). The UVs run 0 to 1 over each face of each box.
- Plain colors: cup `#d8321f`, cup base `#a82416`, rim `#ffffff`, water `#a9dcec`, pot `#b9c2c9`, pot base and handles `#7d878f`, pot rim `#e6ebee`, bolts `#6b5a45`, center line `#8a7355`.
- Water is an opaque, flat disc. It is not see-through.
- The project works in linear color. Pictures are normal sRGB. Vertex colors must be linear, or plain white.
- Cup and pot walls are a single sheet drawn from both sides. Models with real inside walls can use normal one-sided drawing.
- Shadows: one 2048 map over 45 feet, soft. Very thin parts won't cast a clear shadow.

## 4. What moves, and the pivots to keep

```
Corner (cups[i])      moves, hops, leans and tips. Pivot: middle of the bottom, on the table top
  Cup  (mugs[i])      never scaled. Hidden while the pot shows
  Pot  (pots[i])      scaled (width, 0.8 to 1, width). Hidden otherwise
  Water (water[i])    one disc shared by cup and pot. Moved and scaled by itself
  Lid  (lids[i])      scaled (width, 1, width), sits 0.03 above the top
```

Keep: cup, pot and water as **separate** meshes, each with its origin at the middle of the bottom. For the water, the origin is the middle of the disc.

The code that moves them (`Game/Game.cs`, laid out for reading, with short names):

```csharp
// hop: speed starts at 5 * jump, gravity 32
hop = Max(0, hop + hopV * dt);  hopV = hop > 0 ? hopV - 32 * dt : 0;
// wobble when hit: a spring
leanV += (-240 * lean - 9 * leanV) * h;  lean += leanV * h;
// tipping over: goes to 1 at rate 11, back to 0 at rate 6
tip += ((tipped ? 1 : 0) - tip) * (1 - Exp(-dt * (tipped ? 11 : 6)));
// the pot pops up with a springy overshoot
potV += ((pot ? 1 - potUp : -potUp) * 260 - potV * 14) * dt;
float width = pot ? PotWidth(level) * LerpUnclamped(.55f, 1, potUp) : 1;
pots[i].localScale = new Vector3(width, LerpUnclamped(.8f, 1, potUp), width);
// lean and tip turn the whole corner around its bottom, and lift it so it rests on its side
var l = lean + fall * (tip * 1.5f);  float a = Min(1.55f, l.magnitude);
position = (px, 2.5 + hop + Sin(a) * .27f * width * .9f, -pz);
rotation = AngleAxis(a, (l.y, 0, -l.x));
// water
float full = level * (1 - tip);          // not drawn at .08 or less
water.localPosition = (0, .1f + (height - .1f) * full, 0);   // height: cup .62, pot .775
water.localScale = pot ? width * .95f / .9f : .8f + .2f * full;   // all three directions
```

- **Water level:** 1 at the start of each turn, which is level with the very top (y = 0.62 in a cup, 0.775 in a pot). A sink sets it to 0.6, which is y = 0.412 in a cup and 0.505 in a pot.
- **Water disc:** built at radius 0.243. In a cup it is drawn at 0.243 when full and 0.224 after a sink. In a level 1 pot it is 0.513.
- **Thick walls need care.** At radius 0.513 the water leaves only 0.027 for the pot's wall at level 1. With a thicker wall or lip the water would poke into it, so the number `.95` has to come down to the new inside radius divided by the outside radius. The full level should also drop a little, so water doesn't cover a rounded lip.
- **Sink splash:** the basic sink has no splash of its own, only the water dropping to 0.6 and the sound. Bought cup explosions add a hop (jump about 0.5 to 1.2) and set the water level (0.35 or 0.6). They start at the table top and don't touch the cup's mesh.
- **The die after a sink** floats at 0.16 + (height - 0.1) x level above the table, drawn at 0.73 size. The inside must be open down to there.
- **Tipped:** the 0.9 in the lift fits today's thin rim. A thicker lip may dip into the table, so that number may need to change.
- **Lights Out explosion** swaps the material of every renderer in the corner. It handles **one material per renderer**, so don't give one mesh several materials.
- **Lids** are a dome 1.06 cup radii wide with an edge of 1.14. A lip wider than that would stick out from under the lid.

## 5. Easiest format to load

**Suggestion: one `props.bytes` file plus PNG pictures**, in a new folder `Resources/Props/`.

- Not `yard.bytes`: it has no normals (every one points up), and its positions are rounded to 1/256 foot. Both are bad for small round things.
- FBX and OBJ would work, but nothing in the game loads them today. The importer adds its own scale and axis changes to check.
- The game already has a good layout for this: `Resources/Booms/meshes.bytes`, read by `CupBoom.Read` in `Game/Booms/CupBoom.cs:158`. It holds several named meshes with full-precision positions and normals.

The layout, little-endian:

```
int32   how many meshes
for each mesh:
  string  name            one length byte, then UTF-8 (for names under 128 bytes)
  int32   n               corners, at most 65535
  byte    has uv (0 or 1)
  byte    has color (0 or 1)
  float32 x 3n            positions, feet, match axes (right-handed, y up)
  float32 x 3n            normals, same axes
  float32 x 2n            uv, only if has uv. v = 0 is the bottom of the picture
  float32 x 3n            colors, linear, only if has color
  int32   how many indices
  uint16 x that           triangles, counterclockwise seen from outside
```

The explosions flip z while drawing. Normal objects can't, so a loader for props must flip z on positions and normals and swap two corners of each triangle, as `Art.ReadPart` does for the yard. In short: `z = -z`, then swap `t[i + 1]` and `t[i + 2]`.

From Blender (z up) to these axes: `x = bx, y = bz, z = -by`.

**Suggested meshes and names**, one material each:

| Name | Built at | Notes |
|---|---|---|
| `table` | its real place in the world | all wood and bolts in one mesh, one picture. Today it is about 46 separate objects, so this is also cheaper to draw |
| `cup` | radius 0.27, height 0.62, origin at the bottom | wall, rim and inside in one mesh |
| `pot` | see below, origin at the bottom | steel, lip and handles in one mesh |
| `water` | flat, facing up, origin in the middle | radius 0.243 keeps today's code working |

**Pot width:** today's code stretches the pot by 2 to 2.3. The simplest is to model it at its real level 1 size (radius 0.54, height 0.775), then divide x and z by 2 when saving, and correct the normals for that. It then drops into today's code unchanged, and round parts are only 15% wider at level 8. Keep the lip's outside at 0.54, because that is where the die bounces and where the table ends.
