# Daily rewards and season pass for Unity

**Power-ups are stickers now (approved December 28, 2026).** Read `STICKERS.md` first. Where this file says card or copies, it means sticker or spares, and its power-up card pictures are out of date.

**Not approved.** Divyesh has seen these and hasn't answered on them. The coordinator chose to build them now because they are easy to change once playable. What Divyesh asked for: daily rewards, a $4.99 pass with a free side, filled by playing, with card copies in it. The amounts, the theme and the layout are Claude's.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v15/index.html . Options switches the day's state and whether the pass is bought. Leave Options out.
- Exact code: "Daily rewards and the season pass" in `menus-v15/app.js`, and `DAILY`, `TIERS` and `SEASON` in `menus-v15/data.js`.
- Pictures: `screens/season/`, at 390 x 844 points. Positions are left, top, width, height.
- Same sheet, title, close button and tab row as `HOUSE.md`, but with two tabs, **Daily** and **Season**, each 185 x 56.
- **"Pool Party" and its items are samples.** Keep the season's name, dates, pictures and rewards in one data file.

## Way in

- Play page (`play-with-season-button.jpg`): the flamingo with "Season" on white under it, 10, 594, 60, 56, left of the match type. Invite is on the right. It opens Daily until today's reward is collected, then Season.
- Red dot, 15, when anything is waiting.
- The pass is also at the top of the Shop.

## Daily

Seven boxes, four then three, each 84 x 115 with 7 between. Day 7 is twice as wide.

| Day | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Gives | 50 Coins | 10 copies | 75 Coins | 10 Diamond Dice | 100 Coins | 15 copies | 200 Coins and 15 Diamond Dice |

- One finished online match a day unlocks the next box. **Missing a day never resets it.** After day 7 it starts again at 1.
- Today's box is yellow. Collected ones fade to a third with a green tick.
- Under the boxes: "Play today's match" (red, `daily-to-play.jpg`), or "Collect 75 Coins" (yellow, `daily-collect.jpg`), or nothing, with the words changed to "Got today's. Tomorrow: 75 Coins." (`daily-got.jpg`).
- **This week**: a bar for 20 matches, 15 Diamond Dice, paid by itself when it fills.

## Season

- Title is the season's name with "23 days left" beside it. A picture on top, 358 x 168, scrolls away. "Free" and "Pass" stay at the top.
- 30 rows, 88 each: free reward (143 x 80), a tape measure with the number (56 wide), pass reward (143 x 80). The tape fills yellow down to where you are, part way through the current row.
- **60 points a row.** 15 for a win, 10 for a loss, 30 more for the first match of the day. Matches between friends give none.
- Yellow box: tap to collect. Grey: not reached. Faded with a tick: collected. Small lock: needs the pass.
- It opens at the picture the first time, then at your row.
- Row at the bottom, 0, 700, 390, 70: "Collect 2" (yellow, only if something is waiting) and "Get the pass $4.99" (red, until bought).
- Rows 25 and 29 give 500 Coins each on the pass side. No row is empty on either side.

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

Copies from daily rewards and the season go on one card the player picks, straight after collecting. Closing it without picking keeps them, with a yellow "Put 10 copies on a card" at the top of the sheet and the red dot on. Never lose them. These copies can't be given to a House.

## After a match (`match-over.jpg`)

Under the Coins: the season bar with "Season tier 12: 40 / 60" and the points won, then "Today's reward: 75 Coins" in yellow if it is ready. It collects right there.

## Pictures

`flamingo.png`, `p-mullet.png`, `p-bearded.png` (the two guys in the season shirt), `sh-flamingo.png`, `die-beach.png`, `die-pool.png`, `em-new1.png`, `em-new2.png`, `bo-new.png`, all in `pictures/`. Behind the guys: `backgrounds/yard-table.jpg`. The dark blue figures with a question mark stand for two emotes and a cup explosion nobody has made yet. The pass can't go on sale until they exist.

Checked in a browser at 390 x 844 and 360 x 640, not on a real phone.
