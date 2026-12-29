# Shark Attack: the tier 30 prize of the Pool Party pass

Approved by Divyesh on December 29, 2026, 1:27 PM New York, look and name. It comes only from the pass. It is never sold in the Shop.
Divyesh also said season prizes should not be hidden, so nothing about it is a secret any more.

A beach ball pops out of the cup, a pool-toy shark jumps after it, bites it to pieces and dives back into the cup. 2.6 seconds.

## 1. The splash
Replace `BoomCore.cs`, `CupBoom.cs` and `meshes.bytes`. Add `sounds/shark.wav`. The shader and textures did not change.
- Id `shark`, name `Shark Attack`. `boom.Play("shark", ...)` exactly like the others, pots included.
- `CupBoom.Load` has to run before the first play. It hands the shark's shape to `BoomCore`.
- Give it at tier 30 of the pass. Someone who already collected tier 30 should get it too.
- Look at `pictures/shark-match.jpg`: the match camera at .4, .75, .95, 1.3 and 1.9 seconds, top row on them, bottom row on you.

## 2. The float at the end of the pool
In `season-float/`, no question mark any more. Same canvas, so width 352 and offset -224, -203 stay.
| New | Replaces |
|---|---|
| `shark-float.png` | `secret.png` (`pl-secret`) |
| `shark-float-sh.png` | `secret-sh.png` |
| `shark-float-small.png` | `secret-small.png` (Tier 30 button and the "With the pass" strip) |

The shark is 13 taller than the old splash on a phone. It still clears the "30" at 390 x 844 and 360 x 640.

## 3. Words and its page
- Tag under the float: `Shark Attack`, with the usual lock.
- Its page: title `Shark Attack`. Play the real splash with the Shop preview (`../shop-preview/UNITY-PREVIEW.md`, which now has the guys' reactions to it). Once when the page opens, then again on a tap.
- Line under it: `It plays when you sink the die.` Remove `What it looks like stays a secret until you get it.`
- Still picture for while it loads, or anywhere it can't play: `pictures/shark-page.jpg`, 780 x 1132. Small square for the Locker: `pictures/shark-small.jpg`, 280 x 280, same as `pictures/sinks/`.
- Spoken label of the Tier 30 button: `Look at Shark Attack`.

## Checked and not checked
- The Unity motion was run beside the browser version: far cup, near cup and pot. Every piece matched, the shark's bending body included.
- 96 random sinks in the browser game left nothing behind. About 42,000 triangles and 5 draw calls.
- `CupBoom.cs` was only type-checked. Nothing here has run in Unity or on a phone. Look first at the frame rate while the shark bends (10,950 corners each frame), then at its shine.
- Nobody has listened to the sound yet.
