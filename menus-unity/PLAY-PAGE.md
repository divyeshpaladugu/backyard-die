# Play page for Unity

**Hold on this page's look, December 28, 2026, 8:45 PM New York.** The table and cups are becoming sharp, with only the place behind blurred, and the stickers may leave this page (menus-v41, #play3 and #play1). Waiting for Divyesh's pick.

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
| Toss card (left) | 34, 90, 68, 94 | 34, 90, 68, 94 |
| Defense card (right) | 288, 90, 68, 94 | 258, 90, 68, 94 |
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
5. The two cards on the photo's top corners, turned 3 degrees outward. No tape on them.
6. The match type: plain white words (26) with a small yellow arrow. Not on tape, so only Play looks like a button.
7. Play: a strip of red tape (#E02A1A) with ragged ends, turned 1.5 degrees like the photo. White PLAY in Big Shoulders Display 900 at 104 (84 on short phones). Flat shadow 5 below. When pressed it moves down 4 and the shadow goes.

## Taps

- Play starts the match type shown. For 2v2 it opens the lobby.
- Match type opens "Pick a match": Ranked 1v1, 2v2, No power-ups. Ranked is the only one with trophies and uses real card levels. There is no Arcade.
- On No power-ups the two cards are hidden.
- A guy opens the Locker on Guys with him picked. A card opens the Locker on Cards. The caption opens the list of places.

## Good to know

- `places/` are the approved pictures of the five places with the people cropped out, 1134 x 519, so they are a bit soft. A picture taken of the real 3D place is better once it exists, Backyard first. Keep the background slightly out of focus so the guys stand out.
- Daily rewards and the pass open from a Season button left of the match type (`DAILY-AND-SEASON.md`). Houses open from the friends button (`HOUSE.md`). Neither is approved by Divyesh yet.
- The game's name is changing. It isn't on this page.
- Checked in a browser at both sizes above, not on a real phone.
