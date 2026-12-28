# Invite friends on the Play page, for Unity

**Asked for by Divyesh, December 28, 2026, 5:18 AM New York:** a sticker on the main page that says invite friends and shows the rewards, because "people need to, like, really know it's there". Divyesh has this version and hasn't answered yet. The rewards themselves are approved: `/mnt/project-files/invites/BUILD-NOTES.md`.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v25/index.html
- Exact code: `invS`, `inviteF`, `LADDER` in `menus-v25/app.js`. Pictures: `screens/v25/play-invite.jpg`, `invite-friends.jpg`.

## The sticker

Art: `pictures/invite-sticker.png`, the final soda hat with the same white edge as the other stickers.

| Part | 390 x 844 | 360 x 640 |
|---|---|---|
| All of it, turned 3 degrees, right side up | 124, 89, 142, 126 | 118, 77, 124, 93 |
| Hat, wide | 92 | 58 |
| "Invite friends", ink on white tape | 21 | 18 |
| Next reward, ink on yellow | 16 | 15 |

- It sits in the middle at the top, between the toss and defense stickers, over the guys' heads. It may touch a hat but never a face.
- The yellow line names the **next** reward they haven't got: "1 more gets you 300" with the Coins picture, "2 more gets you 50" with a Diamond Die, then the banner's cloth, then the hat.
- After the fifth reward (20 friends) the sticker leaves Play for good. The page stays in Friends.
- It shows on every match type.

## The page it opens

The invite page that's already in the game, opened as a sheet over Play. Friends, "Invite friends" opens the same one.

"A friend counts once they finish three matches." Then five rows, 58 tall: number of friends, picture, reward. Got: faded with a green check. Next: yellow, with "2 to go". Below: the code with Copy, and a red "Share your code". If your page already has these, only match the row colors and the "to go" words.
