# The Season page: the pool, rebuilt

**Build this (December 29, 2026, menus-v54). It replaces the whole v46 pool.** Divyesh liked the pool idea but said it was "not executed well": the guys standing on the raft, and a cup whose water didn't come out of it. Three reviewers judged it over three rounds. Divyesh has not said yes to this version yet. Rewards, order, price, totals and tapping a reward to see it (`DAILY-AND-SEASON.md`) haven't changed.

- See it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v54/index.html#season1
- Screens: `screens/v54/season-*.png`. Exact code: `S5[1]`, `q5`, `ssn5` in `menus-v54/app.js`, "1 pool" in `style.css`.
- Art: `pictures/season-pool/`. The old art is in its `old-v46` folder; don't use it.

Sizes are for a screen 390 wide. Up and down is measured from the middle of the screen. Everything was drawn by one camera, 40 degrees down, so don't mix in pictures from another angle.

## The pool

- `pool-0.png` to `pool-12.png` side by side, each 388 x 960, centered up and down. The page is 5,024 wide. It slides left and right only.
- It has three parts with a bridge between them: Shallow End (tiers 1 to 10), Deep End (11 to 20), Splash Zone (21 to 30). Names, bridges, high dive and slide are in the pictures.
- Tiers sit in four stretches. The high dive has a gap of its own between 15 and 16.

| Tiers | Starts at | Length | Free floats | Pass floats |
|---|---:|---:|---|---|
| 1 to 10 | 184 | 1,404 | `fa`, `fc` | `pa`, `pc` |
| 11 to 15 | 1,684 | 744 | `fd`, `fb` | `pd`, `pb` |
| 16 to 20 | 2,556 | 744 | `fb`, `fd` | `pb`, `pd` |
| 21 to 30 | 3,396 | 1,428 | `fe`, `ff` | `pe`, `pf` |

Inside a stretch, a plain tier counts 1, a tier with a named item 1.3, and the player's guys 1.15. Divide the length by the total. The guys take their space just before the tier they're working on, so the pictures never have to move.

## Each reward

- Free: anchor 74 above the middle. Pass: 158 below. Plain ones zigzag by about 15. Named items sit 8 lower, the secret splash 20 lower.
- **Each float is two pictures: the float and its shadow (`-sh`). Draw every shadow first, then every float,** so a shadow only falls on water and never on a neighbor's coins.
- They bob 5 up and 2 right with a 1.2 degree tilt over 5 seconds, not in step. The shadow bobs with its float.

| Float | Width | Left and top from the anchor |
|---|---:|---|
| plain (`fa` to `ff`, `pa` to `pf`) | 184 | -104, -64 |
| `melon` (free, named) | 176 | -88, -68 |
| `shell` (pass, named) | 257 | -159, -120 |
| `secret` (tier 30, pass; it is the prize itself) | 352 | -224, -203 |

- Coins: 150 and 200 use `coin-stack.png`, 500 uses `coin-heap.png`, so the pass never looks smaller than free. If the new 3D coins and Diamond Dice are ready, use those the same way.
- Banners are real cloth between two poles: `hang-towel.png`, `hang-lounge.png`, 142 wide.
- Tag under each: white for free, pink #FF9DBD for the pass, with the same small lock on every pass reward until it's bought.
- **Ready:** yellow tag and a red Collect. **Collected:** the float is empty with a big green check.
- Tier numbers: 40 x 34 on the rope, 28 below the middle, white, yellow once reached. The 30 is 64 further left, clear of the splash.

## The two guys

- One on each side of the rope, each sitting in his own ring, tied together. `duo.png` with `duo-sh.png`, 336 wide, left -204, top 248 above the middle.
- **Show the player's own guys in what they have on.** Best is to pose the real models: every bone's direction is in `guys-in-rings.py` (`FLOAT_CHILL` for the first, `FLOAT_PHONE` for the second), over `rings.png`, which is the same picture without them.
- Red torn sign between them: "Tier 12, in about 2 matches".
- Ideas for the game, not in the mock-up: they paddle to the new spot when a tier is reached, and at tier 30 they go down the slide.

## Always in place

- As before: title, days left, close, "Free" and "Pass" on the left edge, Collect and Get the pass at the bottom. "Free" is 246 above the middle, "Pass" 254 below.
- New, top right: a "Tier 30" button with `secret-small.png` that slides to the end. At the end it moves to the left side, shows the first guy's face and the current tier, and slides back.
- New, above the buttons until the pass is bought: a pink strip, "With the pass", with the shirt, first emote, beach ball die, second emote and secret splash. Tapping one shows it.
- Screens under 760 tall: the Tier 30 button becomes a small tag at the bottom right. Under 790 the strip is hidden.

## Not made yet

The two new emotes and the secret splash effect itself. Checked only in a browser at 390 x 844, 430 x 932, 360 x 640 and 1280 wide, not on a real phone.
