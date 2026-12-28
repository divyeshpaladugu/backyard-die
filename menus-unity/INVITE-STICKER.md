# Invite friends, for Unity (menus-v26)

**Asked for by Divyesh, December 28, 2026, 12:27 PM New York:** a smaller button, about the size of Season, lower on the screen, and a page that works like the season pass, with the friend counts along it and the soda hat shown on the guys. This replaces the big sticker over the guys' heads. Divyesh has this version and hasn't answered yet. The rewards are approved: `/mnt/project-files/invites/BUILD-NOTES.md`.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v27/index.html
- Exact code: `invS`, `inviteF`, `invP`, `rope`, `LADDER` in `menus-v27/app.js`. Pictures: `screens/v26/play.png`, `inv.png`.

Positions are left, top, width, height.

## On Play

| Part | 390 x 844 | 360 x 640 |
|---|---|---|
| Invite: soda hat over the word "Invite", ink on white | 320, 594, 60, 56 | 290, 410, 60, 56 |
| Season, across from it | 10, 594, 60, 56 | 10, 410, 60, 56 |
| Settings gear, moved here | 336, 66, 44, 44 | 306, 66, 44, 44 |

- Red dot with a count, and a jiggle, when a reward is waiting: `CUPS-LEVEL-AND-DOTS.md`. No words about the next reward.
- The defense sticker moves left so it clears the gear.
- After all five rewards are collected the button leaves Play. The page stays in Friends.

## The page

| Part | 390 x 844 | 360 x 640 |
|---|---|---|
| Your two guys in the yard, live 3D | 0, 96, 390, 360 | 0, 64, 360, 249 |
| Five rewards | 16, 479, 358, 60 | 16, 332, 328, 50 |
| Rope and posts | 16, 544, 358, 58 | 16, 387, 328, 42 |
| 1, 3, 5, 10, 20 | 16, 603, 358, 23 | 16, 430, 328, 23 |
| Name, and "19 more friends" or Collect | 16, 632, 358, 48 | 16, 455, 328, 44 |
| Code and Copy | 16, 684, 358, 61 | 16, 503, 328, 55 |
| Share your code | 16, 754, 358, 50 | 16, 564, 328, 46 |

- It opens on the soda hat, worn by both of your guys, in the clothes they have on. Closer camera for the hat. Tapping the guys turns them around once.
- Tapping a reward puts a yellow square behind it and shows it large: the banner with your own name on it, or the pile of Coins or Diamond Dice, in front of the guys.
- A post turns yellow when you reach it, and the rope between two posts fills red by how far you are between them.
- Reached but not collected: red dot. Collected: green check. Collect pays once, ever.
- One line at the bottom: "A friend counts after three matches."
- The soda hat goes on like the other hats, with the guy's own hat hidden. Use each guy's own file, since the straw ends at his mouth: `/mnt/project-files/unity-characters/items/UNITY-NOTES.md`.
