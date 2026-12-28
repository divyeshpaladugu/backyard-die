# Cup explosions for the Unity game

What plays when a die sinks in a cup. Looks only: no effect on the die, the score or the timing of a match. Divyesh said to keep all eight. They have not yet answered on the more detailed versions in here or on the sounds, so small changes may follow.

Watch them here: https://raw.githack.com/divyeshpaladugu/backyard-die/dfd7d0d8fb/cup-explosions/index.html

## Files
- `BoomCore.cs`: how every piece moves. No Unity types in it.
- `CupBoom.cs`: loads the shapes, plays the sound and draws. Put one on an empty object.
- `CupBoom.shader`: every surface.
- `meshes.bytes`: all 26 shapes. Import as a TextAsset.
- `textures/`: six pictures. Import all as color (sRGB), keep the alpha, and turn off "Non-Power of 2" resizing for `dice.png`. `melon.png` is 2048 wide.
- `sounds/`: eight clips, 44.1 kHz mono. Keep the names, they match the ids.
- `pictures/`: how each should look. In the two sink sheets each explosion is shown at 0.4, 0.8 and 1.3 seconds.

## Playing one
```
boom.Load();   // while the match loads
boom.Play("watermelon", new Vector2(1.62f, -3.6f), near: false, seed, color1, color2, (jump, level) => { /* the cup's own jump */ });
```
- Ids: `cannonball`, `game-day`, `watermelon`, `roman-candle`, `dice-storm`, `twister`, `flamingo`, `lights-out`.
- Call it on the frame the die counts as sunk. Sound and motion share that start. Keep the game's own splash and cheer, the clips are leveled to play with them.
- `cup` is in the browser game's space: x is 1.62 or -1.62, z is 3.6 or -3.6. `near` is true for the two cups on the end of the player holding the phone, and makes the explosion smaller so it does not fill the screen. In a match against a person, each phone passes its own `near`.
- `seed` has to be the same on both phones. Take it from the match, for example the throw number mixed with the match id.
- The explosion belongs to the player who sank the die, and both players see it. Send its id with the player's look.
- `color1` and `color2` are only for Game Day.
- `hop` is `plunk()` in the browser game: set the cup's jump and water level, no extra splash.

## Fit it to the project
1. `ToWorld` turns the browser's space into the world. It starts as a plain mirror in z. Set it to whatever the die and cups already use, before `Load`.
2. The camera must not change. No zoom, shake or slow motion.
3. **Lights Out:** the dark sheet is drawn at render queue 3050. While `boom.Dark` is above 0, draw the cup that was hit and the die in it at queue 3056, so they stay lit. The names and buttons are not darkened.
4. The shader has the browser's fixed light. If the yard's light numbers were changed, change `_Sun`, `_Sky` and `_Ground` to match.
5. The surfaces for the dark, the beams and the glowing dots are the ones to judge by eye. The browser mixes light in sRGB and Unity in linear, so I matched them with a power curve that has not been seen on a screen.
6. Move the materials in `CupBoom.Load` if the project has its own way of keeping shaders in a build. The shader must be referenced, or it is left out.

## Limits they keep
Over within 2.65 seconds, nothing left behind, at most 13 draw calls and about 45,000 triangles in the preview. Watermelon is the heaviest, then Cannonball.

## Checked and not checked
- `BoomCore.cs` was run against the browser version with the same seed, at both ends of the table, every tenth step. Position, turn, size and color of every piece matched, except the glowing dots in Lights Out, which were not compared.
- `CupBoom.cs` was type-checked against stand-ins for Unity's classes, and the shader's syntax was checked with stand-ins for Unity's helpers.
- Nothing has been run in Unity or on a phone. Look first at Cannonball (bending shape), Lights Out (blending) and the frame rate of Watermelon.
