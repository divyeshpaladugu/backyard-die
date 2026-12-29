# The Season page: one long pool

**Build this (December 28, 2026, menus-v46).** Divyesh, 10:17 PM New York: "we should definitely go with the pool." They asked if it should go left and right or up and down. Claude advised left and right, because the climb already goes up and down. Divyesh hasn't confirmed that part, so keep the direction easy to change. This replaces "Season: climbing out of a pool" in `DAILY-AND-SEASON.md`. The rewards, order, price, buying page, totals and tapping a reward to see it, all in that file, haven't changed.

- See it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v46/index.html#season1 (the 1, 2, 3 switch is only for the mock-up)
- Pictures of it: `screens/v46/season-*.png`
- Exact code: `S5[1]`, `q5`, `ssn5` in `menus-v46/app.js`, and "1 pool" at the end of `style.css`

All sizes are for a screen 390 wide. Up and down is measured from the middle of the screen, so taller phones only see more deck.

## The pool

- Background: `pictures/season-pool/pool-0.png` to `pool-11.png`, side by side from the left, each 384 x 960, centered up and down. The page is 4,384 wide, so the last picture is cut off after the giant cup.
- It only slides left and right. It opens with your raft in the middle of the screen, and it remembers where you were after you collect or look at something.
- Tier 1 starts at 136 from the left. A tier is 114 wide, or 171 when either side has an item with a name. Your raft takes 199 between the last tier you reached and the next one.

## At each tier

| Part | Where and how |
|---|---|
| Number | On the rope, at the middle. 42 x 36, white, yellow once reached |
| Free reward | Center 128 above the middle, on the far side of the rope |
| Pass reward | Center 140 below the middle, on the near side |
| Zigzag | Plain rewards sit 26 higher on odd tiers and 24 lower on even ones, the other way round on the pass side. Named items sit 6 lower |

| Float | Picture | Width | Left and top from its center |
|---|---|---:|---|
| Free, plain | `f-free.png` | 134 | -67, -54 |
| Pass, plain | `f-pass.png` | 134 | -67, -54 |
| Free, named item | `f-melon.png` | 178 | -89, -68 |
| Pass, named item | `f-flam.png` | 206 | -114, -104 |

- Every float has a flat shadow 5 right and 9 down, #0B5F9C at a third, and bobs 6 up and 2 right with a 1.6 degree tilt over 5 seconds, not in step.
- The reward's picture stands on the float, 68 wide (118 for a named item), with its amount or name on a tag under it: white for free, pink #FF9DBD for the pass.
- **Ready:** yellow tag with a red Collect under it. **Collected:** picture at 55% with a green check. **Pass not bought:** a small ink lock on named items only.

## You

The yellow raft, `f-boat.png`, 196 wide, on the rope, with the player's own two guys standing on it. Under it is a red torn sign: "Tier 12, in about 2 matches". At the end it says "You did it, All 30 tiers" and waits just before tier 30. The mock-up dresses the guys in flamingo shirts, but the app should use what they have equipped.

When a tier is reached, let the raft float over to its new spot. (Claude's idea, not in the mock-up.)

## Always in place

- Top left: "Pool Party" on blue and "23 days left" on white. Top right: close.
- Left edge: "Free" at 264 above the middle, "Pass" with a lock at 234 below it. It says "Your pass" once bought.
- Bottom: yellow "Collect 2" and red "Get the pass $4.99", as before.

## Not made yet

The two new emotes and the secret splash are still stand-ins. Only checked in a browser at 390 x 844 and 360 x 640, not on a real phone.
