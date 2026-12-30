# Chat menu, four emotes and level colors (mock-up menus-v60)

**Don't build yet. Divyesh asked for this on December 30, 2026, and hasn't said yes to it.** The House page belongs to the House redesign, which draws the level colors there. The mock-up still shows the old Stickers page: use the fridge version in `/mnt/project-files/stickers-page/unity/`. Sizes are points on a 390-wide phone. Pictures: `screens/v59/`.

## 1. Chat menu in a match
- One panel, 294 x 214 (version 41's was about 326 x 225). Top edge 66 below the safe area, right edge 48 from the side, so the chat button stays clear of it.
- Three columns. Eight lines and Mute, each 39 tall, 5 apart: Nice toss, Lucky!, Nice catch / Too easy, So close, Butterfingers / Good game, Run it back, Mute.
- Under them one row of the player's four emotes, 70 tall, cropped at the thigh so the pose is readable. Empty spots are not shown. If all are empty, leave the row out.
- **It is the same menu in ranked, practice and with friends.** Divyesh noticed ranked shows fewer choices than practice; fix that too.
- Moves that belong to a line still play with it (Lucky! shrug, Too easy brush, Nice toss clap, Run it back come on, Good game bow). They never take a spot.
- Win screen: the player's four first, then the five line moves, in a row that scrolls sideways.

## 2. Emotes in the Locker
- New tab after Glasses. **Swap leaves the tab row** and becomes a small button at the left of the guys, under the banner; it opens the same list of four guys.
- Tray 246 tall on this tab (212 on short phones). Four spots on top, then one line of help, then every owned emote in a row that scrolls sideways, "On" tag on the four in use, More in the Shop at the end.
- Emotes you can own: Wave (free, everyone), Sprinkler, Lawnmower, Air guitar, Backflip, Swim, Flamingo float.
- Tap an emote: the chosen guy does it once. If a spot is empty it goes in by itself. If all four are full, the spots light up and the next tap picks one.
- Drag an emote onto a spot (pull up, or hold for 0.2 s). Moving sideways scrolls. Dropping one already in use trades places. Tap a filled spot to watch it.
- The camera eases back for the backflip so his head stays in view.
- Buying or winning an emote fills the first empty spot. If none is empty: "Your four spots are full. Swap it in from your Locker."
- Save the four on the server with the outfit. New players: Wave and three empty spots.
- Pictures for buttons, seconds into the clip (turn): wave 1.6 (-29°), sprinkler 1.2 (-29°), lawnmower 0.7 (23°), air guitar 2.2 (23°), backflip 1.15 (69°), swim 3.2 (23°), flamingo 2.6 (23°).

## 3. Level colors
| Levels | Badge | Number | Edge |
|---|---|---|---|
| 1 to 9 | #FFFAF0 | #141C33 | same |
| 10 to 19 | #1F6DFF | white | same |
| 20 to 29 | #C9D1DD | #141C33 | slanted silver stripes, hard edges |
| 30 to 39 | #FFC814 | #141C33 | slanted gold stripes, hard edges |
| 40 and up | #141C33 | white | slanted rainbow stripes, hard edges |
- Exact stripes: `.lq0` to `.lq4` at the end of `style.css`. No fades.
- The edge goes around the whole banner, over the art: 3 thick, 4 on big banners, 2 in the score bar, with a 1-point ink line outside it so it shows on any background.
- Players' banners only. House banners and the banner list have none.
- Badge and edge: top bar, Locker, versus (new, both sides), 2v2, profiles. Edge only: score bar. Small badge before the name: friends list.
- Level pop-up gets a "Your color" row with all five. The mock-up lets you tap them to try; the game must not.
- For show only. It changes nothing in a match.

### More places (v60, screens in `screens/v60/`)
- **Friend's page** (tap a friend): now their two guys in what they wear, on grass, with their banner, badge and edge. Then Invite to a match (or Join), Remove, Block and Report in one row, and Back.
- **Played lately** and the **2v2 lobby** name tags: small badge before the name.
- **Win and loss screens:** the level-up reward shows the new badge and "Level up", or the sticker it unlocks.
- **New color moment**, only at levels 10, 20, 30 and 40: 0.9 s in, the player's banner drops in under the score with the old color. At 1.7 s the new color wipes across it left to right in half a second, then a yellow "New color" tag. It must stay clear of the winners' heads. With reduced motion, show the end state.
- Not used on: the big Play button, Shop, stickers, or the names above players during a point.

## 4. Curved corners
Versus banners sit 14 from the sides, no longer flush, and the stickers with their level labels sit 14 in and 26 up from the safe area. Checked in the browser with 59 and 34 safe areas and 55-point corners. Look at it on a real iPhone.

## Checked
Browser only: 360 x 640, 390 x 844, 430 x 932 and a computer window; tapping, trading, finger drag, sideways scroll; every banner with every edge. Not checked on a real phone or in Unity.
