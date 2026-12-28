# Finding a match, for Unity (menus-v35)

**Asked for by Divyesh, December 28, 2026, 3:46 PM New York:** redo the finding a match screen and put tips at the bottom, random each time, that you can tap through. The match found screen is liked and stays. **Divyesh chose design 2, "Who's next?", at 4:06 PM**, because it turns into the match found screen instead of adding another screen. Build that one only.

- See them: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v35/index.html#find2 . The yellow 1, 2, 3 and Found are only for the mock-up.
- Exact code: from "Finding a match" down in `menus-v35/app.js` (`finding`, `findViews`, `gotOne`, `tipFor`, `flick`), "finding a match" in `style.css`.
- Picture: `screens/v35/find-2a.png`. The match found screen is in `VERSUS.md`.

## Layout

| Part (left, top, width, height) | 390 x 844 | 360 x 640 |
|---|---|---|
| "Who's next?", white, 54 (44 on the small phone), top left on the red | 12, 14 | 12, 10 |
| Under it, on white tape, "Near 420 trophies" and the time waited, 0:04 | 12, 72 | 12, 56 |
| Tip | 12, 684, 366, 86 | 12, 504, 336, 72 |
| Cancel | 12, 780, 366, 50 | 12, 584, 336, 46 |

- Second line: "Near N trophies" in Ranked. 2v2 alone: "A teammate and two people to play". 2v2 with a friend: "Two people for you and NAME".
- The wait is 5 to 10.5 seconds, 7.7 on average, sometimes much shorter. **Never flash by.** Show it at least 2.5 seconds, even if someone is found at once.
- When found: Cancel stops working at that moment, the title becomes "Match found" in yellow, and the tip and Cancel slide down out of the way (0.25 seconds). After 0.9 seconds the title goes and the banners, stickers and "VS" fade in (0.3 seconds). **It is one screen the whole way: the boards and your guys never move or reload.** Keep loading the match behind it.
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

## The two halves

- Red and blue boards, the slant and the cut are exactly those in `VERSUS.md`.
- **Blue**: your two guys, already where they stand in the match found screen, in what they have on. Your banner and stickers wait, since the tip is there.
- **Red**: dark red shapes of two guys (color #3A0502, no faces or clothes visible) slide in from the right and stop, 0.2 seconds, a new pair every 0.6 seconds. Use the four characters, never the same pair twice in a row. They are only shapes, never real players' names or looks.
- **Found**: the real two slide in the same way, in full color, in 0.3 seconds, and stay.
- 2v2 alone: your teammate is a dark blue shape until found. With a friend, the friend's guy stands there.
- With less motion on, the shapes change without sliding, every 1.6 seconds.
- The arena isn't seen here, so it doesn't matter that the match may be in the other player's.
- While connecting, the second line says "Connecting".

Checked in a browser at 390 x 844 and 360 x 640. Not in Unity and not on a real phone.
