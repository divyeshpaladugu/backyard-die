# Backwards hat

Scores list front, three-quarter, side and back in that order. Each row compares the round with the preceding build. All pose runs include 15 ready, 60 toss, 60 run, 60 grab and 40 dive poses. The supplied checker writes poke.jpg only when a pose fails. Zero-failure archives include poke.json without a failure image.

## Round 01

Overlaid starting model and reference alpha runs at matching scanlines, then rebuilt the body, fingers, sneaker and sock profiles, joints, weights, head and clothes. Added a backwards shell and strap, curved lenses, frame, and orange cord, and separated paint regions for white trim, ears and socks.

- Head outlines went from .889 / .825 / .793 / .892 to .980 / .933 / .928 / .965.
- Body outlines went from .716 / .717 / .732 / .713 to .958 / .919 / .951 / .947. Poke stayed at 0% for every move.
- The face reads well from the front. The brim floats above the hair, the cheeks show streaks, and red cloth clips the collar. The upper arm taper cuts through the palms. Shoes look too low at the tongue.

## Round 02

Limited the arm taper to the humerus, reshaped the palms, raised the sneaker uppers, widened the shirt opening, and reattached the bill with a dark underside. Refined the mouth profile, ear height and crown, and sampled a finer grid around the measured three-quarter camera.

- Head outlines went from .980 / .933 / .928 / .965 to .978 / .947 / .963 / .967.
- Body outlines went from .958 / .919 / .951 / .947 to .964 / .933 / .967 / .959. Poke stayed at 0% for every move.
- The hand gap is gone and the collar is visible. A streak remains on each cheek under the glasses, a white patch interrupts the back of the shirt, and the brim looks thick at the edge.

## Round 03

Reshaped the crown and cheeks, tightened the orange cord, adjusted forearm and shoe widths, and narrowed the projection overlap under the glasses.

- Head outlines went from .978 / .947 / .963 / .967 to .975 / .958 / .963 / .966.
- Body outlines went from .964 / .933 / .967 / .959 to .962 / .933 / .967 / .962. Grab went from zero to 1 of 60 poses (4.15 cm), all others stayed at zero.
- Rejected the arm and sleeve changes and the patchier cheek paint. The angular brim needs smoothing. The white mark on the back is smaller but still there. Traced it to two surfaces sharing a UV location.

## Round 04

Restored the round 02 arm and shirt fit and kept the narrower crown, revised shoe profile and tighter cord. Repacked the UV islands with a lower projection angle. Adjusted how the shorts follow the thighs, then softened the transition from the front to the angled cheek paint.

- Head outlines went from .975 / .958 / .963 / .966 to .974 / .959 / .966 / .965.
- Body outlines went from .962 / .933 / .967 / .962 to .963 / .935 / .965 / .961. Grab returned to zero and all other moves stayed at zero.
- First build to pass all thresholds. The back is clean and the face is smoother. There are still thin streaks below the lenses, a few texture specks, a sharp turn in the cord near the neck and weak lip definition in profile.

## Round 05

Smoothed the cheek volume under the glasses and moved the bridge toward the nose. Refined the mouth profile within the skull, narrowed the collar opening and sampled the small placket button directly. Tested a wider UV margin.

- Head outlines went from .974 / .959 / .966 / .965 to .977 / .951 / .967 / .967.
- Body outlines went from .963 / .935 / .965 / .961 to .964 / .934 / .966 / .962. All moves stayed at zero poke.
- The cheek streak is gone and the lips read better in profile. The wider UV margin left small pale flecks on the chin and a red fleck on the white cap. Reverting that bake change.

## Round 06

Restored the closer island spacing and extended triangle coverage by about one texture pixel at UV boundaries. Narrow triangles now retain their own reference paint. Smoothed the path of the cord behind the ears and adjusted the boundary of the dark underside of the bill.

- Head outlines went from .977 / .951 / .967 / .967 to .974 / .955 / .966 / .965.
- Body outlines went from .964 / .934 / .966 / .962 to .963 / .935 / .965 / .961. All five moves stayed at 0% poke.
- The flecks on the chin and crown are gone. Front, profile and angled close-ups show a continuous cheek surface and a clean transition from the temples to the orange cord. The three-quarter body is still the weakest silhouette.

## Best round 06

[Unity model](best/model.glb) · [Browser mesh](best/model.bin) · [Red](best/model-red.jpg) · [Blue](best/model-blue.jpg) · [Faces](best/faces.jpg) · [Six additional angles](best/angles.jpg) · [Full comparison](best/compare.jpg)

| View | Head outline | Body outline |
| --- | ---: | ---: |
| Front | 0.974 | 0.963 |
| Three-quarter | 0.955 | 0.935 |
| Side | 0.966 | 0.965 |
| Back | 0.965 | 0.961 |

Round 06 passes all requested outline thresholds and all 235 poses. I chose it for the clean face, cap and shirt across the six additional angles. Both exports have 29,904 triangles, 27,913 vertices and 18 bones. Each team uses one 2048 × 2048 texture. The GLB embeds the red version. Height is 922 units, with sole contact on row 954. The color swap is confined to the shirt and leaves the collar and cuffs white.

The files in best/ match the active build. The character sources are guy.py, accessories.py, masks.py and views.json. The changed tools are angle.py, bake.py, even.py, pack.py and paint.py.

The glasses have less rim detail than the reference, the lip contour is softer in profile, and the brim looks thinner from the side. The symmetric stance cannot reproduce the offset of the two sneakers in the side and three-quarter pictures.

## After round 06

Rebuilt with: no angled paint on the shorts, front paint beside the nose, plain cloth under the arm (the white cuff smeared there in a throw), and a slightly shorter hidden arm. best/ holds this version.
