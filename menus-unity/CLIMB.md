# The climb, for Unity (menus-v27)

## The lights (December 28, 2026, menus-v48)

Divyesh, 10:30 PM New York, about the version with strings going back and forth (menus-v44): likes the real bulbs, but asked if the original way the lights flow, "more vertical", would look better. So the original winding string is back with the new bulbs. **This replaces the back and forth strings and their clothespins, which are out.** Divyesh has it and hasn't said yes yet. Places, rewards and row heights are the ones in "The page" below.

- See it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v48/index.html , tap Frat House on Play. Pictures: `screens/v48/climb-*.png`. Code: `climb`, from `pts` to `bulbs`, in `menus-v48/app.js`.
- **One string from Backyard to Rooftop**, passing 37 to the side of the middle at each reward, on the number's side, and through the middle behind each place and your own row. It eases between those points.
- **String:** ink #1B2236, 3.6 wide, with a thin #5B6688 light line on its left.
- **Bulbs:** `pictures/climb/bulb-on.png` and `bulb-off.png`, 84 x 84 including the glow, one every 30 up the string, left and right in turn. The socket's top sits on the string, and the bulb leans out 52 degrees from straight down, or 38 beside a reward so it doesn't go behind it.
- **On** up to your most trophies ever, **off** above. Lit ones slowly dim to 86% and back over 4 seconds, not in step, and stay still with less motion on.
- When a new reward is reached, light its bulbs one after another going up. (Claude's idea, not in the mock-up.)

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

Sizes are for a 390 wide screen. Scale the whole page to the screen's width, up to 1.12. It is 4,090 tall.

- **Rows from the bottom:** Backyard 380 tall, other places 440 (Beach 380, Rooftop 500), small rewards 104, emotes 178, your own row 92.
- **Sky:** 14 flat paper strips with uneven edges, from day blue at the bottom through orange and pink to night. Colors are in `SKY`. Paper clouds low down, small stars at the top. No smooth blend.
- **String of lights:** see "The lights" above.
- **Places:** pictures in `pictures/climb/` (backyard, frat-house, tailgate, beach, rooftop), 370 wide, see-through. They're renders of small 3D models with the game's own table and cups. The name is on torn tape: red with "You are here", white for places passed, ink for places ahead.
- **Rewards** alternate sides, with the trophy number across the cord: red when reached, ink when not. Tile white; yellow with a red "Collect" when ready; grey with a green check when collected.
- **You:** red torn tape across the page between the last reward passed and the next, with your two guys' faces, trophies, and "80 to the next reward". After losses it says "Your best is 1,250".
- It opens with your row in the middle. When you scroll away, "Back to you" shows at the bottom right.
- "Collect 3 rewards" at the bottom left when two or more are waiting.
- On Play, a red dot beside the place's name when anything is waiting.

**Tapping an item** opens the same page as the Shop's try-on: outfits on one guy with the four faces to switch, the die turning, your banner large, the emote playing. Under it, "Reach Tailgate", then Collect or "280 to go", and Back to the same spot. Small Coins, Dice and spares rewards only react when ready.

## The six items

- Shirts: `pictures/climb/GUY-flannel.jpg` and `GUY-tux.jpg`, painted onto the same layout as the other outfits (1024 x 1024). Button pictures: `sh-flannel.png`, `sh-tux.png`.
- Banner: `banner-frat-house.png`, name plate #7D0F06.
- Die: body #7FDCC8 with patches of #92E6D3, white spots, slightly frosted. Button picture `die-seaglass.png`.
- **The two emotes don't exist.** The mock-up plays "Come on" and the bow instead. Both need new animation for all four guys.

Checked in a browser at 390 x 844 and 360 x 640, not on a real phone.
