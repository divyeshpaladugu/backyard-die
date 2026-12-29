# Stickers for Unity

**Approved by Divyesh on December 28, 2026** ("Yeah, I like these stickers"). Power-ups are stickers, not cards, partly so the game looks less like Clash Royale. This replaces every power-up card in the older notes and in `old-comic-cards/`.

**You bring three (decided by Divyesh, December 28, 2026, 5:01 AM New York): two of one kind and one of the other.** Two toss and one defense, or one toss and two defense. This file was corrected at 5:10 AM. If you built from the earlier version, with 2, 3 or 4 slots, use this one.

Rules, costs and charging come from `/mnt/project-files/arcade/unity-handoff/NOTES.md`. This file is for how it looks and how you pick.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v25/index.html
- Exact code: `bring`, `keep`, `swaps`, `split`, `sheetIn`, `stk`, `cardSheet`, `versus` and `hud` in `menus-v25/app.js`.
- Screens: `screens/stickers/`, 390 x 844 points at double size. Ignore `old-two-or-four/`.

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
4. **Show it before they let go**: the one coming off slides down 54 and tilts 15 degrees, half off the cooler. A white strip over the two buttons says "Big pots comes off", or "Zigzag comes off: 1 toss, 2 defense" when the kinds change, or "Drop it on the cooler" when it's nowhere near.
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
- A new player starts with Fireball, Big pots, Slow-mo and Foam hands, which allows both. Start them on Fireball, Big pots and Slow-mo. (Claude's pick.)

## Play page (`play-two-toss.jpg`, `play-two-defense.jpg`)

Toss top left, defense top right, sticker only, each 55 x 62. Left side at 26, right side at 309. The first is at 80 from the top, the second at 144. The side with one keeps the top spot. Tapping one opens the Stickers page. Hidden for No power-ups.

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
- **Can't use now**: slightly gray, 88% solid. Tapping it says why: "Big pots costs 5. You have 4", or "One sticker a toss".
- **Charge**: six dots under the score, each 10 wide and 4 apart, centered, 49 from the top. Yellow when filled, dark when not. Shown on both sides' turns, because it is one bar for toss and defense.

## Checked

Dragging: by finger and mouse at 390 x 844 and 360 x 640, on the same kind, the other kind, the only one of a kind, empty cooler space, off the cooler, and from the bottom of the page.

In a browser at 390 x 844 and 360 x 640: 16 swaps on each, switching which kind gets two and back, and both splits through the versus screen and a match. Not on a real phone.
