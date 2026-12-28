# The five tabs for Unity

**Not approved.** Divyesh asked for House in the bottom bar and maybe power-ups in their own tab. Divyesh has seen this version and hasn't answered on it. The coordinator chose to build it now, on December 28, 2026, because it's easy to change. Keep the tabs in one list, so going back to three (Shop, Play, Locker) is one edit.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v25/index.html
- Exact code: `TAB`, `NAVS`, `tabs`, `go` in `menus-v25/app.js`, and `#tabs` in `style.css`.
- Screens: `screens/tabs/`, 390 x 844 points at double size.

This replaces the three-tab bar in `LOCKER-AND-FRIENDS.md` and `PLAY-PAGE.md`.

## The tabs, left to right

| Tab | Picture | What's in it |
|---|---|---|
| Shop | `t_stall.png` | `SHOP.md` |
| Stickers | The first toss sticker you bring | `STICKERS.md` |
| Play | `t_cupdie.png` | `PLAY-PAGE.md`, `PLAY-BACKGROUNDS.md` |
| Locker | `t_shirt.png` | `LOCKER.md` |
| House | `t_house.png` | `HOUSE.md` |

The game always opens on Play.

## The bar

Positions are left, top, width, height. Add the safe area under it.

| Part | 390 x 844 | 360 x 640 |
|---|---|---|
| Bar, dark blue #17387A with a 3 line on top, #5B83CF | 0, 772, 390, 72 | 0, 568, 360, 72 |
| A tab that isn't picked | 69 x 69, 2 apart, first at 4 | 64 x 69 |
| The picked tab | 97 x 69 | 89 x 69 |
| Its picture | 70 x 62, 22 above the tab's top | Same |
| Other pictures | 46 x 42 | Same |
| Word | 17, picked 20 | 16, picked 18 |

- **Picked**: white torn tape sticking up 14 above the bar, red word, big picture.
- **Not picked**: pale blue word #C5D5F5, no tape.
- Words are capitals in Big Shoulders Display, heaviest weight.
- Tap a tab, or swipe left and right between pages. With less motion turned on, jump with no slide.

## Behind each page

From `backgrounds/play/`: `shop.jpg` behind Shop, `room.jpg` behind Stickers and House. Fill the page. Like the Play backgrounds, the look has no yes from Divyesh yet.

## Dots and the lock

- **Stickers**: red dot, 15 wide, when a sticker you own has enough spares to upgrade, even if you're short on Coins.
- **House**: red dot for something new in the chat. It goes when House is opened.
- **House, below 300 trophies**: a small lock in place of the dot, yellow, or red while picked. The tab still opens, and shows what a House is (`house-locked.jpg`).

## What moved

- **Locker** is one screen with no buttons above the tabs (`LOCKER.md`). Power-ups are in Stickers.
- **House** has no buttons above the tabs either. War opens from inside it (`HOUSE.md`).
- **Friends** stays the button at the top right and opens Friends only, no House or War tabs in it (`friends.jpg`). The green number is friends online. House's red dot is on the House tab now, not here.
- Tapping a sticker on Play opens Stickers. Tapping a guy opens Locker on his clothes. Tapping your banner opens Locker on Banner.
- The bar hides in a match, on the versus screen and while trying something on.

## Checked

Tapped through in a browser at 390 x 844 and 360 x 640, not on a real phone. Taps with five tabs against three: start a match 1 and 1, upgrade a sticker 3 and 3, change clothes 2 and 3, read House chat 1 and 2.
