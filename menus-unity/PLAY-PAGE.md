# Play page for Unity

## Newest, build this (December 28, 2026, menus-v43)

Divyesh chose this look: no stickers on the page, two guys centered and the same size, the table and cups in focus, only the place behind blurred, and the cups on the table are the ones the player has equipped. This part wins wherever it differs from the rest of this file or from `PLAY-BACKGROUNDS.md`.

- See it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v43/index.html
- Pictures: `screens/v43/`

1. **Table**: `backgrounds/play/sharp-table-PLACE.png`, 1170 x 1122, replaces `table-PLACE.png`. Same place and size as before: full screen width, far edge 199 pixels down the picture. It has no cups, but it does have their shadows, so turn off real shadows from the cups.
2. **Cups**: the live 3D cup from the match, wearing the player's equipped cup from `CUPS-LEVEL-AND-DOTS.md`, one near each far corner of the table. In the table picture's pixels, the left cup fills x 19 to 171 and the right one x 999 to 1151, both y 46 to 225, seen slightly from above so the inside shows. Both cups are in front of the guys. Change them the moment another cup is equipped.
3. **Light on the cups**: the place's lights from `PLAY-BACKGROUNDS.md`, mixed about halfway to white. With the full night colors, red turns purple and gold turns green. The gold cup uses `pictures/cups/gold-shine.jpg`, the same as everywhere else.
4. **Floor color** below the table picture: Backyard #464E98, Frat House #473E8D, Tailgate #373981, Beach #474383, Rooftop #1F2A80.
5. **No sticker cards or cooler** in any kind of match. The guys stay centered in the space above the table.

**Fix the cup model.** The cup in `props.bytes` has a gap between the inside wall and the lip, which shows as a gray ring inside the cup, and its inside floor pokes through near the bottom. It is the same cup as in the match, so fix it once when loading, on the inside points only (the ones on the right half of the picture, u above .49 within the cup's own area):
- Points at height .605 and radius .25: move them to height .628 and radius .244, to meet the lip.
- Points at height .02: raise them to .05 and bring the wall ones in from radius .184 to .176.
- Nothing outside changes, so size and bounces stay the same. Check that the water still sits right.
- `pictures/cups/cup-fixed.bin` is the fixed mesh for comparison: two whole numbers (points, corners), then positions, normals and picture spots as floats, then the triangles as 16-bit numbers.

Checked in a browser at 390 x 844 and 360 x 640, not in Unity or on a real phone.

**Five tabs now.** `TABS.md` replaces the bottom bar here. Not approved by Divyesh yet; built at the coordinator's call.

**Power-ups are stickers now (approved December 28, 2026).** Read `STICKERS.md` first. Where this file says card or copies, it means sticker or spares, and its power-up card pictures are out of date.

**New: an Invite friends sticker at the top.** See `INVITE-STICKER.md`.

**The gear moved (December 28).** It is at the top right now, 336, 66, 44, 44 (small phone 306, 66), and Invite sits where it was. See `INVITE-STICKER.md`. Tapping the place's name opens the climb: `CLIMB.md`. Newest mock-up: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v27/index.html

**The background changed.** `PLAY-BACKGROUNDS.md` replaces the tilted photo.

Divyesh picked this one on Dec 28, 2026 ("Let's go with 2"). See `screens/play.png`, `screens/play-small-phone.png` and `screens/pick-a-match.png`. Colours, fonts, tape and the top and bottom bars are in `LOCKER-AND-FRIENDS.md`.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v9/index.html, then Options, 2 (Red tape).
- Exact code: `.t2`, `.pb`, `.ft`, `.hold`, `.ph` and `.mode` in `menus-v9/style.css`, and `play()` in `menus-v9/app.js`.
- The yellow Options button is only for the mock-up. Leave it out.

## Layout

Left, top, width, height in points, before tilting. The photo takes whatever height is left, everything else is fixed.

| Part | 390 x 844 | 360 x 640 |
|---|---|---|
| Photo, with its white border | 22, 76, 346, 522 | 22, 76, 316, 338 |
| White caption at its bottom | 22, 546, 346, 52 | 22, 362, 316, 52 |
| Box the two guys are drawn in | 12, 164, 366, 390 | 12, 164, 336, 206 |
| Match type | centred, 606, 44 tall | centred, 422, 44 tall |
| Settings gear | 336, 66, 44, 44 | 306, 66, 44, 44 |
| Play | 12, 654, 366, 104 | 12, 470, 336, 84 |
| Bottom tabs | 772, 72 tall | 568, 72 tall |

Add the safe area to the top and the bottom.

## Back to front

1. Blue boards (`backgrounds/table.png`).
2. The photo: white border of 8, a flat dark shadow 4 below, turned 1.5 degrees so its right side is higher. Inside is the place you're playing in (`places/`), cropped to fill.
3. The two guys, live in 3D, from about the shorts up. They are wider than the photo on purpose, so their arms stick out over the border.
4. The caption, turned with the photo. It is in front of the guys and hides where they are cut off. Name of the place (29), then the yellow bar with "246 / 300 to Frat House" (15). The bar fills from the start of this place to the start of the next.
5. (Removed: the two cards.)
6. The match type: plain white words (26) with a small yellow arrow. Not on tape, so only Play looks like a button.
7. Play: a strip of red tape (#E02A1A) with ragged ends, turned 1.5 degrees like the photo. White PLAY in Big Shoulders Display 900 at 104 (84 on short phones). Flat shadow 5 below. When pressed it moves down 4 and the shadow goes.

## Taps

- Play starts the match type shown. For 2v2 it opens the lobby.
- Match type opens "Pick a match": Ranked 1v1, 2v2, No power-ups. Ranked is the only one with trophies and uses real card levels. There is no Arcade.
- A guy opens the Locker on Guys with him picked. The caption opens the list of places.

## Good to know

- `places/` are the approved pictures of the five places with the people cropped out, 1134 x 519, so they are a bit soft. A picture taken of the real 3D place is better once it exists, Backyard first. Keep the background slightly out of focus so the guys stand out.
- Daily rewards and the pass open from a Season button left of the match type (`DAILY-AND-SEASON.md`). Houses open from the friends button (`HOUSE.md`). Neither is approved by Divyesh yet.
- The game's name is changing. It isn't on this page.
- Checked in a browser at both sizes above, not on a real phone.
