# Today's picks and three spare stickers a day

**Build this. Approved by Divyesh December 29, 2026, 1:37 AM New York ("Yeah, let's add it in"), about menus-v58.** That covers Today's picks, three spare stickers a day, and one of the three always being one they bring.

- See it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v58/index.html#shop (yellow buttons at the bottom are only for the mock-up)
- Code: `picks`, `spare3`, `picksIn`, `cost` in `menus-v58/app.js`; `EASY`, `LARGE` in `data.js`; "today's picks" in `style.css`. Screens: `screens/v58/`.

## Today's picks

- First thing in the Shop, then the season pass, then spare stickers. It replaces the Tie-dye photo card; Tie-dye joins Clothes on days it isn't a pick.
- Two Diamond Dice items at 20% off: one big (300 or more) on the left, one easy (100 or 200) on the right. Prices 80, 160, 240, 400, 800.
- Skip what the player owns. Go through each list before anything repeats, so all 18 come round in ten days and nothing shows two days running. If one list is empty, take both from the other.
- Bought picks stay, faded, with "Yours", until midnight. No replacement the same day.
- A pick isn't shown again lower down. Everything else stays for sale at full price.
- One item left: it, plus 2,000 Coins for 80 instead of 100, once a day. Nothing left: only the Coins, full width.
- The buy page shows the same crossed-out price. Never charge more than the button says: if midnight passes on that page, honor the sale price or refresh first.
- The crossed-out price must be what it really costs on other days.
- Emotes are 200 now (Sprinkler, Lawnmower).

## Three spare stickers a day

- Three of the player's own unlocked stickers, same midnight. First is always one they bring to matches, the other two random. Never a maxed one, and not yesterday's while there are others.
- Still 20 Coins each, 10 a day in total.
- Fewer than three left to level: show those. None left: the section goes away.
- The three stay put all day, even if they change what they bring. One that gets maxed drops out.
- On a sticker that isn't in today's Shop, "Get spares" is replaced by "Not in the Shop today. Play matches or ask your House."

## The clock

- The server picks everything, saves it per player and sends the seconds left. The phone only counts down, so changing its time does nothing.
- Midnight is the player's own. Save their time zone on the server and let it change at most once a week, so nobody can hop zones for extra picks.
- The 10 a day limit starts over at the same moment.
- Text: "17h 28m", then "42m", then "under a minute". At zero the Shop refreshes by itself.

## Does it slow leveling down?

No, going by `menus/build/sim/spares.py` (1,500 made-up players each, 5 matches a day). Days to max the three they bring: pays 23 before, 24 with this; free 31 and 31; half on looks 62 and 62. Coins run out before the limit matters. With three fully random ones, 28% of days would have nothing for the stickers they use. The script is newly written and simpler than the one behind the older 25, 35 and 48 days, so compare only within it.
