# Win and lose screen for Unity (menus-v34)

**Chosen by Divyesh, December 28, 2026, 2:16 PM New York:** the two winners standing on the die table with their cups in front, and the rewards on the cooler below. Divyesh also suggested using the real map they played in instead of a blurred picture. **Divyesh approved this version at 3:18 PM**, and wants Emote to be a button you tap and then pick which emote. This replaces "After a match" in `DAILY-AND-SEASON.md` and every older result screen.

- See it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v34/index.html#win . The yellow Lose, Place and Cups buttons are only for the mock-up.
- Exact code: `WIN_CAM`, `WIN_LIGHT`, `winK`, `views` (v === 4), `winShow`, `loot`, `emos2` in `menus-v34/app.js`; "win" rules in `style.css`.
- Pictures: `screens/v34/win-0.png` Backyard, `win-1` Frat House with a level-up, `win-2` Tailgate with Emote open, `win-3` Beach, `win-4` a loss.

## It happens in the match itself

Don't load a new scene and don't use a picture. The mock-up only uses stills because it can't load the arenas.

1. The last point ends and its effects finish.
2. Place the four guys (below) while the camera makes **one move of about 0.8 seconds** to the shot. Fade through black for 0.2 seconds instead if the guys would be seen jumping into place.
3. The shot then **stays still** until the player leaves. It is only used after the match is over, never during play. No cuts, no orbit, no zoom.
4. The words and the cooler come up over it.

If less motion is on, cut straight to the shot.

## Camera and places

Feet, table in the middle, its top 2.5 up, 4 wide (x) and 8 long (z), your side is +z. Y is up. These are from a right-handed scene, so flip x or z if yours is left-handed, and check it against the pictures.

| | x, y, z |
|---|---|
| Camera | 5.6, 7.3, 14.6 |
| Looks at | -0.35, 5.4, 0 |

- The point it looks at sits 40.5% of the way down the screen, 37% on phones under 700 tall, so shift the lens instead of tilting.
- Width of the view, left to right: 27.5 degrees at 390 x 844, 33.5 at 360 x 640. In code, half the width at 1 foot away is `max(.245, .235 * min(1.32, 430 / max(1, H - 330) * W / 390))`.

| Who | x, y, z | Turned to the camera |
|---|---|---|
| Winner, left | -0.95, 2.5, 2.35 | 24 degrees |
| Winner, right | 0.95, 2.5, 2.35 | 11 degrees |
| Loser, left | -0.2, 0, -5.4 | 17 degrees |
| Loser, right | 1.75, 0, -5.4 | 7 degrees |

- **All four cups stay where they were in the match**: the winners' two at x 1.6 and -1.6, z 3.55, the losers' two at z -3.55. Each side keeps its own cup design.
- The losers stand on the ground behind the far end, together, on the right of the winners.
- **A loss is the same shot with the teams swapped.** The other team stands on the table and you stand behind it. The title is ink instead of red.
- 2v2: each player's one guy, same places.
- Use the arena's own light and shadows. The guys need a shadow on the table and the table one on the ground.

## Check in every arena

- Backyard, Frat House, Tailgate and Beach were lined up with each arena's own model. Rooftop isn't built, so check it when it is.
- The string lights must stay above the heads and raised arms. In all four they cross just under the title. If one hangs in front of a face in the real game, hide that strand after the match rather than moving the camera.
- Nothing from the arena may stand between the camera and the table. Turn off anything that does.

## Words and buttons (left, top, width, height)

| Part | 390 x 844 | 360 x 640 |
|---|---|---|
| Title tape, "You win" or "You lose", with the score under it | top 10, centered | top 10 |
| Cooler, lid to the bottom | 0, 552, 390, 292 | 0, 386, 360, 254 |
| Trophies on the lid: total, change in green or red, how many to the next place | on the lid | same |
| **Emote** | 254, 514, 124, 46 | 224, 352, 124, 42 |
| Emote row when open | 12, 490, 366, 70, six of 46 x 68 | 12, 332, 336, 62 |
| Rewards | 16, 651, 358, 100 | 16, 472, 328, 93 |
| Home | 12, 764, 92, 68 | 12, 578, 92, 54 |
| Play again | 112, 764, 266, 68 | 112, 578, 236, 54 |

- **Rewards and the buttons each have their own space.** Rewards never go lower than 10 above Play again, and none goes behind the cooler's latch. Four or fewer: two columns. Five or six: three columns.
- In order: Coins, spares, House cups, Season (tier reached, or points), Diamond Dice, new level. A level-up is yellow and names the new sticker.
- They count up one after another, 0.22 seconds apart. They are already paid by the server. Tapping Play again early loses nothing.
- Today's reward is not here. It has its own pop-up, see `DAILY-AND-SEASON.md`.
- The first time Houses open: a white button "Houses are open" at the left, across from Emote.

## Emote

- One button. It opens the six emotes as small pictures of your own guy doing them. Tapping one closes the row, and your two guys do it on the table, on both phones.
- The button shows your left guy's face. Same emotes, limits and blocking as the chat button in a match.
- With the row open, tapping anywhere else closes it.
- Without any input the winners do their celebration once and then stand. The losers just stand.

Checked in a browser at 390 x 844 and 360 x 640, with every mix of rewards. Not in Unity and not on a real phone.
