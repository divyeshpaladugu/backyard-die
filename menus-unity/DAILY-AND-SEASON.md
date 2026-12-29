# Daily rewards and season pass for Unity

**Hold on the Season page's look, December 28, 2026, 10:15 PM New York.** Divyesh turned down the water slide version (menus-v39 to v44) as too much like the climb. Three new ones are waiting for a pick (menus-v46: #season1 pool, #season2 vending machine, #season3 board game), so don't build the Season page's look yet. Rewards, order, prices and the daily pop-up haven't changed.

**Power-ups are stickers now (approved December 28, 2026).** Read `STICKERS.md` first. Where this file says card or copies, it means sticker or spares, and its power-up card pictures are out of date.

**Look approved, amounts not.** Divyesh said the layouts below look good on December 28. The coordinator chose to build them now because they are easy to change once playable. What Divyesh asked for: daily rewards, a $4.99 pass with a free side, filled by playing, with card copies in it. The amounts, the theme and the layout are Claude's.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v15/index.html . Options switches the day's state and whether the pass is bought. Leave Options out.
- Exact code: "Daily rewards and the season pass" in `menus-v15/app.js`, and `DAILY`, `TIERS` and `SEASON` in `menus-v15/data.js`.
- Pictures: `screens/season/`, at 390 x 844 points. Positions are left, top, width, height.
- **"Pool Party" and its items are samples.** Keep the season's name, dates, pictures and rewards in one data file.

**Daily and Season are separate now (asked for by Divyesh, December 28, 1:40 PM New York). Divyesh said the new versions look good at 2:33 PM.** See them: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v34/index.html . Code: `day_`, `dayB`, `nudge`, `passIn`, `ssn` in `menus-v34/app.js`. Pictures: `screens/v34/daily.png`, `season.png`. Older pictures in `screens/season/` are out of date for these two.

## Way in

- **Season**: the flamingo on the Play page. Its count is only for Season. The pass is also at the top of the Shop.
- **Daily**: a small calendar at the top right of Play, 334, 110, 46, 46, under the settings gear. A red dot when it's ready.
- The daily pop-up also **opens by itself once**, 0.7 seconds after the player is back on Play with something to collect. Closing it leaves the dot, and it doesn't open itself again that day.

## Daily: a small pop-up over Play

A white card, 23, 189, 344, 466 (14, 102, 332, 436 at 360 x 640), over a dimmed Play page.

- "Today's reward", then a red cup on a table with the die above it and the amount on white tape. **Tapping the cup or "Drop the die" drops the die in, it splashes, and the reward is paid.** The amount shows before you tap, and it is never random. No wheel: Divyesh asked about one, and a wheel looks like gambling to app store reviewers and parents.
- Under it, all seven days in one row. Collected ones are faded with a green tick, and today's is yellow.
- Not played yet: no die, a red "Play a match to get it", and "Miss a day and it waits for you."
- Collected: "See you tomorrow", what tomorrow gives, and Done.
- Last line: "13 of 20 matches this week for 15" with the Diamond Dice picture. Paid by itself when it fills.

| Day | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Gives | 50 Coins | 10 spares | 75 Coins | 10 Diamond Dice | 100 Coins | 15 spares | 200 Coins and 15 Diamond Dice |

One finished online match a day unlocks the next one. Missing a day never resets it. After day 7 it starts again at 1.

## Season: climbing out of a pool

- **1 is at the bottom, 30 at the top**, so you scroll up to see what's coming.
- Pink top with the season's name, "23 days left" and two guys in the season shirt. Then "Free" and "Pass", which stay in place while the list scrolls.
- The flamingo floats on the waterline at your tier. Tiers you've reached are under water, the rest are in the air. Beside it: "Tier 12 in about 2 matches". Both waves drift slowly sideways.
- Down the middle, a red and white depth pole with each number in a small box, yellow once reached.
- Each tier: free on the left, pass on the right (pink), 149 x 80, 88 apart. Tiers with an item (shirt, die, emote, banner, splash) are 148 tall with the picture large.
- The first time ever, it opens at 30 and slides down to you. After that it opens at you.
- Yellow: tap to collect. White or pink: not reached. Faded with a tick: collected. Small lock: needs the pass.
- **60 points a tier.** 15 for a win, 10 for a loss, 30 more for the first match of the day. Matches between friends give none.
- Row at the bottom: "Collect 2" (yellow, only if something is waiting) and "Get the pass $4.99" (red, until bought).
- Tiers 25 and 29 give 500 Coins each on the pass side. No tier is empty.

**Buying** (`season-buy-pass.jpg`): everything in it, then "One payment, never renews." If you've already passed some rows it adds "You get the 11 pass rewards you already reached right away." Then Apple's own purchase screen. Show the price the store returns, not a fixed "$4.99". Restore purchases goes in Settings.

**Totals**: free side 3,000 Coins, 50 Diamond Dice, 60 copies. Pass side 6,000 Coins, 300 Diamond Dice, 120 copies.

## Tap a reward to see it (added December 28)

Asked for by Divyesh, 12:27 PM New York. Exact code: `see`, `passSay` in `menus-v27/app.js`. Picture: `screens/v26/see1.png`.

- Tapping any item on either side opens the Shop's try-on page, reached or not: outfits on one guy, dice turning in 3D, your banner large, emotes playing. Coins, Dice and spares still just collect.
- Under it: "Pass reward, tier 6", one line, then Collect if it's ready, or "Get the pass $4.99", and Back. Back returns to the same spot in the list.
- **The cup explosion stays a secret.** The page shows only the "?" on red, says "Secret cup explosion", and "It plays when you sink the die. What it looks like stays a secret until you get it." Claude's pick: emotes are shown because people should see what they pay for.
- The season's two emotes and its explosion aren't made yet. The mock-up plays other moves.
- Day 7 is 200 Coins and 15 Diamond Dice now, down from 25. That helps pay for the climb.

## Card copies (`pick-a-card.jpg`)

Copies from daily rewards and the season go on one card the player picks, straight after collecting. Closing it without picking keeps them, with a yellow "Put 10 spares on a sticker" in the pop-up and the Season page, and the red dot on. Never lose them. These copies can't be given to a House.

## After a match

See `WIN-SCREEN.md`. Season shows there as one reward. Today's reward isn't there any more.

## Pictures

`flamingo.png`, `p-mullet.png`, `p-bearded.png` (the two guys in the season shirt), `sh-flamingo.png`, `die-beach.png`, `die-pool.png`, `em-new1.png`, `em-new2.png`, `bo-new.png`, all in `pictures/`. Behind the guys: `backgrounds/yard-table.jpg`. The dark blue figures with a question mark stand for two emotes and a cup explosion nobody has made yet. The pass can't go on sale until they exist.

Checked in a browser at 390 x 844 and 360 x 640, not on a real phone.
