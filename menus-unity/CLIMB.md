# The climb, for Unity (menus-v27)

## Build this (December 28, 2026, menus-v50)

**Approved by Divyesh, 10:35 PM New York:** "Yeah, I like this design. Just clean it up and put it into the actual game. Make sure like the lights make sense ... there's not too many lights." They also asked if the reward cards should be redone. Claude said yes and took the boxes away; Divyesh hasn't seen that part yet. This section wins over anything below it.

- See it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v50/index.html , tap Frat House on Play.
- Pictures: `screens/v49/climb-*.png`. `climb-whole-420.png` is the entire page. They were taken before the real emotes went in, so the two emote pictures there are old.
- Exact code: `TIE` and `climb` in `menus-v50/app.js`; ".zrw" at the end of `style.css`.

### Rows

From the bottom, after 40 empty: Backyard 380 tall, Frat House 440, Tailgate 440, Beach 380, Rooftop 500, small rewards 114, emotes 184, your own row 92, then 110 empty at the top. 4,232 in all. "Height" below is from the bottom of that row.

### The string

- **One string from each place up to the next**, five places, four strings. It is tied to something real on the lower place and goes in behind the upper one, so it never shows through a place.

| From | Tied to | x | Height in its row |
|---|---|---:|---:|
| Backyard | the fence | 195 | 302 |
| Frat House | the roof's peak | 225 | 436 |
| Tailgate | the tent's peak | 213 | 338 |
| Beach | the palm tree | 325 | 338 |

- It ends behind the next place at x 195, height 150.
- In between it passes the middle of each reward row at x 232 when the reward is on the left, 158 when it's on the right, and x 195 behind your own row. Ease in and out between those points.
- Ink #1B2236, 3.6 wide, with a thin #5B6688 light line on its left.

### The bulbs

- **About 35 on the whole page**, down from about 120. `pictures/climb/bulb-on.png` and `bulb-off.png`, 84 x 84 with the glow, the socket's top on the string.
- **Two for each small reward:** one at the row's middle, leaning 46 degrees from straight down toward the reward, and one at the row's top edge, leaning 24 degrees to the side the string moves toward on its way up.
- **Emote rows:** one 40 below the middle (40 degrees) and one 40 above (34 degrees), then the one at the top edge.
- One at the top edge of each place, if that's at least 22 above where the string is tied.
- None at the top edge of a row right under your own row, and none on your own row.
- **If a bulb would lie on the string, flip it** to the other side at 24 degrees. The test: 30 further down, the string has moved more than 9 toward the bulb.
- **On** up to your most trophies ever and up to your own row, **off** above. Lit ones slowly dim to 86% and back over 4 seconds, not in step, and stay still with less motion on.
- When a new reward is reached, light its bulbs one after another going up. (Claude's idea, not in the mock-up.)

### The rewards

No box. The reward itself, with its amount on a small tag under it, the same idea as the floats on the Season page.

| | Small reward | Item |
|---|---|---|
| Picture | 92 x 68, coin pile, Diamond Die, or two stickers | 128 x 112, the banner 138 x 46 |
| Middle | x 122 on the left, 268 on the right | x 115 or 275; at a place, 14 from the right edge and 150 wide |
| Tag | amount, 24 high letters | name, 21, then an ink tag with the Diamond Dice that come with it |

- A 1.5 wide white edge around the picture and a flat shadow 4 down. The tag is white #FFFAF0, and overlaps the picture by 5.
- **Ready:** yellow tag, red Collect under it. **Collected:** picture at half strength, grey tag, green check.
- The trophy number sits across the string, as before: red when reached, ink when not.

### Also cleaned up

- `pictures/climb/rooftop.png` is new: the old one had black patches on the roof's corners.
- The Backyard sign says "Everyone starts here", not a trophy with 0.

**Asked for by Divyesh, December 28, 2026, 12:31 PM New York:** tapping your current place opens one page you scroll, Backyard at the bottom, with rewards at trophy milestones and something at every new place. The look and the rewards are Claude's. Divyesh has it and hasn't answered yet, so **keep every reward in one data file**.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v27/index.html , then tap Frat House on Play.
- Exact code: `climb`, `toYou`, `csee`, `cget`, `SKY` in `menus-v27/app.js`; `CLIMB` in `menus-v27/data.js`; "v27: the climb" in `style.css`.
- Pictures: `screens/v27/`, at twice 390 x 844. `cl-390-you.png` is what opens, 0 is the bottom, 4 is the top.

## Rewards

| Trophies | Reward | Trophies | Reward |
|---|---|---|---|
| 50 | 100 Coins | 900 | 300 Coins |
| 100 | 10 spares | 1,000 | Backflip emote |
| 200 | 150 Coins | 1,100 | 300 Coins |
| 300 Frat House | Frat House banner, 10 Dice | 1,200 Beach | Sea glass die, 15 Dice |
| 400 | 200 Coins | 1,300 | 350 Coins |
| 500 | Air guitar emote | 1,400 | 20 spares |
| 600 | 250 Coins | 1,500 | 15 Dice |
| 700 Tailgate | Flannel outfit, 10 Dice | 1,600 | 400 Coins |
| 800 | 15 spares | 1,700 | 450 Coins |
| | | 1,800 Rooftop | Tuxedo T-shirt, 25 Dice |

- The server pays, once ever, by the **most trophies the player has ever had**. A loss or the monthly cut never locks a reward or takes one back.
- Spares go on a sticker the player picks, the same page as daily spares.
- The six items come only from here, never the Shop. Nothing after 1,800 yet.

## The page

Sizes are for a 390 wide screen. Scale the whole page to the screen's width, up to 1.12. 

- **Rows:** see "Build this" above.
- **Sky:** 14 flat paper strips with uneven edges, from day blue at the bottom through orange and pink to night. Colors are in `SKY`. Paper clouds low down, small stars at the top. No smooth blend.
- **String of lights:** see "Build this" above.
- **Places:** pictures in `pictures/climb/` (backyard, frat-house, tailgate, beach, rooftop), 370 wide, see-through. They're renders of small 3D models with the game's own table and cups. The name is on torn tape: red with "You are here", white for places passed, ink for places ahead.
- **Rewards** alternate sides, with the trophy number across the cord: red when reached, ink when not. How they look: "Build this" above.
- **You:** red torn tape across the page between the last reward passed and the next, with your two guys' faces, trophies, and "80 to the next reward". After losses it says "Your best is 1,250".
- It opens with your row in the middle. When you scroll away, "Back to you" shows at the bottom right.
- "Collect 3 rewards" at the bottom left when two or more are waiting.
- On Play, a red dot beside the place's name when anything is waiting.

**Tapping an item** opens the same page as the Shop's try-on: outfits on one guy with the four faces to switch, the die turning, your banner large, the emote playing. Under it, "Reach Tailgate", then Collect or "280 to go", and Back to the same spot. Small Coins, Dice and spares rewards only react when ready.

## The six items

- Shirts: `pictures/climb/GUY-flannel.jpg` and `GUY-tux.jpg`, painted onto the same layout as the other outfits (1024 x 1024). Button pictures: `sh-flannel.png`, `sh-tux.png`.
- Banner: `banner-frat-house.png`, name plate #7D0F06.
- Die: body #7FDCC8 with patches of #92E6D3, white spots, slightly frosted. Button picture `die-seaglass.png`.
- **The two emotes are made; use the real ones.** Clips `air_guitar` (500) and `backflip` (1,000) are in `/mnt/project-files/unity-characters/emotes/emotes-GUY.json`, one file per guy, fixed on December 28 (`UNITY-NOTES.md` there). menus-v50 plays them.
  - Look-at pop-up: the backflip rises, so pull the camera back about a third (view 8.6 tall instead of 6.3) with the feet at the same height on screen, or his head leaves the top.
  - Small reward picture: air guitar at 1.5 s; backflip at 1.0 s, tucked with his face showing. Later moments hide his head.

Checked in a browser at 390 x 844 and 360 x 640, not on a real phone.
