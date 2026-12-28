# Custom cups, your level, amounts and the jiggle, for Unity (menus-v28)

**From Divyesh, December 28, 2026, 1:07 PM New York:** the amount should be obvious next to the die, something more noticeable than a red dot when there's something new, custom cups that aren't too crazy, and maybe a page for your level. The choices below are Claude's. Divyesh has this version and hasn't answered yet, so **keep prices and rewards in one data file**.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v28/index.html
- Exact code: `CUPS`, `lvPay` in `menus-v28/data.js`; `level`, `jig`, `dot`, `saw`, `amt` in `app.js`; "v28" in `style.css`. Pictures: `screens/v28/`.

## Amounts

Every Coins, Diamond Dice and spares reward shows its number, on every page. On the invite track it sits on the picture's lower right corner: 20, white on ink. The large picture above has it at 46, ink on white. Season, Daily and the climb already had theirs.

## Jiggle and count (Invite and Season on Play)

- When there's something to collect, the picture hops 5 up, grows to 1.16 and rocks 13 degrees each way, settling in 0.85 seconds. Then it rests, and repeats every 3.6 seconds. The red dot pops to 1.3 with it.
- The dot says how many, "9+" above nine. The place's name on Play has a count too, but doesn't jiggle.
- Opening the page stops the jiggle. The dot stays until everything is collected. It jiggles again only when the count goes above what it was when last opened. Save that number.
- No flashing. With less motion turned on, only the dot shows.

## Cups

| Cup | Price |
|---|---|
| Red | free, everyone starts with it |
| Blue | 1,500 Coins |
| Green | 1,500 Coins |
| Stripes, red and white | 2,500 Coins |
| Picnic check | 100 Diamond Dice |
| Gold | **300 Diamond Dice** |

**The gold cup is real metal** (asked for by Divyesh, December 28, 2:33 PM: "very metallic gold", worth more, "it almost kind of looks yellow"). 300 is Claude's number.
- Give it its own material: Metallic 1, Smoothness about 0.85, color #FFBC41. The rim and inside stay plain white plastic, Metallic 0. So it needs a mask, or two materials.
- Metal only shows what it reflects. A plain sky turns it flat yellow again, so give it a reflection picture with bright windows and dark gaps. Or do what the mock-up does, which costs less on a phone: look up the shine from `pictures/cups/gold-shine.jpg`, a picture of a gold ball, by which way the surface faces the camera (a matcap). Code: `goldMat` in `menus-v34/guys.js`.
- It must have dark bands beside bright ones. Compare with `screens/v34/cup-gold.png` and `pictures/cups/button-gold.png`.

- Same model, size and bounces. **Only the outside changes**; the rim and inside stay white. Never use a cup brand's name.
- `pictures/cups/cup-NAME.png` is 1012 x 184 and replaces exactly that part of `props.png`: left 1030, top 1282, right 2042, bottom 1466. `button-NAME.png` are the pictures for buttons.
- Each player's cups stand on their own side, in every mode, and both players see both sets. In 2v2 each teammate gets one of the pair's two cups, in their own design, so nobody's cup is hidden (the coordinator's pick, easy to change).
- Big pots and Lids cover the cup as before.
- Shop: "Cups" between Dice and Banners. Tapping one shows it **in the yard with a real table and all four corners wearing it**, like in a match, and "Your cups in every match" (asked for by Divyesh, December 28, 1:40 PM). Picture: `screens/v34/cup-gold.png`. Code: `showCup`, `table3`.
- Locker: a new "Cup" button between Dice and Splash. The row is eight now, so "Swap guy" is just "Swap". Widths at 390: 54, 39, 59, 43, 54, 41, 39, 52. The cup on the grass wears the one you picked. Tapping that cup still plays the splash.
- The cups on the Play page's table are still red in the mock-up. In Unity they should be the player's.

## Your level

Tapping the level number, on the small banner or the large one in the Locker, opens a short pop-up. The rest of the banner still opens banners.

- Level in a red square, a bar "3 of 5 matches", "Finish 2 more matches, win or lose, to reach level 6."
- "Level 6 gets you": the sticker and the Coins, large. "After that": the next two levels in one line each.
- **Level L to the next takes L finished online matches.** Matches between friends don't count.
- Levels 2 to 7 give 50 Coins and a sticker: Drop shot, Trampoline, Zigzag, Super dive, Ghost die, Lids. Level 8 and up give 100 Coins each, forever. No Diamond Dice.
- Paid by itself. The result page shows "Level 6: Ghost die" and "+50" beside the Coins picture.

Checked in a browser at 390 x 844 and 360 x 640, not on a real phone.
