# Locker on one screen, for Unity

**Asked for by Divyesh, December 28, 2026, 5:16 AM New York:** no more Guys / Name & dice row, everything on one screen, a bigger banner, a banner choice next to Swap guy, a die on the screen, and the splash shown by tapping a cup, not playing all the time. Two agents argued over the layout and Claude picked this. Divyesh has it and hasn't answered yet.

This replaces "Locker" in `LOCKER-AND-FRIENDS.md` and the two buttons in `TABS.md`.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v27/index.html
- Exact code: `locker()`, `PARTS`, `playBoom` in `menus-v27/app.js`. Pictures: `screens/v25/locker-outfit.jpg`, `locker-banner.jpg`, `locker-splash.jpg`.

## Places (left, top, width, height)

| Part | 390 x 844 | 360 x 640 |
|---|---|---|
| Your banner, large, with level, name, trophies | 14, 62, 309, 68 | 14, 58, 279, 52 |
| Pencil, changes your name | 330, 62, 46, 68 | 300, 58, 46, 52 |
| Box the two guys are drawn in | 0, 132, 390, 428 | 0, 112, 360, 274 |
| Your die on the grass, 3D | 166, 478, 65, 68 | 158, 331, 48, 48 |
| Your cup on the grass, 3D | 309, 429, 80, 111 | 271, 300, 53, 74 |
| The row | 0, 564, 390, 60 | 0, 390, 360, 52 |
| Tray, scrolls | 0, 624, 390, 148 | 0, 442, 360, 126 |

The small banner in the top left fades out on this page only, since the large one replaces it. Coins, Diamond Dice and friends stay.

## The die and cup are 3D (added December 28, 12:28 PM)

Divyesh asked whether they should be 3D like the guys. Claude said yes and built it. Picture: `screens/v26/locker.png`.

- Real objects standing on the grass in the same scene and light as the guys, with a soft shadow. No white sticker edge. Use the game's own die, in the skin they have on, and the new red cup model with that die resting in it.
- Larger than life so they read on a phone: next to a guy about 6 feet tall, the die is 0.84 feet and the cup 1.1.
- Tapping the die makes it hop and roll once, a little under a second, and opens Dice. Tapping the cup makes it bump and opens Splash. Picking a new die rolls it too. With less motion on, they stay still.
- The small pictures in the row stay pictures.

## The row

**A Cup button was added in menus-v28.** See `CUPS-LEVEL-AND-DOTS.md`.

Outfit, Hat, Glasses, Swap guy, then Banner, Dice, Splash on a slightly darker blue (#0F2A63), because those three are yours and not one guy's. Each has a small picture of what's on now, 28 tall, over its word (16). Picked: white word with a yellow line under it.

Widths at 390: 53, 43, 59, 66, 57, 46, 57. The words don't fit seven equal widths.

- The tray shows only what they own, then "More in the Shop", which jumps to that part of the Shop.
- **Tapping the thing works too**: banner, die, cup, or a guy's hat, face or shirt.
- With Banner, Dice or Splash open, tapping a guy goes back to his clothes.
- The die is 1.33 times as large while Dice is open. Changing it changes the one on the grass.
- Banners are three to a row, 44 tall. Everything else is five.
- The page opens on Outfit.

## The splash

- "Splash" is the player's word for a cup explosion, everywhere.
- Tapping the cup, or picking one in the tray, shows a white photo frame over the right guy (170, 139, 213, 313; on the small phone 158, 115, 193, 190), turned 2 degrees, with the splash's name on it.
- It plays **once**, about 2.8 seconds, then rests on a still. Tapping the frame plays it again. It never loops. The Shop's try-on works the same way.
- With less motion turned on it should start still and play only when tapped.
- **Since menus-v34 it is the real effect**, on a real table with your own cup, not a film clip.
- In Unity, play the real effect on the cup. Keep it to once.

Names go through the word filter. Not on a real phone yet.
