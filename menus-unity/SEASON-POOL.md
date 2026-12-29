# The Season page: the pool, rebuilt

**Build this (December 29, 2026, menus-v56). It replaces every earlier pool.** Divyesh, 12:57 AM New York, about v54: "this looks like amazing... this is like what we should do, like with this overall design. But just make sure every single aspect of it looks the best it can." Four reviewers then nitpicked all of it, and v55 is the result.

**If you already started from v54, this changed:** all 13 `pool-*.png` pictures, `duo`, `rings` and `secret` (each with its `-sh`), the Beach ball die picture (`die-beach.png`), and the lines marked NEW below.

**v56 changes only the pass reward list and two spacing rules** (marked v56). No pictures changed after v55.

- See it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v56/index.html#season1
- Screens: `screens/v56/season-*.png`. Exact code: `S5[1]`, `q5`, `ssn5` in `menus-v56/app.js`, "1 pool" in `style.css`.
- Art: `pictures/season-pool/`. The old art is in its `old-v46` folder; don't use it.

Sizes are for a screen 390 wide. Up and down is measured from the middle of the screen. Everything was drawn by one camera, 40 degrees down, so don't mix in pictures from another angle.

## The pool

- `pool-0.png` to `pool-12.png` side by side, each 388 x 960, centered up and down. The page is 5,044 wide. It slides left and right only.
- It has three parts with a bridge between them: Shallow End (tiers 1 to 10), Deep End (11 to 20), Splash Zone (21 to 30). Names, bridges, high dive and slide are in the pictures.
- Tiers sit in four stretches. The high dive has a gap of its own between 15 and 16.

| Tiers | Starts at | Length | Free floats | Pass floats |
|---|---:|---:|---|---|
| 1 to 10 | 184 | 1,404 | `fa`, `fc` | `pa`, `pc` |
| 11 to 15 | 1,684 | 744 | `fd`, `fb` | `pd`, `pb` |
| 16 to 20 | 2,556 | 744 | `fb`, `fd` | `pb`, `pd` |
| 21 to 30 | 3,396 | 1,448 | `fe`, `ff` | `pe`, `pf` |

Inside a stretch, a plain tier counts 1, a tier with a named item 1.3, and the player's guys 1.15. Divide the length by the total. v56: the guys count 1.45 instead of 1.15 when the tier they're working on has a named pass item, so his ring doesn't cover its name. The guys take their space just before the tier they're working on, so the pictures never have to move.

## v56: the pass rewards, tier by tier

Prizes at 1, 7, 13, 19, 25 and 30, so one is always coming up. This was our pick, so Divyesh may change it; keep it in one easy-to-edit list. The free side and all totals are unchanged (pass: 6,000 Coins, 300 Diamond Dice, 120 spares).

| Tier | Pass | Tier | Pass | Tier | Pass |
|---:|---|---:|---|---:|---|
| 1 | **Flamingo shirt** | 11 | 50 Diamond Dice | 21 | 50 Diamond Dice |
| 2 | 500 Coins | 12 | 500 Coins | 22 | 500 Coins |
| 3 | 20 spares | 13 | **Beach ball die** | 23 | 20 spares |
| 4 | 50 Diamond Dice | 14 | 20 spares | 24 | 500 Coins |
| 5 | 500 Coins | 15 | 500 Coins | 25 | **Lounge banner** |
| 6 | 50 Diamond Dice | 16 | 50 Diamond Dice | 26 | 50 Diamond Dice |
| 7 | **First emote** | 17 | 500 Coins | 27 | 500 Coins |
| 8 | 500 Coins | 18 | 20 spares | 28 | 20 spares |
| 9 | 20 spares | 19 | **Second emote** | 29 | 500 Coins |
| 10 | 500 Coins | 20 | 500 Coins | 30 | **Secret splash** |

If anyone already has season progress saved, make sure a reward they collected before can't be collected twice and a prize that moved isn't lost.

v56: draw named pass floats and their tags in front of the guys' ripples.

## Each reward

- Free: anchor 74 above the middle. Pass: 158 below. Plain ones zigzag by about 15. Named items sit 8 lower, the secret splash 14 lower.
- **Each float is two pictures: the float and its shadow (`-sh`). Draw every shadow first, then every float,** so a shadow only falls on water and never on a neighbor's coins.
- They bob 5 up and 2 right with a 1.2 degree tilt over 5 seconds, not in step. The shadow bobs with its float.

| Float | Width | Left and top from the anchor |
|---|---:|---|
| plain (`fa` to `ff`, `pa` to `pf`) | 184 | -104, -64 |
| `melon` (free, named) | 176 | -88, -68 |
| `shell` (pass, named) | 257 | -159, -120 |
| `secret` (tier 30, pass; it is the prize itself) | 352 | -224, -203 |

- Coins: 150 and 200 use `coin-stack.png`, 500 uses `coin-heap.png`, so the pass never looks smaller than free. NEW: 500 is 94 wide so its float shows all round. If the new 3D coins and Diamond Dice are ready, use those the same way.
- Banners are real cloth between two poles: `hang-towel.png`, `hang-lounge.png`, 122 wide (NEW), so the poles stand on the float.
- Tag under each: white for free, pink #FF9DBD for the pass, with the same small lock on every pass reward until it's bought.
- **Ready:** yellow tag and a red Collect. **Collected:** the float is empty with a big green check. NEW: the tag keeps a small picture of the reward, 22 wide, beside the amount.
- Tier numbers: 40 x 34 on the rope, 28 below the middle, white, yellow once reached. NEW: the tier being worked on is red, 50 x 42, with a white number. The 30 sits 14 higher, clear of the splash.

## The two guys

- One on each side of the rope, each sitting in his own ring. NEW: no rope between them. `duo.png` with `duo-sh.png`, 336 wide, left -204, top 248 above the middle.
- **Show the player's own guys in what they have on.** Best is to pose the real models: every bone's direction is in `guys-in-rings.py` (`FLOAT_CHILL` for the first, `FLOAT_PHONE` for the second), over `rings.png`, which is the same picture without them.
- Red torn sign between them: "Tier 12, in about 2 matches".
- Ideas for the game, not in the mock-up: they paddle to the new spot when a tier is reached, and at tier 30 they go down the slide.

## Always in place

- As before: title, days left, close, "Free" and "Pass" on the left edge, Collect and Get the pass at the bottom. "Free" is 246 above the middle, "Pass" 254 below.
- New, top right: a "Tier 30" button with `secret-small.png` that slides to the end. At the end it moves to the left side, shows the first guy's face and the current tier, and slides back.
- New, above the buttons until the pass is bought: a pink strip, "With the pass", with the shirt, first emote, beach ball die, all the pass's coins (6,000) and Diamond Dice (300) added up, and the secret splash. Tapping a named item shows it.
- Screens under 760 tall: the Tier 30 button becomes a small tag at the bottom right. Under 790 the strip is hidden.

## Why things are the way they are

- One water: slide, jets and wet pad use the pool's blue and its thin light lines, stretched the way the water runs. White only where water lands.
- The slide has no splash of its own, just flat foam, so the tier 30 prize has the only big splash.
- Steps run the full width of the pool, so both sides have them. The locks on the rewards say what's locked; no chain, because one of the guys floats on the pass side.
- Palms stand in planters, because this is a pool and not the beach. The lifeguard and a ladder are at the deep end.
- The Beach ball die now has a beach ball's panels meeting in the middle of the top. Color its 3D version the same way: six equal wedges round the up axis, in the order red, white, blue, white, yellow, white.

## Not made yet

The two new emotes and the secret splash effect itself. Checked only in a browser at 390 x 844, 430 x 932, 360 x 640 and 1280 wide, not on a real phone.
