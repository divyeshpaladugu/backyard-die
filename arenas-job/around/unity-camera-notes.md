# Where the camera can go in the Unity game, and what each place shows there

Read on December 30, 2026 from the Unity project at commit `bcb6a34` (version 50), without changing it. Paths are from `Assets/BackyardDie/`. Feet: x is right, y is up, z is towards your own end. Heading 0 looks at the far end (the house side), 90 is right, 180 is behind you.

The camera numbers marked "measured" come from 200 simulated matches (1v1 and 2v2, 17.6 million frames) that run the game's own `ShoulderCamera`. In 67 of them the thumbstick was also pushed around at random, to reach the corners. Nothing here was checked in Unity itself or on a phone.

Pictures: `around-now.jpg` is every place in four directions. `real-frames.jpg` is five moments from those matches, in the Backyard and at the Frat House.

## Short answers

1. **Both players see the same thing.** Everyone's own end is drawn as the near one, and the place is never turned. So both face the house. Nobody plays from the house's side.
2. **The camera does turn all the way around, briefly.** After a die is touched or kicked, it can point in any direction. In usual play something behind you (past 90 degrees) was on screen for 0.19% of the time, but in 107 of 133 matches.
3. **Nothing stops the camera at scenery.** Only a fixed box does. It clears everything except one tree at the Frat House.
4. **The ground plane ends at 390 ft, and the camera draws to 400 ft.** `haze` was added on December 28 at 13:04. No place sets it.
5. **All shapes and textures are exactly what was handed over.** Only three `light.json` files are different.

## 1. Who sees which end

- `Game/Art.cs:10-18`: `Axes.Own` is 1 or -1. For the player on the far side, the players, die and cups are drawn turned around, "so your own end is always the near one".
- `Game/Game.cs:157` sets it when a match starts, from the side you were given.
- `Game/Art.cs:306` (`BuildPlace`) doesn't use `Axes.Own`, so the scenery and the sun stay put. The camera uses `Mine()`, which isn't turned either (`Game/Game.cs:338`).
- **1v1 online:** both face the far end of the place. A die that goes to the house side on one phone goes to the street side on the other.
- **2v2:** the same. Teammates share a side (`Core/Online/Online.cs:58`), so all four see their own end as the near one. Each camera follows its own player.
- **Practice and the lesson:** you are always side 0 (`Set(m)` with no side, `Game/Game.cs:89` and `94`). There is no mode for two people on one phone.
- **Which place:** practice uses the furthest one you've reached (`Game/Game.cs:75`). Online uses the place of whoever has climbed least (`Core/Online/Server.cs:152`).

## 2. The camera

### In a match: `Core/ShoulderCamera.cs`

One camera, over the shoulder of the player you control.

| State | Back from him | Height | Field of view | Sideways |
|---|---|---|---|---|
| Aiming (`Aim`) | 6.8 | 8.3 | 62 | 3.1 |
| Your side's other moments (`Mine`) | 8.5 | 8.5 | 64 | 3.1 |
| Defending (`Up`) | 7.2 | 7.8 | 64 | 1.5 |
| Die coming down or loose (`Drop`) | 4.7 | 7.2 | 62 | 1.5 |
| After a touch or kick (`Pass`) | 6.5 | 7.5 | 66 | 1.2 |
| Loose die past the edge (new in version 47, line 34) | up to +6 | up to +1.8 | up to +12 | same |

- **Limits (lines 9 and 49):** x from -12.5 to 12.5, z at most 18.5. There is no limit towards the far end.
- **Field of view** is top to bottom. On an iPhone (390 by 844 points) that is only 31 to 38 degrees across.
- **Turning:** while defending, it turns at most 18 degrees away from your player (21 with a loose die), so he stays in view (lines 56 to 60). After a kick that rule is off, and the camera moves behind him along the line from the kick (lines 41 to 48). That is what makes it look back.
- **Kicks** have no camera of their own. They use `Pass`.

Measured. "Usual" is the middle 99.8% of frames:

| | Usual | Ever |
|---|---|---|
| Eye x | -12.5 to 12.5 | -12.5 to 12.5 |
| Eye height | 7.2 to 9.0 | 7.2 to 9.8 |
| Eye z | 2.3 to 18.5 | -5.8 to 18.5 |
| Heading of the middle of the screen | -84 to 87 | all the way around |
| Top edge of the screen, above level | up to 37 degrees | up to 58 |

How often the edge of the screen passes each heading:

| Past | Usual play | Stick pushed at random |
|---|---|---|
| 45 degrees | 5.6% | 34% |
| 60 degrees | 0.8% | 16% |
| 90 degrees | 0.19% | 0.9% |
| 135 degrees | 0.08% | 0.04% |

After a touch or kick, 15% of frames in usual play pass 90 degrees and 7% pass 135. This camera state is 1.1% of playing time.

**So for the art:** the far end matters most, then both sides out to about 60 degrees. Behind you is seen for moments, usually while the view is turning and tilted down. What shows there is mostly the ground, the fence or hedge, and the first few feet above it.

### Where players can run

- `Core/Player.cs:18`: 9.5 ft to each side, 13 ft back. The front limit is 0.6 ft from the middle (`Core/Match.Person.cs:96`). While aiming: 4.6 ft to each side.
- A dive can carry him a little further. Measured: x 10.6, z 14.1.
- The die itself got as far as x 18 and z 20.

### Everything else that shows a place

| Where | Eye | Looks | Notes |
|---|---|---|---|
| Win screen, `Game/Podium.cs:12` | 5.6, 7.3, 14.6 | far end, 22 degrees left | Still, about 28 degrees across on an iPhone |
| Splash in the Locker and Shop, `Game/Booms/SplashShow.cs:62`, `93` | 0.85, 5.9, 9.3 | far end | Live, field of view 39 to 49 |
| Cups in the Locker, `SplashShow.cs:76` | 0, 8.3, 13.2 | far end, down | Live |
| Play page, climb and other menus | none | saved pictures | `Resources/Menu/play-*.jpg`, `place-*.jpg`, `climb-*.png`, `yard.jpg`. They don't change when a place changes |

- **Menus** hide the live match completely (`Game/Menus/Menus.cs:47`, `Game/Game.cs:31`).
- **Replays:** there are none. "Replay" in the code means the online catch-up.
- `YardShots` and `MenuShots` (`Game/Game.cs:290` and `297`) only make the saved pictures in test runs. After a place changes, its saved pictures need making again.

## 3. Can the camera go through scenery?

- Nothing checks for it. There are no colliders or ray tests against a place. The only colliders are for falling cups (`Game/CupFall.cs`).
- The only guard is the fixed box in `ShoulderCamera.cs:9`. New scenery has to stay outside it: **x -12.5 to 12.5, z -5.8 to 18.5, height 7 to 10, plus at least 1 ft.**
- Near clipping is 0.1 ft (`Game/Game.cs:70`). Scenery doesn't fade. Only your own players do (`Game/Game.cs:360-363`).

Measured against the shapes in the project:

| Place | Closest the eye gets | To |
|---|---|---|
| Backyard, Tailgate, Beach, Rooftop | about 1.4 ft | the string of lights and its posts |
| Frat House | 0.03 ft, so it can touch | leaves of the street tree in the back right corner, x 8.6 to 14.4, y 7.4 to 13, z 18 to 22.3 |

- The Frat House camera was within 1 ft of those leaves in about 0.1% of frames. It was facing away from them in every one I sampled, so it may never show. Moving that tree 2 ft back would settle it.
- Scenery between the camera and your own player: 1 frame in 30,000 sampled, a light post.

## 4. Ground, distance and haze

- Lawn: x -17.5 to 17.5, z -17.5 to 23.5 (`Game/Art.cs`, `BuildPlace`).
- Flat `beyond` plane: 0.12 ft lower, out to 390 ft. It fades to the `horizon` color between 60 and 260 ft, times `haze` (`Far` in the same file).
- Draw distance 400 ft. The sky ball follows no camera and has a radius of 180 ft, but it is drawn first and hides nothing.
- Shadows of moving things reach 45 ft (`Settings/Pipeline.asset:57`). No fog.
- **Since December 28:** the fade distances came at 12:40 (`bf34e5c`) and `haze` at 13:04 (`9485cbc`). Nothing after that. No `light.json` has `haze`, so all five use 1, the full fade.

## 5. Files in the project

I compared every file with the `best/` folder I handed over.

| Place | Added | Shapes and four textures | `light.json` |
|---|---|---|---|
| Backyard | Dec 28, 01:09 (`f236ddf`) | identical | written in the Unity project, none was handed over |
| Frat House | Dec 28, 01:31 (`093c350`) | identical | changed: `bounce` .25/.26/.10 to .32/.33/.18, `grass` added, `glow` .05 added |
| Tailgate | Dec 28, 06:13 (`92aa941`) | identical | identical |
| Beach | Dec 28, 13:11 (`9c9c117`) | identical | identical |
| Rooftop | Dec 28, 17:59 (`a254887`) | identical | changed: `sun` is exactly 1.25 times mine |

With the brighter Rooftop sun, a white surface facing up comes to about 90% red, 83% green and 77% blue. My limit was 88%. I don't know if that was on purpose.

## What each place shows today

From `around-now.jpg`:

| Place | Right | Behind you | Left |
|---|---|---|---|
| Backyard | The house, complete | **Bare fence and three trees. Empty** | Fence, bushes, and a **broken-looking tree**: a cut-off trunk with a few leaves above the fence |
| Frat House | Hedge, trees, an empty lot | Hedge, sidewalk, street, trees. **No houses across the street** | Hedge, trees, an empty lot |
| Tailgate | Full | Full | Full |
| Beach | Full | Full | Full |
| Rooftop | Full | Full | Full, a little plain near the wall |

So the Frat House has only one house. There are none on either side or across the street.

These were drawn with my own renderer from the files in the project, with the `beyond` plane included. Clouds, players and the bulbs' glow are missing.

## For testing places

`Game.TestPlace` (`Game/Game.cs:75`, used again at `164`) already overrides the place in practice and online. A place picker in a developer menu could set it, without touching anyone's trophies.
