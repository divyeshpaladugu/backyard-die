# Shop for Unity

**Not approved.** Divyesh asked for the way it works (below) and has just been sent this version, with no answer yet. The coordinator chose to build it now because it is easy to change once playable.

What Divyesh asked for, so keep it:
- Things you don't own are only in the Shop. The Locker shows only what you own.
- Tap something to see it on your guys before buying.
- It has to be obvious that one purchase works for every guy.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v15/index.html
- Exact code: `shop()` and `tryIt()` in `menus-v15/app.js`, and prices in `menus-v15/data.js`.
- Pictures: `screens/shop/`, at 390 x 844 points. Positions are left, top, width, height. This replaces the older `screens/shop-top.png` and `shop-money.png`.
- **Prices are starting points.** Keep them in one data file.

## The page, top to bottom

One long scrolling page on the blue boards, 12 from each side. Titles are white, 27, capitals.

1. **Season pass** (`shop-1-top.jpg`): white card 368 x 218, turned 0.8 degrees. Opens Season. Says "Open" instead of the price once bought.
2. **Featured outfit**: white photo card 368 x 216, turned 1 degree the other way, with a piece of tape on top and "Buy once, all your guys get it" on white tape. Gone once you own it.
3. **Clothes**, with the four faces at the right of the title. Outfits, hats and glasses together.
4. **Emotes**, with the four faces.
5. **When you sink it**: the cup explosions, as small white-edged photos turned a little left and right.
6. **Dice**.
7. **Banners**, one per row, each 366 x 66 with your own name on it, its name and price below.
8. **Card copies**, "10 left today", then your unlocked cards, 20 Coins each.
9. **Diamond Dice**: 100, 500, 1,050 and 2,200 for $0.99, $4.99, $9.99 and $19.99. Show the price the store returns.
10. **Coins**: 2,000 for 100 Diamond Dice, 10,000 for 500.

Clothes, emotes, explosions and dice are three to a row: 117 wide, picture, name (18), then the price on a small white tape 25 tall. A section with nothing left to sell disappears. When you own everything in Clothes, say nothing.

## Seven explosions and two emotes

| Diamond Dice | Items |
|---|---|
| 100 | Sprinkler, Lawnmower, Game Day, Dice Storm |
| 300 | Watermelon, Roman Candle, Flamingo |
| 500 | Twister, Lights Out |

Cannonball is free and everyone has it. Small pictures are in `pictures/sinks/`. The effects are in `/mnt/project-files/cup-explosions/unity/` and the emotes in `/mnt/project-files/unity-characters/emotes/`. Locker, Name & dice, gets a "When you sink it" row to pick the one you use.

## Trying something on

Full screen. Name at the top left (44, white on a blue plate), close at 338, 8. White panel at the bottom with a red line on top, 0, 674, 390, 170: a title (29), one sentence, then a yellow Buy button, 16, 762, 358, 50.

| Thing | What you see | Title |
|---|---|---|
| Outfit, hat, glasses | All four guys wearing it, in 3D, drag to turn (`shop-try-clothes.jpg`) | Fits all four guys |
| Glasses | Three guys, because Shades keeps his own | Fits everyone but Shades |
| Emote | All four doing it, looping (`shop-try-emote.jpg`) | All four guys can do it |
| Explosion | It plays on a cup in the yard, looping (`shop-try-sink.jpg`) | Plays every time you sink it |
| Die | The die, large. Turn it slowly (`shop-try-dice.jpg`) | Your die in every match |
| Banner | Your banner with your level, name and trophies (`shop-try-banner.jpg`) | Everyone you play sees it |

- Use the real 3D guys, die and explosion here. The mock-up plays small films because it can't.
- In the back row the taller guys stand slightly behind, so all four fit across the screen.
- **After buying** the same screen changes to "It's yours" (`shop-bought-clothes.jpg`). Clothes give "Put on Mullet" and "Put on Red Beard" for the two guys you play with. Dice, banners and explosions go on by themselves. Emotes say "Find it under the chat button in a match."
- **Too few** (`shop-too-few.jpg`): "Not enough Diamond Dice", "You need 495 more", and the smallest pack that covers it. For Coins, offer the swap from Diamond Dice.
- Nothing is charged until the server says yes. Grey the Buy button while waiting.

## Card copies (`shop-copies.jpg`)

Minus, number, plus, then "Buy 3, 60 Coins". Ten a day in total across all cards, not each. At zero left the buttons go and it says "You bought all 10 for today. More tomorrow." These copies can't be given to a House.

## The cards in these pictures

The drawn cards are the style Divyesh picked on Dec 28, 2026 (Comic + fortune), with a red name bar for toss and blue for defense. The ten were redrawn on Dec 28 after Divyesh found mistakes; the corrected set has gone to them and isn't approved yet. Art is in `pictures/cards/`, 768 wide, and replaces the earlier files. The card pictures in the Shop screenshots here are the older drawings. Super dive (`dive.jpg`, defense, cost 3) replaces Fast feet; there is no `feet.jpg` any more. Its words: "Dive twice as far, with a surer grab."

Card frame, as shares of the card's width: paper edge 4%, ink lines 1.3%, name bar 19.5% tall, cost die 22%, level plate 19% x 20%. Paper #F1DFB4, ink #17120D, toss #D92A1C, defense #1C56C9, level plate #FFC93A. Same plain edge at every level: Divyesh asked for that on Dec 28, so no gold or striped edge for now. Fit the picture to cover its window, 35% down.

Checked in a browser at 390 x 844 and 360 x 640, not on a real phone.
