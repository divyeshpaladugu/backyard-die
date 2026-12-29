# House screens for Unity

## Newest, build this (December 28, 2026, menus-v43)

Divyesh, 9:34 PM New York: "I like this idea a lot ... maybe just go ahead and build it, and then maybe I'll figure it out after it's built, like in the app." So build it, and **keep every number below in one place, because it will be tuned in the app**. This replaces "The page" and "In a House" below. No House yet, before 300 trophies, asking, giving, the person page and War still stand.

- See it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v43/index.html#house1 (the 1, 10, 30 switch is only for the mock-up)
- Pictures: `screens/v43/house-*.png`. The three `-whole` ones show the entire House with 1, 10 and 30 people.
- Exact code: `frat`, `person`, `FLOORS`, `SEAT`, `PORCH`, `TABLE`, `hzPage` in `menus-v43/app.js`; `POSES` and `still` in `guys.js`.

### The house

One page you scroll, 390 wide, scaled down on narrower phones. It opens at the bottom, on the porch. From the bottom: the yard and porch, then one floor for every five more people, then the roof.

| Piece | Tall | Picture in `pictures/house/` |
|---|---:|---|
| Yard and porch | 424 | `hz-yard.png`, then `hz-yard-table.png` over it (v57, see below) |
| Living room, kitchen, game room, movie room, in that order | 236 each | `living.png`, `kitchen.png`, `game.png`, `movie.png`, and a `-dark` one of each |
| Rooftop, only at 26 people or more | 268 | `top.png`, always lit |
| Roof, on every House without the rooftop | 176 | `roof.png` |

- Pictures are 480 wide with the middle on the page's middle, so 45 hangs off each side.
- **Floors, counting the porch as one:** people divided by 5, rounded up, never fewer than 2. So 1 to 10 people is the porch and living room, 30 is all six.
- The roof has an ink sign with what opens next: "Kitchen opens **at 11 people**". Growing by floor is Claude's idea; Divyesh has seen it and didn't object.
- A room uses its dark picture when nobody in it is awake.
- Sky #2C3F9C with 26 small white stars at the top.

### New porch pictures (December 29, menus-v57)

- They replace `yard.png`. Both are 1440 x 1273 for 480 x 424 points, at the same spot: 45 hangs off each side.
- Smooth string lights, the garden lamps are gone, and the table is the real one from the match, at the people's size.
- **Order, back to front:** `hz-yard.png`, people on the porch and steps, `hz-yard-table.png`, people in a match, name tags.
- The table's shadow is in `hz-yard.png` and grass covers its feet, so always draw both. If the table moves, ask for new pictures.
- Spots and numbers below are unchanged. Screens: `screens/v57/house-porch-*.png`.

### Who goes where

1. **In a match now:** up to four stand at the die table in the yard. More than four count as online.
2. **Online:** fill five spots a floor, from the porch up. The person who gave the most spares this week sits first, in the porch's left chair, with a yellow name tag, "Gave 41 this week". If they aren't online, that chair is filled second. You are always one of the first two.
3. **Offline:** fill the empty spots from the top floor down, so the bottom is who's here and the top is asleep.
4. Fewer than five people: rooms stay lit and four yellow Invite squares show where people would be.

Spots, as x from the middle and y up from the bottom of that piece, where the feet are, in filling order:

| Where | Spots |
|---|---|
| Any room | 0, 38 · -143, 14 · 143, 14 · -71, 38 · 71, 38 |
| Porch | -140, 190 · 0, 132 · 140, 190 · -60, 132 · 60, 132 |
| Die table | -124, 40 · 124, 40 · -162, 62 · 162, 62 |

### The people

- Each one is **the housemate's left guy as he is dressed now**, 25 points to a foot, seen from 12 degrees above.
- Online: sitting on their phone or just sitting. In a match: standing at the table, one about to toss. Offline: sitting asleep with a pink sleep mask in place of their glasses, one of three ways (slumped back, head down, leaning), always the same way for the same person, with two small Zs floating.
- Everybody asleep is sitting up. Nobody lies down. (Divyesh)
- **Draw each person once and keep the picture**, by character, outfit, hat, glasses and pose. A full House is 30 pictures, never 30 live models. Each picture breathes by stretching 1.4% taller and back over 3.2 seconds, not in step. Draw them one a frame so the page opens right away.
- Name tag at the feet: white, pale blue #C9D4F3 when asleep, yellow for the top giver. You are "You".
- Tapping anyone opens the person page.

### On top of it, always in place

| Part | 390 x 844 |
|---|---|
| House name, red, with "10 / 30" on white. Opens the people list | 12, 66, 46 tall |
| Invite, yellow | right edge 12 in, 66, 46 tall |
| Ink panel at the bottom, right above the tabs | full width, 128 tall |
| House War button inside it | 10 in from the sides, 50 tall |
| Ask | 58 x 52 |
| Newest chat message with a face, opens the chat | the rest of the row, 52 tall |

- On short phones: War button 44, Ask and chat 47.
- **Chat** opens over the page as a tall sheet with a close button. A red number on the row counts asks waiting for you. The first version still has quick lines only, so its bottom row is Ask and Say something, not the typing box in the picture.
- **People list:** face, name, role, trophies, state, and how many spares they gave this week.
- The server also has to share, per housemate, **spares given this week**, starting over on Monday.
- Divyesh asked if the chat and the rest are in a good spot. Claude said yes. It may change after Divyesh tries it.

Checked in a browser at both sizes with 1, 10 and 30 people. Not on a real phone, and not for speed.

**Power-ups are stickers now (approved December 28, 2026).** Read `STICKERS.md` first. Where this file says card or copies, it means sticker or spares, and its power-up card pictures are out of date.

**The parts below are older.** Divyesh asked for House in the bottom bar and hadn't answered on this older layout. The coordinator chose to build it now, on December 28, 2026, because it's easy to change. Divyesh did agree to the rules (Houses, 30 people, 300 trophies, House War, donations). The layout is Claude's.

- Tap through it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v25/index.html . The yellow Options button switches between no House, in a House and before Frat House, the war's days, and "Quick lines only". It is only for the mock-up, so leave it out.
- Exact code: "Friends, House and War" in `menus-v25/app.js` and `menus-v25/style.css`, branch `claude/project-thread-q1j6gd`.
- Pictures with House as its own tab: `screens/tabs/house.jpg`, `house-lines-open.jpg`, `house-war.jpg`, `house-find.jpg`, `house-locked.jpg`. `screens/house/` has every other state, drawn when House was inside the friends sheet: use those for what's in them, not where the page sits. All positions below are left, top, width, height at 390 x 844.
- Colours, fonts, buttons and tape: `LOCKER-AND-FRIENDS.md`. House picture: `pictures/t_house.png`. War cup: `pictures/t_cupdie.png`. Banner cloth: `pictures/banners/`.
- All names, people and scores are made up.

## Build the first version like this

- **Chat with quick lines only.** No typing box, no rules page, no "hold to report". See `screens/tabs/house.jpg` and `house-lines-open.jpg`.
- Typed chat comes later (`house-chat-typing.jpg`, `house-rules.jpg`). Divyesh has decided on it, but it needs the word filter, reports and someone reading them first. Keep the bottom row the same height so the box can drop in.

## The page (older, replaced by the top of this file)

House is the last tab at the bottom right. See `TABS.md` for the bar. It's a page, so there is no Close button. Friends is separate, behind the button at the top right.

**Changed December 28, 2026, 5:16 AM (Divyesh asked):** no House and War buttons at the bottom. War opens from a button inside the page. Pictures of the new layout: `screens/v25/house.jpg`. The pictures in `screens/tabs/` still show the old row.

| Part | 390 x 844 | 360 x 640 |
|---|---|---|
| White page over `backgrounds/play/room.jpg`, down to the bottom tabs | 9, 68, 372, 704 | 9, 68, 342, 500 |
| House banner, opens the people list | 23, 82, 344, 68 | 23, 82, 314, 68 |
| **House War button** | 23, 159, 344, 56 | 23, 159, 314, 56 |
| Who is online, scrolls sideways | 9, 215, 372, 85 | 9, 215, 342, 85 |
| Chat | 9, 300, 372, 402 | 9, 300, 342, 198 |
| Bottom row | 9, 702, 372, 70 | 9, 498, 342, 70 |

- In a House there is no "House" title. With no House yet, or below 300 trophies, the titles stay: Join a House, Houses.
- Invite stays pinned at the right end of the online row, so it's always in view.

**The House War button**: dark blue #17387A, war cup on the left, "House War" (23, white), a small line under it, yellow words on the right, then an arrow.

| When | Small line | Right |
|---|---|---|
| War on | You're 1st of 4 | 1 left today, or Done today |
| Sign-up days | Starts Thursday | Sign up with a red dot, then You're in |
| War over | You came 1st | Collect with a red dot, then nothing |
| Fewer than 5 people | 5 people needed to play | |

**The War page** takes over the same white page. A back arrow (13, 82, 44, 44) sits left of its title. The arrow, or tapping the House tab again, goes back to the House. Leaving for another tab also resets it, so House always opens on the House.

## Before 300 trophies (`screens/tabs/house-locked.jpg`)

The House tab shows a small lock and still opens: a photo of Frat House, greyed, "Reach Frat House", a yellow bar with "246 / 300 trophies", then three lines saying what a House gives you.

## No House yet (`screens/tabs/house-find.jpg`)

- Search box: 25, 183, 340, 50. Filters the list as you type.
- Each row is 91 tall: banner 268 x 42 with the name, then "24 / 30" and average trophies. On the right a 78 x 50 button.
- **Join** (red) for open Houses, **Ask** (white) where an officer has to say yes. After asking it says "Asked". Invite-only Houses are not listed. Full Houses are not listed.
- **Start your own**, 1,000 Coins, yellow, below the list.

**Starting one** (`house-start.jpg`): live banner at the top, name (3 to 16 letters), a banner from the ones you own, then Anyone / Ask first / Invite only. "Start it 1,000" is grey until the name is long enough. Too few Coins opens the usual "Not enough Coins" sheet. Names need the same word filter as player names.

## In a House (`screens/tabs/house.jpg`; only the chat, asking, giving and people parts still stand)

Places are in the table above. "10 / 30 people" is a small white tag on the banner's bottom right corner. In the bottom row, Ask is 58 x 50 and Say something is 282 x 50.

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

### What everyone is wearing (asked for by Divyesh, December 28, 1:29 PM; "these all look good", 2:33 PM)

See it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v34/index.html , House. Pictures: `screens/v34/house-people.png`, `house-person.png`. Code: `mface`, `bust`, `profile`, and `MATES` in `data.js`.

- Everywhere a housemate's face shows (chat, online row, people, war), use **their left guy as he is dressed now**, head and shoulders, with his hat and glasses.
- In the people list, their banner runs behind their name.
- Tapping a face opens the person: **both their guys standing in 3D**, dressed as in their Locker, over their banner with level and trophies. Then the buttons below. Tapping yourself shows the same, with "Change clothes". Close with the x or a tap outside, no Back button.
- **The left guy in the Locker is the one people see.** In a match, which side each guy stands on can be random (Divyesh's idea).
- **The server shares for each housemate**: left guy and right guy (which character, outfit, hat, glasses), banner, level, trophies, and online state. Update it when they leave the Locker. Never what they own or how much they have.
- Draw the small faces once per look and keep them. Don't run thirty live 3D views.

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
