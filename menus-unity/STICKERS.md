# Stickers for Unity

**Approved by Divyesh on December 28, 2026** ("Yeah, I like these stickers"). Power-ups are stickers, not cards, partly so the game looks less like Clash Royale. This replaces every power-up card in the older notes and in `old-comic-cards/`.

**How many you bring is not decided.** 2, 3 and 4 are all drawn. Keep it as one number in the data file, starting at 2, and build the slots from it. Rules, costs and charging come from `/mnt/project-files/arcade/unity-handoff/NOTES.md`.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v23/index.html (Options, "Stickers you bring")
- Exact code: `sheetIn`, `bring`, `swaps`, `keep`, `stk` and `cardSheet` in `menus-v23/app.js`.
- Screens: `screens/stickers/`, 390 x 844 points at double size.

## Words

| Say | Not |
|---|---|
| Sticker | Card |
| Spares ("26 / 40 spares") | Copies |
| Stick it on | Equip |
| On your cooler | In your deck |

## Art

| File | Use |
|---|---|
| `pictures/stickers/NAME.png` | The sticker cut out, clear background, white edge included. Use everywhere except the detail sheet. |
| `pictures/sticker-scenes/NAME.jpg` | 768 x 900, the sticker in its scene. Only on the detail sheet. |
| `pictures/cooler.png` | The cooler. |

The older `pictures/c-NAME.png` icons are replaced too, including on the Stickers tab, which shows the first toss sticker you bring.

Names: `fireball`, `pots`, `drop`, `ghost`, `zigzag` (toss); `slowmo`, `hands`, `dive`, `tramp`, `lids` (defense).

- Fit each sticker inside its box without stretching. They have different shapes.
- No card frame or plate behind a sticker. A small soft shadow only: 3 down, 3 blur, #0A183A at 40%.
- They look the same at every level. No gold or moving edge.
- All ten are Blender models built by code: `card-art/s3d.py`, `s3bg.py`, `s3card.py`, `cooler.py` on the branch. For a new one, add a model there so the die, light and white edge match. Don't use AI pictures.

## The Stickers page (`two.jpg`, `three.jpg`, `four.jpg`)

Positions are left, top, width, height at 390 x 844.

1. **Cooler**: 16, 74, 358, 274. The stickers you bring are stuck on its front: toss on the left under a red tag "On your toss", defense on the right under a blue tag "On defense". One tag per side, however many are under it.
2. **Sticker sheet**: near-white #F4F6FC, 4 across, each 79 x 85. "Toss stickers", then "Defense stickers". One you're bringing isn't repeated here.

| Bringing | Sticker on the cooler | First one at | Name size |
|---|---|---|---|
| 2 | 111 x 95, 151 apart | 64, 173 | 20 |
| 3 | 89 x 85, about 106 apart | 44, 183 | 20, or 18 on phones 380 wide or less |
| 4 | 73 x 69, about 80 apart | 39, 192 | 15.5, or 14 on phones 380 wide or less |

Under each sticker: name, then a small die showing the cost with "Level 4", then a bar 22 tall with spares. With enough spares the bar turns yellow and says Upgrade. Toss stickers lean 4 degrees left, defense 4 degrees right.

Locked stickers are gray and faded, with the player level that opens them and no bar.

## Tapping a sticker (`swap-one.jpg`)

Sheet from the bottom: the scene picture, what it does, how to beat it, this level and the next, the spares bar, then the buttons.

- Bringing 2: one button, "Stick it on as your toss sticker" (or defense).
- Bringing 3 or 4: "Stick it on in place of", then one button for each sticker that can come off.
- Bringing 3: always at least one toss and one defense. Bringing 4: always two and two. Only show swaps that keep this true.
- Yellow Upgrade button with its Coins price, gray with "14 more spares to level 5" when short.
- Already bringing it: gray "On your cooler".

## Play page (`play-three.jpg`, `play-four.jpg`)

Toss stickers top left, defense top right, sticker only. Tapping one opens the Stickers page. Hidden for No power-ups.

| Bringing | Size | Left | Right |
|---|---|---|---|
| 2 | 78 x 87 | 26, 80 | 286, 80 |
| 3 or 4 | 55 x 62, second one 64 lower | 26, 80 | 309, 80 |

With 3, the side with one sticker keeps the top spot.

## Versus screen (`versus-two.jpg`, `versus-four.jpg`)

In a row, toss first, each with a small "Level 4" tag, red for toss and blue for defense. Theirs start at 10, 14. Yours end 10 from the right.

| Bringing | Size | Gap |
|---|---|---|
| 2 | 68 x 76 | 6 |
| 3 | 56 x 63 | 7 |
| 4 | 45 x 50 | 5 |

## In a match (`match-two.jpg`, `match-three.jpg`, `match-four.jpg`)

One column on the right edge, the lowest ending 150 above the bottom (plus the safe area), toss above defense. Only the sticker, with its cost on a small white die, 23 wide, at its top left.

| Bringing | Size | Gap | Phones 700 tall or less |
|---|---|---|---|
| 2 | 70 x 78 | 16 | Same |
| 3 or 4 | 62 x 69 | 13 | 54 wide, gap 9 |

- **Can use now**: yellow glow and a slow pulse. No pulse when the phone asks for less motion.
- **Can't use now** (wrong side, not enough charge, or already used one this toss): slightly gray, 88% solid.
- The mock-up lights up every sticker for that side. In the game, light only the ones you can pay for.
- With 4 on a small phone, the column reaches the far players. Check on a real phone that it never covers the die.

## Not checked

Tested in a browser at 390 x 844 and 360 x 640: sizes, and 12 swaps at each of 2, 3 and 4. Not on a real phone.
