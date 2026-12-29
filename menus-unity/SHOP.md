# Shop for Unity

**Power-ups are stickers now (approved December 28, 2026).** Read `STICKERS.md` first. Where this file says card or copies, it means sticker or spares, and its power-up card pictures are out of date.

**Not approved.** Divyesh asked for one guy at a time, has seen this version and hasn't answered on it. The coordinator chose to build it now, on December 28, 2026, because it's easy to change.

What Divyesh asked for, so keep it:
- Things you don't own are only in the Shop. The Locker shows only what you own.
- Tap something to see it on your guys before buying.
- It has to be obvious that one purchase works for every guy.
- Clothes, hats, glasses and emotes show **one guy at a time**, in the clothes he has on now. Swipe, or pick a face, to see another.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v25/index.html
- Exact code: `shop()` and `tryIt()` in `menus-v25/app.js`, and prices in `menus-v25/data.js`.
- Pictures: `screens/shop/`, at 390 x 844 points. Positions are left, top, width, height. This replaces the older `screens/shop-top.png` and `shop-money.png`.
- **Prices are starting points.** Keep them in one data file.

## The page, top to bottom

One long scrolling page on the blue boards, 12 from each side. Titles are white, 27, capitals.

1. **Season pass** (`shop-1-top.jpg`): white card 368 x 218, turned 0.8 degrees. Opens Season. Says "Open" instead of the price once bought.
2. **Featured outfit**: white photo card 368 x 216, turned 1 degree the other way, with a piece of tape on top and "Buy once, all your guys get it" on white tape. Gone once you own it.
3. **Spare stickers**, "10 left today", then your unlocked stickers, 20 Coins each. Moved up on December 28, because it's the thing to buy every day.
4. **Clothes**, with the four faces at the right of the title. Outfits, hats and glasses together.
5. **Emotes**, two across and larger, each 179 x 223, with the four faces.
6. **Splash effects**: the cup explosions, as small white-edged photos turned a little left and right.
7. **Dice**.
8. **Banners**, one per row, each 366 x 66 with your own name on it, its name and price below.
9. **Diamond Dice**: 100, 500, 1,050 and 2,200 for $0.99, $4.99, $9.99 and $19.99. Show the price the store returns.
10. **Coins**, last: 2,000 for 100 Diamond Dice, 10,000 for 500. Below Diamond Dice on purpose, because you buy those first and then trade. Trading asks first: "You can't trade Coins back."

Tapping Coins or Diamond Dice in the top bar jumps straight to them. Divyesh asked about the order on December 28; this is Claude's answer.

Clothes, explosions and dice are three to a row: 117 wide, picture, name (18), then the price on a small white tape 25 tall. A section with nothing left to sell disappears. When you own everything in Clothes, say nothing.

## Seven explosions and two emotes

| Diamond Dice | Items |
|---|---|
| 100 | Game Day, Dice Storm |
| 200 | Sprinkler, Lawnmower (raised December 29) |
| 300 | Watermelon, Roman Candle, Flamingo |
| 500 | Twister, Lights Out |

Cannonball is free and everyone has it. Small pictures are in `pictures/sinks/`. The effects are in `/mnt/project-files/cup-explosions/unity/` and the emotes in `/mnt/project-files/unity-characters/emotes/`. They pick the one they use under Splash in the Locker (`LOCKER.md`).

## Trying something on

Full screen. Positions at 390 x 844, then 360 x 640.

| Part | 390 x 844 | 360 x 640 |
|---|---|---|
| Name, white on a blue plate, top left, 44 | Top left | Same |
| Close | 338, 8, 44, 44 | 308, 8, 44, 44 |
| The guy or thing | 0, 64, 390, 566 | 0, 40, 360, 410 |
| Arrows, left and right | 2 and 336, 354, 52 x 64 | 2 and 306, 269 |
| White panel, red line on top | 0, 632, 390, 212 | 0, 452, 360, 188 |
| Faces, each 64 wide, 8 apart, centered | top 653, 60 tall | top 468, 50 tall |
| One sentence, 25, capitals, centered | 723 | 524 |
| Yellow Buy button | 16, 757, 358, 50 | 16, 556, 328, 50 |

| Thing | What you see | Sentence |
|---|---|---|
| Outfit, hat | One guy wearing it (`one-guy-clothes.jpg`, `one-guy-hat.jpg`) | Buy once, all four can wear it |
| Glasses | One guy. Shades isn't offered, because he keeps his own (`one-guy-glasses.jpg`) | Everyone but Shades can wear it |
| Emote | One guy doing it, looping with a half second rest (`one-guy-sprinkler.jpg`, `one-guy-lawnmower.jpg`) | Buy once, all four can do it |
| Explosion | It plays once on a cup in the yard, then rests on a still. Tap to see it again (`shop-try-sink.jpg`) | Plays when you sink the die |
| Die | The die, large. Turn it slowly (`shop-try-dice.jpg`) | Your die in every match |
| Banner | Your banner with your level, name and trophies (`shop-try-banner.jpg`) | Everyone you play sees it |

**Changed in menus-v34 (https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v34/index.html), asked for by Divyesh on December 28:**
- **Explosion**: the finished effect plays on a real cup on the table, with the player's own cup design and its sound. Plays once, then rests. Tap to see it again. Picture: `screens/v34/splash.png`. The Locker does the same.
- **Cup**: all four corners of the table wear it. See `CUPS-LEVEL-AND-DOTS.md`.
- **Die: drag to spin it in any direction.** It turns slowly by itself (0.7 radians a second) until touched. Dragging rolls it around the screen's own axes, 0.013 radians a point, so it always follows the finger. On letting go it keeps its speed, at most 7 radians a second, and slows down smoothly (speed x e^(-2.4 x seconds)). Then it rests where it stopped. "Drag to spin it" shows under the die. This page doesn't scroll, so nothing fights the drag. The small dice in the list are pictures, tap only.
- **Shadows**: everything standing in a Shop picture has a soft shadow on the ground under it, guys in Clothes and Emotes too, so it looks like the game.
- **Coins** have a die stamped on them and are one gold all over. Divyesh likes them with the die, and it stays a die, not a cup. Pictures: `pictures/coins/`: `coin_stack-s` is the picture beside every number, `coin_pile` is for bigger amounts, and `coin_square` is one coin alone.

**How the one guy works**
- It opens on the guy you picked last in the Locker. If he can't wear it, use your other guy, then the first who can.
- He keeps everything else he has on. Only the thing you're trying changes.
- Swipe, tap an arrow, or tap a face to change guys. The new one slides in from that side, and after the last comes the first again. Tapping him turns him around once.
- The picked face is yellow with a dark outline. Explosions, dice and banners have no arrows or faces.
- With less motion turned on, no slide, and an emote shows one still pose.
- Use the real 3D guys. The yard behind is `backgrounds/yard-lawn.jpg`.

- **After buying**, the same screen says "It's yours" (`one-guy-bought.jpg`). Clothes: "All four guys can wear it.", with a red "Put on Mullet" for the guy on screen, only if he's one of your two, and "Back to the Shop". Dice, banners and explosions go on by themselves: "It's on now." Emotes: "It's under the chat button in a match."
- **Too few** (`shop-too-few.jpg`): "Not enough Diamond Dice", "You need 495 more", and the smallest pack that covers it. For Coins, a button closes the try-on and goes to Coins at the bottom.
- Nothing is charged until the server says yes. Grey the Buy button while waiting.

## Spare stickers (`shop-copies.jpg`)

**They match the Stickers page (asked for by Divyesh, December 28, 2026).** Same sticker, same edge for its level, same number at the top right. Under the name: how many spares you have and need, like "31 / 90", then the bar, then the price. Yellow when there are enough to upgrade. A level 8 sticker isn't sold. Picture: `screens/v41/shop-spares.png`. How the edges work: `STICKERS.md`, "How the level shows".

Minus, number, plus, then "Buy 3, 60 Coins". Ten a day in total across all stickers, not each. At zero left the buttons go and it says "You bought all 10 for today. More tomorrow." These spares can't be given to a House.

## Power-up pictures

Use the stickers in `pictures/stickers/`. The Shop section is called Spare stickers. The screenshots here still show old drawings.

Checked in a browser at 390 x 844 and 360 x 640, not on a real phone.
