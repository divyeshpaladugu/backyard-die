# Bearded character

Three-quarter head scores are listed in the order outline / detail / colour error. Other outline pairs are whole body / head. The three-quarter picture is held out of the paint process throughout. All comparisons use the supplied tools unchanged.

## 01 — Upper arm cut

Closed the arm perpendicular to the shoulder–elbow line at 45%. The large shoulder breakthroughs disappeared visually, but the flat cut left vertices close to the inside wall. Poke rates for ready, toss, run, grab and dive went from 0/87/65/77/98% to 60/35/65/93/10%. Worst depth fell from 6.92 to 5.76 cm. This version needs a different end shape.
Three went from .898 / .363 / 12.8 to .898 / .364 / 12.8. Outlines unchanged at front .953 / .959, side .947 / .930, back .947 / .949. The cheek, brim and beard are still the main visible differences.

## 02 — Facial planes, beard volume and rounded arm end

The nose and chin now follow the side silhouette much more closely. Added swept moustache lobes and five paired chin and jaw clumps, tucked in the ears and reduced the bulk behind them. The old normal-based paint now makes the cheek seam even more obvious and there is a tiny gap below the nose. Three slipped from .898 / .364 / 12.8 to .898 / .320 / 12.9. Front .954 / .963, side .952 / .948, back .947 / .954.
The rounded upper arm cleared ready, run and dive, with toss down to 5% and grab to 35%. The profile and shoulder gains are visible. Revisit the cheek and brow with smoother transitions.

## 03 — Projection and sleeve inspection

Closed the small gap, softened the socket and cheek transitions and switched the face to position-based projection. Three improved from .898 / .320 / 12.9 to .905 / .341 / 12.5. Front .954 / .963, side .952 / .949, back .947 / .954. The sharp doubled lines have softened, but there is still a pale patch, a dark nose in profile and a spot at the temple.
Tapering the cap brought toss to zero and left one grab failure in 60 (1.9 cm). Checked the highest raised elbow and two views into the cuff with the forearm clipped away for inspection. No open hole. The hat still ends too early in profile.

## 04 — Cap, collar and final shoulder taper

Moved the narrow buried tip to about 47% and kept full arm width near the cuff. Poke fell from one grab to zero across all 235 poses. No gap visible up the sleeve or with the arm overhead. When there is no failing pose the scorer writes no JPEG, so in clean rounds poke.jpg is the raised-arm and two cuff views from sleeve_check.py. The measured results are always the original poke.json.
Rounded the crown and widened and curved the brim, added a continuous cord, lowered the rear collar and sloped the shoulders. Three .905 / .341 / 12.5 → .916 / .319 / 12.6. Front .960 / .976, side .957 / .970, back .954 / .969. Better silhouette, but the skull peeks through the hat, the crown has a black patch and the collar paint doubles. An oversized texture lookup was corrected before scoring.

## 05 — Panel shape and full-body outlines

Three .916 / .319 / 12.6 → .941 / .325 / 12.2. Front .963 / .977, side .968 / .970, back .960 / .971. Zero poke. Adjusted the shoulder slope, inseam, insteps, sandal soles and calves. Corrected height after mesh reduction to exactly 922 with the sole at ground. The squarer front crown and wider brim help the three-quarter silhouette. The new rear panel curvature exposes strips of hair. The front collar looks cleaner but the profile has a paint break. The ear is also too bright.

## 06 — Crown lining, socket depth and ear placement

Three .941 / .325 / 12.2 → .954 / .358 / 11.2. Front .963 / .976, side .968 / .967, back .960 / .970. Zero poke. Hair no longer shows through the panels. The brow and cheeks are fuller, the ears sit farther forward and the camo hat reads better at an angle. All required outlines pass. The tip still looks square, the cheek highlight and pale band beneath the beard are distracting, and the side collar loses its seam near the front.

## 07 — Visor and jaw experiment, reverted

Three .954 / .358 / 11.2 → .950 / .343 / 11.7. Front .964 / .975, side .967 / .967, back .961 / .970. Zero poke. Tested a swept visor, a deeper collar, a revised cheek transition and a separate underside projection for the beard. The underside improved, but a light mark appeared under the visor, the temple got patchier and the collar looked less natural. Restored round 06 as the starting point for 08.

## 08 — Closed visor band and shaded chin

From restored 06, three .954 / .358 / 11.2 → .952 / .361 / 11.5. Front .964 / .975, side .968 / .969, back .961 / .970. All 235 poses clean, including the raised dive inspection. Added fabric behind the visor, softened the transition at the temple, shaded the curved jaw independently of the neck and adjusted the collar piping. The forehead no longer cuts across the visor. The chin reads as a fuller continuous shape from the side.

## First batch selection — 08

Chose 08 over 06 for the closed visor, cleaner cheek transition and darker beard underside. Round 06 had slightly better three-quarter outline and colour. The eight-round limit is reached.

| Check | Baseline | Best | Goal |
| --- | ---: | ---: | ---: |
| Three-quarter head outline | .898 | .952 | ≥ .950 |
| Three-quarter head detail | .363 | .361 | ≥ .550 |
| Three-quarter head colour error | 12.8 | 11.5 | ≤ 8 |
| Lowest required front, side or back outline | .930 | .961 | ≥ .960 |
| Poses with shoulder poke | 176 of 235 | 0 of 235 | 0 |

Verified 29,600 triangles and 22,361 vertices in the browser model, 29,598 triangles and 22,355 vertices in the GLB. Both are under budget. The two team variants use the same 2048² layout, with one texture per model. The part numbers remain 1–7 and the bone names match across exports. Height is 922 picture units, from row 32 to ground row 954.

**Still visible.** Three-quarter detail is about level with baseline and the colour error remains high. The cheek and temple shading is streaky, the beard clumps are softer than the picture, and the ear and hairline blend unevenly. The brim tip is still too square in profile and the side collar seam doubles near the back. The shoulder issue and outline goals passed, but the visual and remaining head-score goals did not.

# Second batch

## 09 — Separate ear shells

Three .952 / .361 / 11.5 → .952 / .361 / 11.9. Front .963 / .973, side .968 / .969, back .961 / .968. Zero poke. Both ears now have rounded tops and isolated skin samples from inside hand-traced side and front ear boundaries. They stay in part 1. The brown patches are gone. The ears are bright and sit too far forward in profile. The jagged front collar is the next distraction.

## 10 — First folded collar, rejected

Three .952 / .361 / 11.9 → .953 / .384 / 11.6. Front .963 / .972, side .969 / .969, back .961 / .967. One grab failed. Moved the ears back and traced a curved cloth mesh around the neck. The shirt covered most of the flaps. Reverted to 09 and reworked the collar placement and buried arm tip.

## 11 — Fitted collar and arm clearance

Three .953 / .384 / 11.6 → .951 / .394 / 11.4. Front .963 / .971, side .968 / .968, back .961 / .965. Moved the free edge clear of the shirt and used the side fabric strip for both folded flaps. Both points and the edge now show cleanly from the front. A high square corner of the inner stand still shows in profile. The arm now tapers to a buried tip near 49%. Zero poke and a closed cuff in the raised dive.

## 12 — Cheek and temple transition

Three .951 / .394 / 11.4 → .951 / .387 / 10.9. Front .963 / .970, side .968 / .968, back .960 / .965. Zero poke. Trimmed the square stand corner and added a thin shadow beneath each point. Changed the cheek to a six-unit blend with a row-by-row colour correction at the join. The streaks are reduced but the side inherits too much cool shadow. The dark profile and obscured lip remain.

## 13 — Profile projection, rejected

Three .951 / .387 / 10.9 → .950 / .339 / 11.8. Front .963 / .971, side .968 / .969, back .960 / .965. Zero poke. The side nose and lip became visible, but the projection also hit the cheeks and beard. Rejected this version and returned to 12. The next test limits each feature to its own surface.

## 14 — Bounded profile and curved brim

Three .951 / .387 / 10.9 from 12 → .944 / .378 / 11.2. Front .963 / .971, side .969 / .973, back .960 / .966. Zero poke. Limited the side projection to the individual features and removed the bright stripe across the face. The tip now has a rounded taper and the profile camouflage follows the curve. It comes up short in three-quarter view. The nose reads better, but the lip is still hidden by the moustache and the cheek is too orange.

## 15 — Larger swept locks

Three .944 / .378 / 11.2 → .947 / .372 / 11.5. Front .963 / .969, side .968 / .971, back .960 / .963. Zero poke. Recessed the beard core and lofted a centre lock and four pairs of curved clumps. The raised-arm check also shows the relief without the texture. The profile reads more clearly and the brim reaches farther around the temples. The outer locks make the jaw too broad and a small pale mark from the profile lip lands on each side of the beard.

## 16 — Jaw taper and final fit

Three .947 / .372 / 11.5 → .956 / .370 / 11.4. Front .963 / .972, side .968 / .970, back .961 / .967. Zero poke. Narrowed the outer beard locks and hair around the ears, adjusted the visor arc and collar width and excluded profile lip pixels from the jaw. The light streaks on the beard are gone and the rounded point reads clearly.

## Best round — 16

Copied round 16 to `best/`. The source and live outputs also match this round. Round 11 had higher three-quarter detail and round 12 had lower colour error. Round 16 has the best overall likeness by eye, especially the ear shapes, clean front collar, side nose, camo visor and rounded beard. The three-quarter picture was used only for evaluation. The scoring tools remain unchanged.

| Check | Round 08 | Round 16 | Target |
| --- | ---: | ---: | ---: |
| Three-quarter head outline | .952 | .956 | ≥ .950 |
| Three-quarter head detail | .361 | .370 | ≥ .550 |
| Three-quarter head colour error | 11.5 | 11.4 | ≤ 8 |
| Lowest required front, side or back outline | .961 | .961 | ≥ .960 |
| Poses with shoulder poke | 0 of 235 | 0 of 235 | 0 |

Both exports have 29,916 triangles and 22,715 vertices. Confirmed the seven part numbers, unchanged bone names and rest transforms, one 2048² atlas per team variant and height 922 with soles on the ground. Only shirt part 3 receives the team recolour. The raised-arm and cuff views show no hole.

**Remaining differences.** The three-quarter cheek still has a cool patch and a pale transition at the brow. The ear is brighter than in the angled picture, the profile lip line is short and the collar seam looks uneven in profile. The visor tip is a little sharper than the reference. The colour and detail goals remain unmet after eight additional rounds.

## After round 16: new painting method

Added tools/even.py and tools/angle.py. The three-quarter picture is now used for painting, so its score is no longer a held-out test. See best/faces.jpg and best/angles.jpg.
