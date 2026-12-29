# The climb, for Unity (menus-v27)

## Build this (December 29, 2026, menus-v53)

**Changed since v52, Beach only:** the flag and its pole are gone (Divyesh: no country flags in the game, and no flag on the beach). Swap `pictures/climb/beach.png` (908 x 658, was 908 x 665) and move the cord's tie to x 119, height 352. It is wound round the corner post of the lifeguard's lookout now. Picture: `screens/v53/climb-beach.png`. Everything else is as in v52. No other place, banner or page shows a flag.


**Approved by Divyesh, 10:35 PM New York:** "Yeah, I like this design. Just clean it up and put it into the actual game. Make sure like the lights make sense ... there's not too many lights." They also asked if the reward cards should be redone. Claude said yes and took the boxes away. Divyesh, 10:56 PM, after seeing it: "I like the climb a lot better. I think we can add this in." They also asked for the lights in 3D to match the places; that is what v51 adds, and Divyesh hasn't answered on it yet. This section wins over anything below it.

- See it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v53/index.html , tap Frat House on Play.
- Pictures: `screens/v52/` (newest), `screens/v51/climb-3d-lights.png` for the lights up close.
- Exact code: `TIE` and `climb` in `menus-v53/app.js` (`lay` draws the cord); ".zrw" at the end of `style.css`.

### Rows

From the bottom, after 40 empty: Backyard 380 tall, Frat House 440, Tailgate 440, Beach 380, Rooftop 500, small rewards 114, emotes 184, your own row 92, then 110 empty at the top. 4,232 in all. "Height" below is from the bottom of that row.

### The places (all five pictures are new in v52, swap them all)

Divyesh found things passing through each other on the phone. Every model was measured for parts that touch and all five were rendered again: `pictures/climb/backyard.png`, `frat-house.png`, `tailgate.png`, `beach.png`, `rooftop.png`.

- **Keep them all at one scale, so the table, cups and die are the same size in every place.** Don't fit each picture to its row. Widths on a 390 page: Backyard 340, Frat House 340, Tailgate 340, Beach 354, Rooftop 343, height to match, centered, bottom edge 112 above the row's bottom (Backyard 90). Frat House and Tailgate stick out of the top of their rows by about 10; that's fine.
- **Frat House banner:** new art, `banner-frat-house.png`, used everywhere the banner is. As the reward it is a cloth hung on a rope, `banner-frat-house-hung.png`, 158 x 73, no frame.

### The string

- **One string from each place up to the next**, five places, four strings. It is wound round a real thing on the lower place (modeled into the place pictures) and goes in behind the upper one.

| From | Tied to | x of the knot | Height in its row |
|---|---|---:|---:|
| Backyard | a tall fence post | 236 | 317 |
| Frat House | the chimney | 226 | 422 |
| Tailgate | the pole on the tent | 213 | 366 |
| Beach | the corner post of the lifeguard's lookout (no flag, not the palm) | 119 | 352 |

- It ends behind the next place at x 195, height 150.
- In between it passes the middle of each reward row at x 232 when the reward is on the left, 158 when it's on the right, and x 195 behind your own row. Ease in and out between those points.
- **The cord is a picture of 3D twisted cord**, `pictures/climb/bulbs/cord.png`: one full twist, repeats top to bottom. In Unity, a line 7.2 wide with this texture tiled every 21.4 along its length.
- **Order:** cord, bulbs, then the places. Then draw the first 62 of each string again on top of its lower place, so it leaves the knot in front of the chimney, post or pole.

### The bulbs

- **About 32 on the whole page.** Ten angles, each lit and off: `pictures/climb/bulbs/bulb-on-0.png` to `bulb-off-9.png`. 0 to 4 hang to the left, 5 to 9 to the right, leaning 12, 20, 26, 33 and 40 degrees.
- They were rendered with the same camera angle and sun as the places. **Never rotate or mirror them in the game**, or the light comes from the wrong side; pick another angle instead.
- Shown 121 x 121, glow included. **The black joint sits on the string:** it is 60.5 from the left and 32.3 from the top.
- **Small rewards, two each:** one 10 below the row's middle on the reward's side, one 12 below the row's top edge on the side the string moves toward on its way up.
- **Emote rows:** 44 below the middle, 26 above it (both on the emote's side), and 12 below the top edge.
- One at the top edge of each place. None within 66 above a knot, none under or on your own row.
- **Which angle:** beside a small reward, alternate 33 and 40. Beside an emote (both), alternate 26 and 33. Everywhere else, and for a flipped one, go round 12, 26, 20.
- **If a bulb would lie on the string, use the other side.** The test: 30 further down, the string has moved more than 9 toward the bulb.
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
