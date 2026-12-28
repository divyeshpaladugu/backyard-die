# House screens for Unity

**Power-ups are stickers now (approved December 28, 2026).** Read `STICKERS.md` first. Where this file says card or copies, it means sticker or spares, and its power-up card pictures are out of date.

**Not approved.** Divyesh asked for House in the bottom bar, has seen this version and hasn't answered on it. The coordinator chose to build it now, on December 28, 2026, because it's easy to change. Divyesh did agree to the rules (Houses, 30 people, 300 trophies, House War, donations). The layout is Claude's.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v23/index.html . The yellow Options button switches between no House, in a House and before Frat House, the war's days, and "Quick lines only". It is only for the mock-up, so leave it out.
- Exact code: "Friends, House and War" in `menus-v23/app.js` and `menus-v23/style.css`, branch `claude/project-thread-q1j6gd`.
- Pictures with House as its own tab: `screens/tabs/house.jpg`, `house-lines-open.jpg`, `house-war.jpg`, `house-find.jpg`, `house-locked.jpg`. `screens/house/` has every other state, drawn when House was inside the friends sheet: use those for what's in them, not where the page sits. All positions below are left, top, width, height at 390 x 844.
- Colours, fonts, buttons and tape: `LOCKER-AND-FRIENDS.md`. House picture: `pictures/t_house.png`. War cup: `pictures/t_cupdie.png`. Banner cloth: `pictures/banners/`.
- All names, people and scores are made up.

## Build the first version like this

- **Chat with quick lines only.** No typing box, no rules page, no "hold to report". See `screens/tabs/house.jpg` and `house-lines-open.jpg`.
- Typed chat comes later (`house-chat-typing.jpg`, `house-rules.jpg`). Divyesh has decided on it, but it needs the word filter, reports and someone reading them first. Keep the bottom row the same height so the box can drop in.

## The page

House is the last tab at the bottom right. See `TABS.md` for the bar. It's a page, so there is no Close button. Friends is separate, behind the button at the top right.

| Part | Place |
|---|---|
| White page over `backgrounds/play/room.jpg` (`screens/tabs/house.jpg`) | 9, 68, 372, 636 |
| Title: House, House War, Join a House or Houses | 25 from the left, 83 from the top, size 31 |
| Content, scrolls | 9, 125, 372, 579 |
| House and War row, dark blue | 0, 704, 390, 68 |
| House | 8, 714, 185, 50 |
| War | 198, 714, 185, 50 |
| Bottom tabs | 0, 772, 390, 72 |

The picked one of House and War is yellow with ink words, the other mid blue with white words. It opens on House. With no House yet, or below 300 trophies, that row is hidden and the page runs down to the bottom tabs.

## Before 300 trophies (`screens/tabs/house-locked.jpg`)

The House tab shows a small lock and still opens: a photo of Frat House, greyed, "Reach Frat House", a yellow bar with "246 / 300 trophies", then three lines saying what a House gives you.

## No House yet (`screens/tabs/house-find.jpg`)

- Search box: 25, 183, 340, 50. Filters the list as you type.
- Each row is 91 tall: banner 268 x 42 with the name, then "24 / 30" and average trophies. On the right a 78 x 50 button.
- **Join** (red) for open Houses, **Ask** (white) where an officer has to say yes. After asking it says "Asked". Invite-only Houses are not listed. Full Houses are not listed.
- **Start your own**, 1,000 Coins, yellow, below the list.

**Starting one** (`house-start.jpg`): live banner at the top, name (3 to 16 letters), a banner from the ones you own, then Anyone / Ask first / Invite only. "Start it 1,000" is grey until the name is long enough. Too few Coins opens the usual "Not enough Coins" sheet. Names need the same word filter as player names.

## In a House (`screens/tabs/house.jpg`)

| Part | Place |
|---|---|
| House banner, opens the people list | 23, 125, 344, 68 |
| "10 / 30 people", on its corner | Right edge of the banner, 173, 96, 22 |
| Who is online, scrolls sideways, Invite last | 9, 193, 372, 85 |
| Chat | 9, 278, 372, 356 |
| Bottom row | 9, 634, 372, 70 |
| Ask, in the row | 21, 645, 58, 50 |
| Say something, in the row | 87, 645, 282, 50 |

- Chat: pale blue #E8EDF8, newest at the bottom. Others are white boxes with their face and name on the left. Yours are blue with white words on the right, no face. Joins and leaves are plain grey words in the middle.
- **Say something** opens the eight lines above the row: two columns, each about 170 x 46, blue, size 18. The button turns into Close. Tapping a line sends it and closes the panel. The chat gets shorter, it is not covered.
- Lines, in this order: Who wants 2v2? / I'm in / Not right now / Nice win / Good game / Welcome! / Thanks! / Can anyone spare one?
- If the server refuses a line for going too fast, say "Wait a moment" and keep the panel open. (Claude's wording.)
- A red dot on the House tab means something new in the chat. It goes when House is opened.

**Asking for a sticker** (`house-ask.jpg`): pick one of your unlocked stickers, once a day, up to 5 spares. It needs one finished Ranked match that day.

**Giving**: the ask shows in the chat as a white box, 280 wide, with the sticker, a "2 / 5" bar and **Give 1, +10 Coins**. Under it, "You have 23, 5 left to give today".
- Only spares won in matches can be given. Bought, pass and daily-reward spares can't, so "You have" must count only the ones that can.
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
- War on: four rows, 58 each, in order of cups per person, yours yellow. One decimal. Then your three matches today (`screens/tabs/house-war.jpg`: +3 for a win, +1 for a loss, dashed box if not played), Play Ranked, everyone's three dots, and the prizes with your place yellow.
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
