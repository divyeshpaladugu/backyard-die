# House screens for Unity

**Power-ups are stickers now (approved December 28, 2026).** Read `STICKERS.md` first. Where this file says card or copies, it means sticker or spares, and its power-up card pictures are out of date.

**Not approved.** Divyesh has seen these and hasn't answered on them. The coordinator chose to build them now because they are easy to change once playable. Divyesh did agree to the rules (Houses, 30 people, 300 trophies, House War, donations). The layout is Claude's.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v15/index.html . The yellow Options button switches between no House, in a House and before Frat House, the war's days, and "Quick lines only". It is only for the mock-up, so leave it out.
- Exact code: "Friends, House and War" in `menus-v15/app.js` and `menus-v15/style.css`, branch `claude/project-thread-q1j6gd`.
- Pictures of every screen: `screens/house/`, at 390 x 844 points. All positions below are left, top, width, height on that size.
- Colours, fonts, buttons and tape: `LOCKER-AND-FRIENDS.md`. House picture: `pictures/t_house.png`. War cup: `pictures/t_cupdie.png`. Banner cloth: `pictures/banners/`.
- All names, people and scores are made up.

## Build the first version like this

- **Chat with quick lines only.** No typing box, no rules page, no "hold to report". See `house-chat-lines.jpg` and `house-chat-lines-open.jpg`.
- Typed chat comes later (`house-chat-typing.jpg`, `house-rules.jpg`). Divyesh has decided on it, but it needs the word filter, reports and someone reading them first. Keep the bottom row the same height so the box can drop in.

## The sheet

Everything opens from the friends button at the top right, as one white sheet with three tabs. The same sheet holds the approved Friends list.

| Part | Place |
|---|---|
| Sheet, with a 7 red line on top | 0, 59, 390, 785 |
| Title | 16 from the left, 83 from the top, size 31 |
| Close | 338, 74, 44, 44 |
| Content, scrolls | 0, 126, 390, 644 |
| Tab row, dark blue | 0, 770, 390, 74 |
| Friends, House, War | 8 / 134 / 261, 780, 121, 56 |

The picked tab is yellow with ink words. The others are mid blue with white words. Add the bottom safe area under the tab row.

## Before 300 trophies (`house-locked.jpg`)

House and War show a small lock and open the same page: a photo of Frat House, greyed, "Reach Frat House", a yellow bar with "246 / 300 trophies", then three lines saying what a House gives you. Friends works as normal.

## No House yet (`house-find.jpg`)

- Search box: 16, 183, 358, 50. Filters the list as you type.
- Each row is 91 tall: banner 268 x 42 with the name, then "24 / 30" and average trophies. On the right a 78 x 50 button.
- **Join** (red) for open Houses, **Ask** (white) where an officer has to say yes. After asking it says "Asked". Invite-only Houses are not listed. Full Houses are not listed.
- **Start your own**, 1,000 Coins, yellow, below the list.

**Starting one** (`house-start.jpg`): live banner at the top, name (3 to 16 letters), a banner from the ones you own, then Anyone / Ask first / Invite only. "Start it 1,000" is grey until the name is long enough. Too few Coins opens the usual "Not enough Coins" sheet. Names need the same word filter as player names.

## In a House (`house-chat-lines.jpg`)

| Part | Place |
|---|---|
| House banner, opens the people list | 14, 126, 362, 68 |
| "10 / 30 people", on its corner | 280, 173, 96, 22 |
| Who is online, scrolls sideways, Invite last | 0, 194, 390, 85 |
| Chat | 0, 279, 390, 423 |
| Bottom row | 0, 702, 390, 68 |
| Ask, in the row | 12, 711, 58, 50 |
| Say something, in the row | 78, 711, 300, 50 |

- Chat: pale blue #E8EDF8, newest at the bottom. Others are white boxes with their face and name on the left. Yours are blue with white words on the right, no face. Joins and leaves are plain grey words in the middle.
- **Say something** opens the eight lines above the row: two columns, each 180 x 46, blue, size 18. The button turns into Close. Tapping a line sends it and closes the panel. The chat gets shorter, it is not covered.
- Lines, in this order: Who wants 2v2? / I'm in / Not right now / Nice win / Good game / Welcome! / Thanks! / Can anyone spare copies?
- If the server refuses a line for going too fast, say "Wait a moment" and keep the panel open. (Claude's wording.)
- A red dot on the friends button means something new in the chat. It goes when House is opened.

**Asking for a card** (`house-ask.jpg`): pick one of your unlocked cards, once a day, up to 5 copies. It needs one finished Ranked match that day.

**Giving**: the ask shows in the chat as a white box, 280 wide, with the card, a "2 / 5" bar and **Give 1, +10 Coins**. Under it, "You have 23, 5 left to give today".
- Only copies won in matches can be given. Bought, pass and daily-reward copies can't, so "You have" must count only the ones that can.
- The button is grey, with the reason in that small line, when you have none, have given 5 today, or haven't finished a Ranked match today. When full it says "All set".

**A person** (`house-person.jpg`), from any face: Invite to 2v2 (only while online), "+25% Coins when you win together, 5 left today", Block, Report. Keep Block and Report in the first version, because names can be rude too.

**People** (`house-people.jpg`): you first, then online, in a match, offline. Leader or Officer on the right. Invite people, then Leave this House, which asks once more (`house-leave.jpg`).

## War

| State | Picture |
|---|---|
| Monday to Wednesday, signing up | `war-sign-up.jpg` |
| Thursday to Sunday | `war-on.jpg`, scrolled down in `war-on-lower.jpg` |
| Finished | `war-over.jpg` |

- Sign-up: "7 of 10 are in". 5 are needed. "I'm in" turns into "You're in. Tap to drop out". A House with fewer than 5 people gets "Not enough people yet" and Send a link.
- War on: four rows, 58 each, in order of cups per person, yours yellow. One decimal. Then your three matches today (+3 for a win, +1 for a loss, dashed box if not played), Play Ranked, everyone's three dots, and the prizes with your place yellow.
- Prizes each: 600 Coins and 20 Diamond Dice, 400, 300, 200. You need 6 war matches for a prize.
- Finished: the title says "You won the war", "You came 2nd" and so on, then your prize and Collect.

## Elsewhere

- Play page: under the match type, "House War: 2 left today" in yellow, 15. Only on Ranked, only while you're signed up and have matches left.
- After a match: "+3 for your House" with the cup, or "Housemate bonus, 25% more Coins" (`screens/season/match-over.jpg`).

## Not drawn yet

- **An officer letting someone in.** Until then, use a line in the chat, "Jules wants to join", with Let in and No, seen only by the leader and officers.
- Promoting, removing people, changing the House's banner or who can join.
- What happens on a tie in a war, or when the leader leaves. Not decided.
- Checked in a browser at 390 x 844 and 360 x 640, not on a real phone.
