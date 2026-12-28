# Locker on one screen, for Unity

**Asked for by Divyesh, December 28, 2026, 5:16 AM New York:** no more Guys / Name & dice row, everything on one screen, a bigger banner, a banner choice next to Swap guy, a die on the screen, and the splash shown by tapping a cup, not playing all the time. Two agents argued over the layout and Claude picked this. Divyesh has it and hasn't answered yet.

This replaces "Locker" in `LOCKER-AND-FRIENDS.md` and the two buttons in `TABS.md`.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v25/index.html
- Exact code: `locker()`, `PARTS`, `playBoom` in `menus-v25/app.js`. Pictures: `screens/v25/locker-outfit.jpg`, `locker-banner.jpg`, `locker-splash.jpg`.

## Places (left, top, width, height)

| Part | 390 x 844 | 360 x 640 |
|---|---|---|
| Your banner, large, with level, name, trophies | 14, 62, 309, 68 | 14, 58, 279, 52 |
| Pencil, changes your name | 330, 62, 46, 68 | 300, 58, 46, 52 |
| Box the two guys are drawn in | 0, 132, 390, 428 | 0, 112, 360, 274 |
| Your die on the grass | 166, 486, 58, 58 | 157, 330, 46, 46 |
| Your cup on the grass | 308, 458, 70, 92 | 294, 310, 54, 70 |
| The row | 0, 564, 390, 60 | 0, 390, 360, 52 |
| Tray, scrolls | 0, 624, 390, 148 | 0, 442, 360, 126 |

The small banner in the top left fades out on this page only, since the large one replaces it. Coins, Diamond Dice and friends stay.

## The row

Outfit, Hat, Glasses, Swap guy, then Banner, Dice, Splash on a slightly darker blue (#0F2A63), because those three are yours and not one guy's. Each has a small picture of what's on now, 28 tall, over its word (16). Picked: white word with a yellow line under it.

Widths at 390: 53, 43, 59, 66, 57, 46, 57. The words don't fit seven equal widths.

- The tray shows only what they own, then "More in the Shop", which jumps to that part of the Shop.
- **Tapping the thing works too**: banner, die, cup, or a guy's hat, face or shirt.
- With Banner, Dice or Splash open, tapping a guy goes back to his clothes.
- The die is 1.35 times as large while Dice is open. Changing it changes the one on the grass.
- Banners are three to a row, 44 tall. Everything else is five.
- The page opens on Outfit.

## The splash

- "Splash" is the player's word for a cup explosion, everywhere.
- Tapping the cup, or picking one in the tray, shows a white photo frame over the right guy (170, 139, 213, 313; on the small phone 158, 115, 193, 190), turned 2 degrees, with the splash's name on it.
- It plays **once**, about 2.8 seconds, then rests on a still. Tapping the frame plays it again. It never loops. The Shop's try-on works the same way.
- With less motion turned on it should start still and play only when tapped.
- In Unity you could play the real effect on the cup in the yard instead of a clip. Keep it to once.

Names go through the word filter. Not on a real phone yet.
