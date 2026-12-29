# Edited match music for the Unity game
Approved by Divyesh, Dec 29, 2026 (6:08 PM New York), after hearing 2-match-edited.mp3. Replaces "the point track all match".

1. Replace `Resources/Sounds/match.mp3` with the `match.mp3` here. Keep point.mp3 and menu.mp3 as they are.
2. `Sounds.cs` loops: `["match"] = (38.0984f, 129.5344f, .3f)`, `["point"] = (14.4999f, 37.3649f, .36f)`, `["menu"]` volume .8 to .65.
3. Matches of every kind (bots, online, the lesson) start with `Sound.Tune("match")` instead of `Tune("point")`.
4. Once either side is 3 points or less from the goal, switch to "point" for the rest of the match. Check it at the start of a turn, as commit b5d2da5's version did (`EventKind.Turn && Max(score) >= Goal - 3`). A match resumed or joined at that score goes straight to "point".
5. That switch must land on the beat and start at full level, not fade up from 0: wait until match.mp3's time is on a bar line (every 1.90492 s from the start of the file), then play point.mp3 from 30.484 s (the start of a horn section). It loops as usual after that. Crossfade about 0.09 s.
6. Menu into match and match into menu: fade the old track out over about 0.6 s instead of cutting it off.
7. Leave the announcer's ducking and the Music switch alone; both must still work across the switch.

Check: a full simulated match with the sound recorded to a file, not played out loud on the Mac. No gap or click at the loop (129.5 s) or at the switch; the horns come in once and stay in; the win screen goes back to the menu track. Needs a real phone: whether die taps are easy to hear, and whether the bass and drums parts sound thin on phone speakers.
