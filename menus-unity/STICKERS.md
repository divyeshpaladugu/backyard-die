# Stickers for Unity

**Approved by Divyesh on December 28, 2026** ("Yeah, I like these stickers"). Power-ups are stickers, not cards, partly so the game looks less like Clash Royale. This replaces every power-up card in the older notes and in `old-comic-cards/`.

**You bring three (decided by Divyesh, December 28, 2026, 5:01 AM New York): two of one kind and one of the other.** Two toss and one defense, or one toss and two defense. This file was corrected at 5:10 AM. If you built from the earlier version, with 2, 3 or 4 slots, use this one.

Rules, costs and charging come from `/mnt/project-files/arcade/unity-handoff/NOTES.md`. This file is for how it looks and how you pick.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v25/index.html
- Exact code: `bring`, `keep`, `swaps`, `split`, `sheetIn`, `stk`, `cardSheet`, `versus` and `hud` in `menus-v25/app.js`.
- Screens: `screens/stickers/`, 390 x 844 points at double size. Ignore `old-two-or-four/`.

## Newest page, build this (December 28, 2026, menus-v47)

Divyesh, 10:26 PM New York: "Okay, we can go with 2 for the stickers", and asked for the cooler to be centered. This replaces the places in "The Stickers page" below. Edges, numbers, the hop, dragging, the sticker's own page and the rules haven't changed.

- See it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v47/index.html , then Stickers. Pictures: `screens/v47/stickers-*.png`. Code: `.ctk`, `.ct2`, `.cst` in `style.css`.
- **What changed:** the cooler used to float on a wall with too much on its front. Now it stands on the die table in the place you play in, and the names moved off it.
- **Keep it centered.** On screens wider than 390, make the cooler and everything on it bigger together, from the middle: 1.08 times from 410 wide, 1.2 from 470, .923 at 380 or less.

Left, top, width, height at 390 x 844, everything counted from the middle of the page, 195:

| Part | Two toss | Two defense |
|---|---|---|
| Place behind, `backgrounds/play/play-PLACE.jpg`, filled | 0, -92, 390, 560 | same |
| Table, the same picture as on Play, `backgrounds/play/sharp-table-PLACE.png` | 0, 194, 390, 374 | same |
| Cooler, `pictures/cooler-new.png` | 0, 64, 390, 259 | same |
| Red tag, "On your toss" | 36, 165, 209, 21 | 36, 165, 102, 21 |
| Blue tag, "On defense" | 252, 165, 102, 21 | 145, 165, 209, 21 |
| Three stickers, centers 87, 195, 303 | top 188, 101 x 96 | same |
| Cost die, on each sticker's left | top 189, 22 x 22 | same |
| Level number, on each sticker's right | top 185, 31 high | same |
| Name strip | 10, 305, 370, 53 | same |
| Names, one under each sticker, ink | top 312 | same |
| Bars, #CDD6EA with blue, or #F0A800 when ready | top 342, 71 x 7 | same |
| The two buttons | 12 and 199, 368, 179 x 46 | same |
| Sticker sheet | 12, 428, 366 wide | same |

- **One long strip**, not three: white with torn ends, passing in front of the cooler's foot. (Claude's advice when Divyesh asked, not confirmed.)
- Each tag is exactly as wide as the stickers it belongs to, 7 apart.
- Stickers tilt so they look stuck on: first 5 degrees left, second 3 right, third 4 right. They sit flat, with only a 1 point shadow.
- Below the table the page is a flat color: Backyard #464E98, Frat House #473E8D, Tailgate #373981, Beach #474383, Rooftop #1F2A80.
- The sheet is 3 across. Locked stickers are gray but still easy to see, with "Unlocks at level 6" under the name.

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
| `pictures/cooler-new.png` | The cooler. The old `cooler.png` is out. |

The older `pictures/c-NAME.png` icons are replaced too, including on the Stickers tab, which shows the first toss sticker you bring.

Names: `fireball`, `pots`, `drop`, `ghost`, `zigzag` (toss); `slowmo`, `hands`, `dive`, `tramp`, `lids` (defense).

- Fit each sticker inside its box without stretching. They have different shapes.
- No card frame or plate behind a sticker. A small soft shadow only: 3 down, 3 blur, #0A183A at 40%.
- The edge changes with the sticker's level. See "How the level shows". The edge doesn't move.
- All ten are Blender models built by code: `card-art/s3d.py`, `s3bg.py`, `s3card.py`, `cooler.py` on the branch. For a new one, add a model there so the die, light and white edge match. Don't use AI pictures.

## The Stickers page (`two-toss.jpg`, `two-defense.jpg`)

Positions are left, top, width, height at 390 x 844. Top to bottom:

1. **Cooler**: 16, 74, 358, 274. The three stickers are stuck on its front, toss on the left, defense on the right.
2. **Which kind gets two**: two buttons, 12 and 199, 360, 179 x 48. "2 toss, 1 defense" and "1 toss, 2 defense". The picked one is yellow with ink words, the other mid blue with white.
3. **Sticker sheet**: near-white #F4F6FC, 12, 422, 366 wide, scrolls. "Toss stickers", then "Defense stickers", 4 across, each 79 x 85. The three you bring aren't repeated here.

**Page layout from menus-v34, chosen by Divyesh on December 28, 2:16 PM.** The cost die is at the sticker's top left, the name is under it. No "Level 4" line. The places in the table below still hold for the stickers and tags.

### How the level shows

**Chosen by Divyesh, December 28, 2026, 8:06 PM New York: "I like the edge that changes."** This replaces the small cup that fills up. Pictures: `screens/v41/stickers.png`, `screens/v41/shop-spares.png`.

| Level | Edge | Picture |
|---|---|---|
| 1, 2 | White | `pictures/stickers/NAME.png` |
| 3, 4 | Blue | `pictures/stickers-edge/NAME-blue.png` |
| 5, 6 | Silver | `NAME-silver.png` |
| 7 | Gold | `NAME-gold.png` |
| 8 | Rainbow | `NAME-rainbow.png` |

- The edge goes around the white edge that is already there. The edge pictures are bigger than the plain ones on every side, so draw them at 1.13 times the size to keep the sticker itself the same size.
- **Number**: the level at the top right, 25 high, white on ink #141C33, about 29 x 31, turned 3 degrees.
- **Bar under the name**: spares toward the next level, 70% of the sticker's width, 6 high (7 on the cooler). White on dark, or blue on the near-white sheet. Hidden at level 8.
- **Ready to upgrade**: the number turns yellow with ink digits and a small up arrow, the bar turns yellow, and the number hops every 1.6 seconds, up about 5. Divyesh likes the hop. No hop with less motion on.
- The versus screen and the match can use the same edges, so both players see them. (Claude's pick, not asked for.)
- Code: `EDGE`, `artOf`, `sbar`, `stic` in `menus-v41/app.js` with `opt.stk` at 3; `.lvx`, `.sbr`, `.wdr` in `style.css`. See: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v41/index.html#stickers3

- **Tapping a sticker**: the page is red for toss and blue for defense, with the sticker large, one line on what it does, the eight levels as a row of steps with yours marked, spares, and Upgrade.
- Code: `mark`, `mk2`, `stic`, `cardSheet`, `lad` in `menus-v34/app.js`; `.mk` in `style.css`. See: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v34/index.html

**On the cooler**

| Part | Two toss | Two defense |
|---|---|---|
| Stickers, 89 x 85, top 183 | 44, 149, 257 | 44, 151, 257 |
| Red tag "On your toss", top 160 | 97, centered over its two | 45, over its one |
| Blue tag "On defense", top 160 | 261, over its one | 208, centered over its two |

Under each sticker: its name, 20 (18 on phones 380 wide or less). Toss stickers lean 4 degrees left, defense 4 degrees right.

Locked stickers are gray and faded, with the player level that opens them and no bar.

## Dragging (asked for by Divyesh, December 28, 2026, 5:16 AM)

Pictures: `screens/v25/sticker-drag-same-kind.jpg`, `sticker-drag-other-kind.jpg`. Code: `aim`, `lift`, `follow`, `drop`.

1. **Pick up**: hold a sticker on the sheet for 0.17 seconds without moving. It lifts off, a bit larger, 34 above the finger so you can see it, with a light buzz. A quick swipe still scrolls and a tap still opens it. Locked ones don't lift.
2. The page scrolls up to the cooler by itself.
3. **Which one comes off**, checked at the middle of the dragged sticker the whole time:
   - Over a sticker on the cooler: that one.
   - Anywhere else on the cooler: one of the same kind, the closest. So with one defense sticker on, a new defense sticker replaces it.
   - Dropping it on a sticker of the other kind changes which kind gets two.
   - Never one that would leave three of a kind. With one toss left on, that toss can't be pushed off by a defense sticker, and the closest defense one goes instead.
4. **Show it before they let go**: the one coming off slides down 54 and tilts 15 degrees, half off the cooler. A white strip over the two buttons says "Pots come off", or "Zigzag comes off: 1 toss, 2 defense" when the kinds change, or "Drop it on the cooler" when it's nowhere near.
5. **Let go**: the new one slaps on (0.26 seconds) and the old one flies back to its place on the sheet (0.38). Off the cooler, it flies back and nothing changes.

Until their first drag, the sheet starts with "Hold a sticker, then drag it onto the cooler." With less motion turned on, skip the flying.

The two buttons and the tap way below both stay.

## Picking the three

**With the two buttons.** Tapping the other one swaps the extra sticker: the second one of the kind you had two of comes off, and the last one you used of the other kind goes on. If there is no last one, use the first one they own. Tapping back brings the first one back. If they own no other sticker of that kind, leave it as it is and say "Unlock another one first".

**By tapping a sticker** (`swap-one.jpg`). The sheet from the bottom shows its scene picture, what it does, how to beat it, this level and the next, and the spares bar. Then "Stick it on in place of", with a button for each sticker that can come off. Leave out any swap that would make all three the same kind. A swap can change which kind has two, and the two buttons follow.

- This replaces "the oldest makes room" in the browser version, so the player always chooses what comes off.
- Yellow Upgrade button with its Coins price, gray with "14 more spares to level 5" when short.
- Already bringing it: gray "On your cooler".
- Every set has three different stickers and at least one of each kind. The server should check that too.
- A new player starts with Fireball, Pots, Slow-mo and Foam hands, which allows both. Start them on Fireball, Pots and Slow-mo. (Claude's pick.)

## Play page

No stickers here (Divyesh, December 28, 2026, 8:41 PM New York: "Let's go with the no stickers."). Take the two columns out. Players reach their stickers from the Stickers tab. See `PLAY-PAGE.md`.

## Versus screen (`versus-two-toss.jpg`, `versus-two-defense.jpg`)

**Sizes changed: see `VERSUS.md`.** Three in a row, toss first, each 51 wide and 4 apart, with a small "Level 4" tag, red for toss and blue for defense.

## In a match (`match-your-toss.jpg`, `match-their-toss-one.jpg`, `match-their-toss-two.jpg`)

**Show only this turn's stickers**: toss ones on your toss, defense ones on theirs. So one or two.

| Part | Taller than 700 | 700 tall or less |
|---|---|---|
| Sticker | 70 x 78 | 64 wide |
| Gap | 16 | 12 |
| One sticker, or the lower of two | 312, 616 | Same distance from the bottom right |
| Upper of two | 312, 521 | |

The lowest ends 150 above the bottom, plus the safe area, and 8 from the right. One sticker always sits in the lower spot. The cost is on a small white die, 23 wide, at its top left.

- **Can use now** (enough charge, none used this toss): yellow glow and a slow pulse. No pulse when the phone asks for less motion.
- **Can't use now**: slightly gray, 88% solid. Tapping it says why: "Pots cost 5. You have 4", or "One sticker a toss".
- **Charge**: six dots under the score, each 10 wide and 4 apart, centered, 49 from the top. Yellow when filled, dark when not. Shown on both sides' turns, because it is one bar for toss and defense.

## Checked

Dragging: by finger and mouse at 390 x 844 and 360 x 640, on the same kind, the other kind, the only one of a kind, empty cooler space, off the cooler, and from the bottom of the page.

In a browser at 390 x 844 and 360 x 640: 16 swaps on each, switching which kind gets two and back, and both splits through the versus screen and a match. Not on a real phone.
