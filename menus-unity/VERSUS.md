# Versus screen and lobby for Unity

**Asked for by Divyesh, December 28, 2026, 5:16 AM New York:** the opponents' legs were cut off at random. Cut them "where like the red meets the blue at that angle". Divyesh has this version and hasn't answered on it yet.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v25/index.html (tap Play).
- Exact code: `versus()` and `views()` in `menus-v25/app.js`, `wipe` in `guys.js`.
- Pictures: `screens/v25/versus.jpg`, `lobby.jpg`.

## The cut

- The red board covers the top 54% of the screen. Its bottom edge is a slant: 54% down on the left side, 47% down on the right side (456 and 397 at 390 x 844).
- Draw the opponents taller than the red board, so their legs pass the slant, then hide everything of theirs below that exact line. In Unity: a mask with the red board's shape, or draw the blue board on top of them. Your own two guys go on top of all of it.
- No straight bottom edge may ever show. Use the same rule in 1v1, 2v2 and the lobby.
- The edge has to be smooth, so turn on anti-aliasing for it.

## Places (left, top, width, height)

| Part | 390 x 844 | 360 x 640 |
|---|---|---|
| Box the opponents are drawn in | 0, 74, 390, 382 | 0, 74, 360, 272 |
| Box your guys are drawn in | 0, 457, 390, 387 | 0, 355, 360, 285 |
| Their banner | 180, 16, 210, 78 | 180, 16, 180, 78 |
| Your banner | 0, 744, 210, 78 | 0, 540, 180, 78 |
| Their three stickers, 51 wide, 4 apart | 10, 14 | Same |
| Your three stickers | 219, 769 | 189, 565 |

The stickers got a little smaller, because they used to overlap the banner. This replaces the sizes under "Versus screen" in `STICKERS.md`.

Not on a real phone yet.
