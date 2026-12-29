# Play page backgrounds for Unity

**The table and floor colors changed (December 28, 2026, 9 PM New York).** Use the sharp table, the live cups and the floor colors at the top of `PLAY-PAGE.md`. The places and the lights here still stand.

Divyesh asked on December 28, 2026 for blurred places behind the guys, and then: the die table must match each place's light, in the main game too. The coordinator took that as wanting these backgrounds in the game. The exact look hasn't had its own yes yet, so keep it easy to swap. It replaces the tilted photo in `PLAY-PAGE.md`; the buttons and text there stay.

- See it: https://raw.githack.com/divyeshpaladugu/backyard-die/claude/project-thread-q1j6gd/menus-v24/index.html (Options, Place)
- All five: `screens/places/`

## The rule

The place, the table and the guys always change together, from one record per place. Never show one place's table or light with another place's picture. If the picture is still loading, wait and change all three in the same frame.

## Layers, back to front

1. **Place**: `backgrounds/play/play-PLACE.jpg`, already blurred. Fill the screen, keep its shape, line it up 30% down. Don't blur it again.
2. **The two guys**, live 3D, with the lights below.
3. **Table**: `backgrounds/play/table-PLACE.png`, 780 x 748, clear at the top. Full screen width, keep its shape. Its far edge is 136 pixels down the picture; put that edge right in front of the guys, at 526 on a 390 x 844 screen. It includes the cups, the shade on the guys' legs, and the shadows.
4. **Below the table picture**: fill with the floor color.
5. The words and buttons.

PLACE is `backyard`, `frat-house`, `tailgate`, `beach` or `rooftop`.

## Light for each place

| Place | What lights it | Floor color |
|---|---|---|
| Backyard | Low golden sun from behind on the right, shadows fall to the left | #314C8B |
| Frat House | Warm porch light from behind in the middle, cool dusk in front | #23296C |
| Tailgate | Two banks of stadium lights high behind, warm sunset in front | #374482 |
| Beach | Low orange sun from behind on the right, pink sky, shadows fall to the left | #3B4278 |
| Rooftop | Warm bulbs behind on both sides, pink city glow, cool night in front | #2E3282 |

Lights on the guys. Colors are hex, then strength, then where the light sits. The guys face +z, +x is screen right, +y is up. **Unity's z points the other way, so flip the sign of z if your guys face -z.**

| Place | Sky / ground, strength | Front light | Back light 1 | Back light 2 |
|---|---|---|---|---|
| Backyard | FFEFD0 / 7F9A48, .74 | FFE2B0, .62 (4, 6, 7) | FFC25A, 1.7 (7, 6, -4) | FFE0A0, .45 (-6, 4, -6) |
| Frat House | 9FB0FF / 3F4AA8, .69 | C6D0FF, .60 (-5, 7, 7) | FF9A48, 1.4 (5, 3, -6) | FF9A48, 1.4 (-5, 3, -6) |
| Tailgate | CDB4E6 / 70506A, .72 | FFC9A0, .72 (-5, 6, 7) | FFEEDA, 1.3 (4, 8, -5) | FFEEDA, 1.3 (-4, 8, -5) |
| Beach | FFD0CC / E0A080, .84 | FFD2BC, .55 (3, 5, 8) | FFB070, 1.9 (5, 4, -5) | FF96A0, .8 (-6, 4, -6) |
| Rooftop | 8094F0 / 38407E, .67 | C0C8FF, .52 (-4, 7, 7) | FFB45E, 1.2 (6, 3, -5) | FF7CB8, 1.3 (-6, 4, -5) |

- All are directional lights plus a sky and ground fill. The strengths are from the browser, so treat them as a ratio: set the front light first, then keep the others in proportion. Compare with `screens/places/`.
- Use these lights only on the Play page. The Locker, Shop and friends pages keep their own.
- The guys' shadows are already in the table picture. Turn off real ones here, or they'll show twice.

## Making a new place

`menus-panel/bg/lit/scene.py` on the branch builds the places and tables in Blender. `python3 scene.py table-PLACE out.png .5 32` hangs the place's own picture behind the table, so the paint picks up its colors, and puts the sun or bulbs where that place has them. `mk.py` makes the final picture and prints the floor color. Add one line to `LIT` for a new place.

## Checked

In a browser at 390 x 844 and 360 x 640, not on a real phone. White words on the tables measure above 5 to 1. The small yellow line is 4.1 to 1 at its brightest spot.
