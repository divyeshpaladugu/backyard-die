# Locker and Friends pages for Unity

**Five tabs now.** `TABS.md` replaces the bottom bar here. Not approved by Divyesh yet; built at the coordinator's call.

**The Locker changed on December 28, 2026.** `LOCKER.md` replaces the Locker part here. The versus screen and lobby cut are in `VERSUS.md`. Friends still stands, with "Invite friends" in place of "Send a link".

**Power-ups are stickers now (approved December 28, 2026).** Read `STICKERS.md` first. Where this file says card or copies, it means sticker or spares, and its power-up card pictures are out of date.

Divyesh approved these two pages on Dec 27, 2026 ("I think the locker page looks great. And I think the friends page looks great as well").

- Tap through the real thing: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v3/index.html
- Exact sizes, if anything here is unclear: `menus-v3/style.css` and `menus-v3/app.js` on branch `claude/project-thread-q1j6gd`.
- What each screen looks like: `screens/`. All sizes below are for a 390 x 844 screen (use a Canvas Scaler with that reference, match width).

## Approved, and not

| Part | Status |
|---|---|
| Locker: Cards, Guys, Name & dice | Approved |
| Friends list | Approved |
| Lobby, versus screen | Shown in the same link, no complaint, but not named in the approval |
| Play page | Approved Dec 28, 2026. See `PLAY-PAGE.md`. |
| Currency names and picture, score bar, Shop picture | Claude's picks for now, not approved. See `MONEY-SCORE-SHOP.md`. |
| 2v2 gives no trophies | Decided by Divyesh, Dec 28, 2026 |
| Match types | Decided Dec 28, 2026: Ranked (trophies, power-ups, real card levels), 2v2 (no trophies), No power-ups (no trophies). No Arcade. |
| Prices, unlock levels, friends' names | Samples. Keep prices in one data file. |

## The look

Everything sits on the painted underside of a die table. Words sit on strips of white tape or flat plates, things you own are stickers, cards are snapshots.

Never use: brown, gradients, pill shapes, outlined text, a pattern behind a word, fake handwriting.

| Colour | Hex | Used for |
|---|---|---|
| Ink | #141C33 | Text on white, name plates, dark buttons |
| Blue | #244F9E | Table (use the picture, this is the fallback) |
| Dark blue | #17387A | Top strip, tab bar, small tab row |
| Mid blue | #2C5BB4 | Tab that isn't picked |
| Line blue | #5B83CF | 3 to 4 px line along the top edge of bars |
| Pale blue | #C5D5F5 | Quiet text on blue |
| Red | #E02A1A, edge #A81A0E | Main button, toss cards |
| Defense blue | #1F6DFF | Defense cards |
| White | #FFFAF0 | Tape, sheets, cards |
| Sun | #FFC814, edge #D19A00 | Picked, upgrade ready, buying |
| Online | #2FBF5B; in a match #F08A24; offline #A9B1C6 | Dot on a friend |

**Fonts** (`fonts/`, both free under the Open Font License): Big Shoulders Display 900 for titles, buttons, names and numbers, 800 for item names. Barlow Semi Condensed 600 and 700 for sentences. Smallest size anywhere is 13; sentences are 16.

**Buttons**: 4 px corners, flat colour, 5 px darker strip along the bottom, at least 50 tall (44 in a list). Move down 2 px when pressed. Nothing tappable is smaller than 44 x 44.

**Tape**: a white rectangle whose left and right ends are slightly ragged by about 3 px.

**Backgrounds** (`backgrounds/`): `table.png` blue boards, `tablered.png` red boards (the other team's half), `yard.png` behind the guys.

## On every screen

- Top row, 8 from the top plus the safe area: banner with level, name and trophies (up to 182 x 42), coins, second currency, then the friends icon with a green number for how many are online. The banner opens Name & dice. Money opens the Shop.
- Bottom tabs, 72 tall plus the safe area: Shop, Play, Locker. The picked tab is wider, white tape with red letters, and its picture sticks up over the edge.
- You can swipe between the three pages.

## Locker

Three buttons sit right above the bottom tabs, 50 tall: **Cards**, **Guys**, **Name & dice**. The picked one is yellow. It always opens on Cards.

**Cards** (`screens/locker-cards.jpg`)
- Two big cards side by side at the top: "On your toss" (red strip) and "On defense" (blue strip).
- Below: "More toss cards", then "More defense cards", three across. A card you're bringing is not repeated below.
- Card shape 3 : 4.15, 4 px white border, picture, name under it, level in the top left corner (red for toss, blue for defense). Border turns yellow at level 4 and becomes moving foil at level 8.
- Under each card: a bar with copies, such as 26 / 40. When there are enough, the bar turns yellow and says Upgrade with the coin price. Locked cards are grey and say the level that unlocks them.
- Tap a card for its sheet (`card-details.jpg`): what it does, how to beat it, the number now and at the next level, then "Bring this" and "Upgrade".

**Guys** (`locker-guys.jpg`, `locker-trying-on.jpg`)
- Both guys stand in the yard. Tap one to pick him: he steps forward and gets a white ring on the ground.
- Tap the picked guy's hat, face or shirt to open Hat, Glasses or Outfit. In feet above the ground on our models: over 4.95 is Hat, over 4.45 is Glasses, over 2.5 is Outfit. Drag to turn him.
- Tray below with four tabs: Outfit, Hat, Glasses, Swap guy. Five items across, picture only, with a tag under each: On, Yours, or a price.
- Tapping something you don't own puts it on him and shows a dark bar with its name and a yellow price button. Leaving the page takes it off again.
- Swap guy: picking the guy your other spot already has swaps the two. The guy called Shades never takes his glasses off.

**Name & dice** (`locker-name-and-dice.jpg`)
- Large banner preview, name box (12 letters at most), dice three across, banners two across. The picked item has a yellow ring drawn round it.
- Long names shrink to fit the banner instead of being cut.

## Friends

A white sheet slides up over any page, with a red line along the top (`friends.jpg`).
- Search box and "Send a link" on one row. The link opens the phone's share menu. No codes anywhere.
- Then Online with the count, Offline, and Played lately with Add, which changes to Asked.
- Each row is 66 tall: face with a status dot, name, trophies, what they're doing.
- Online shows a red Invite. In a lobby shows a yellow Join. In a match shows no button. Someone already with you says "In your lobby".

## Lobby

One lobby for every match with friends (`lobby-against.jpg`, `lobby-same-team.jpg`).
- Red boards on top for the other side, blue below for yours, split on a slant.
- A switch in the middle: **Against** or **Same team**. Changing it keeps the people already there.
- Against: 1v1, each person plays both guys. Same team: 2v2, one guy each.
- Empty spots are dark shapes with a + Invite button. Someone who hasn't answered shows "Waiting for Sam".
- On Same team, the red spots can stay empty and Start then looks for two new people. With all four in, Start goes straight to the match.
- Cards on or off, a large red Start, and Leave in the top left. Start stays grey until everyone invited has arrived.
- A friend who accepts after you've left must not pull you back in.

## Pictures

`pictures/` has them as PNG with see-through backgrounds. They are about twice their size on screen.

- `c-NAME`: the eight cards. `die-NAME`: dice. `hat-NAME`, `shades-wrap`, `sh-NAME`: hats, glasses, shirts. `face-NAME`: the four guys.
- `coin_stack` (approved: "I kind of like the stack of coins"), `coin_pile` for the Shop, `diamond_die` for the second currency (still open).
- `t_stall`, `t_cupdie`, `t_shirt`: the three bottom tabs.
- Banner patterns are drawn in code, in `BANNERS` in `menus-v3/data.js`.
- The guys are the four Unity models already in the game. The outfit textures are in `menus-v3/tex/`. Use the real 3D hats and glasses in `unity-characters/items/` in project files. The tray pictures here are taken from those models, so they look newer than the ones in `screens/`.
- Mullet, Red Beard and Shades have no "no hat" choice. Shades keeps his own glasses, so he has no wraparounds.
