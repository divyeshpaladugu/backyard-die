# Finding a match, for Unity (menus-v35)

**Asked for by Divyesh, December 28, 2026, 3:46 PM New York:** redo the finding a match screen and put tips at the bottom, random each time, that you can tap through. The match found screen is liked and stays. **Three designs are with Divyesh and none is chosen yet. Don't build one until that's settled.** The tips and "Every design" below hold for all three.

- See them: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v35/index.html#find1 (also #find2, #find3). The yellow 1, 2, 3 and Found are only for the mock-up.
- Exact code: from "Finding a match" down in `menus-v35/app.js` (`finding`, `findViews`, `gotOne`, `tipFor`, `flick`), "finding a match" in `style.css`.
- Pictures: `screens/v35/`.

## Every design

| Part (left, top, width, height) | 390 x 844 | 360 x 640 |
|---|---|---|
| "Finding a match" on red tape, centered | top 18 | top 10 |
| Under it, "Near 420 trophies" and the time waited, 0:04 | top 76 | top 57 |
| Tip | 12, 684, 366, 86 | 12, 504, 336, 72 |
| Cancel | 12, 780, 366, 50 | 12, 584, 336, 46 |

- While connecting, the second line says "Connecting". Then:
- Second line: "Near N trophies" in Ranked. 2v2 alone: "A teammate and two people to play". 2v2 with a friend: "Two people for you and NAME".
- The wait is 5 to 10.5 seconds, 7.7 on average, sometimes much shorter. **Never flash by.** Show it at least 2.5 seconds, even if someone is found at once.
- When found: Cancel stops working at that moment, the title becomes "Match found" on yellow, the tip slides down out of the way, and after about 1.1 seconds the match found screen comes in. Keep loading the match behind it.
- Cancel goes back to Play. The phone's back button does the same. If the server says found and cancel cross, found wins.
- If the connection drops, go back to Play and say "Can't connect. Try again".
- With less motion on: nothing slides or drops, and the guys stand still.

## Tips

All words are in `tips.js` here, and in the document Divyesh can edit: https://claude.ai/artifact/LwnXCxYyxVrn5rMcgm3gKt . Take the latest words from that document. Keep them in one data file.

- One when the screen opens. A tap shows another. It never changes by itself.
- Below player level 4: the eight marked `new`, in order, each one once. After that, any that fits, but none of the last eight shown. Save which were shown.
- `card` tips show that sticker's picture. They and the `charge` ones are left out of No power-ups. Below level 4, only for stickers the player owns.
- `ranked` tips only in Ranked. The win streak one only below 1,800 trophies.
- **Check each tip against how the Unity game really plays**, and tell the coordinator if one is wrong. They were checked against the browser game and the power-up notes. Above all: calling the number, kick points, Slow-mo making you faster, and Lids only working while the die rises.

## 1. At the table (Claude's pick)

The real arena of your own trophy place, sharp, with your two guys and their cups at the far end. The end near you is empty.

- Camera, in feet, table in the middle and its top 2.5 up: stands at 0.1, 6.4, 12.4 and looks at 0, 3.9, -3. That point sits 40% down the screen. Width of the view: 24 degrees at 390 x 844, 28 at 360 x 640. It stays still.
- Guys: x -1.15 and 1.15, z -4.9, on the ground. Their cups: x -1.5 and 1.5, z -3.5.
- Two dashed white rings on the empty end at x -1.5 and 1.5, z 3.3.
- Every 4 seconds or so one of them does a small move: come on, shrug, slow clap, too easy. Tapping a guy makes him do one. Same moves as the free emotes.
- Found: the other team's cups drop onto the rings, 0.28 seconds each, the second 0.14 later, with their own cup design and the table knock sound. Then the red board slides in from the top and the blue one from the bottom (0.3 seconds), the guys and banners fade in, and "VS" pops.
- 2v2 alone: your teammate is a dark blue shape until found.
- Use the arena already loaded behind this screen now, your own highest place. The match may be somewhere else, so never name the place here. That one loads behind the match found screen, as it does now.
- Reuse the Shop's splash preview for the guys, table and cups, filling the screen. Measure it on a phone.

## 2. Who's next?

The match found screen from the start: same boards, and your guys already in their final places. On the red side, dark shapes of two guys slide past, a new pair every 0.6 seconds. Found: the real two slide in and stop, then banners, stickers and "VS" fade in.

## 3. Warm up

The same arena from your end of the table. Flick the die at one of two cups. It helps close ones in, and says "In the cup", then "3 in a row". No rewards and nothing saved. If someone is found while the die is in the air, let it land first.

Checked in a browser at 390 x 844 and 360 x 640. Not in Unity and not on a real phone.
