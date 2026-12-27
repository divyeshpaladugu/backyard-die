# Blond character

Outline order throughout is front, three-quarter, side, back. Each round contains the full score and pose JSON. The supplied sleeve test writes no JPEG when all poses pass. In that case fitcheck.py uses its renderer for the pose with the closest thigh and hem vertices. The green glasses and olive shorts in that diagnostic are part colours.

## 01
Replaced the old proportions, face, hair, clothing, accessories, shoes and rig. Split blond hair from skin and sampled the cord, yellow frame and lenses separately.
Head 0.918 / 0.796 / 0.825 / 0.920 → 0.963 / 0.915 / 0.979 / 0.957. Body 0.631 / 0.626 / 0.659 / 0.631 → 0.952 / 0.899 / 0.957 / 0.936. Sleeve poke remained zero.
The arm cap clips the wrists. The three-quarter face is too broad, with exaggerated cheek planes and a dark jaw patch. The shoe soles are streaked and the glasses sit too far forward.

## 02
Limited the arm cap to the upper arm, tapered the face diagonally, softened the cheekbones and narrowed the shoes. Moved the glasses closer and rigidly weighted the chest panel beneath them.
Head 0.963 / 0.915 / 0.979 / 0.957 → 0.971 / 0.974 / 0.980 / 0.963. Body 0.952 / 0.899 / 0.957 / 0.936 → 0.967 / 0.918 / 0.965 / 0.950. Sleeve poke 0% → 0%.
All four heads pass. A light seam follows the jaw, the shirt sides have horizontal streaks, and the rear shoe outline is too wide. The wrist gaps are gone.

## 03
Corrected the picture centres, shaped the hands, opened the shorts hems, adjusted the jaw projection and replaced the streaked side projection on the shirt.
Head 0.971 / 0.974 / 0.980 / 0.963 → 0.972 / 0.975 / 0.979 / 0.964. Body 0.967 / 0.918 / 0.965 / 0.950 → 0.965 / 0.919 / 0.970 / 0.956. Sleeve poke 0% → 0%.
Added mesh intersection checks. The thigh caps still meet the upper waistband in two left and eight right poses. The shoe stripe fades at the heel, and bright cheek patches and small red marks under the hair are visible.

## 04
Reprofiled the heel and tongue, projected the pale front sole strip around the shoe, changed the arm and calf contours and tapered the buried thigh ends.
Head 0.972 / 0.975 / 0.979 / 0.964 → 0.970 / 0.975 / 0.980 / 0.965. Body 0.965 / 0.919 / 0.970 / 0.956 → 0.965 / 0.919 / 0.968 / 0.961. Sleeve poke 0% → 0%.
Outlines pass. The new cheek and nape projections look worse, so restore round 03 for the face. Four deep dives still have internal waistband contact on the right. A separate connectivity check found a small gap between the lenses and rims.

## 05
Restored the earlier face projection and used the back hair for the lower tips. Tilted the lenses into the frames. Reshaped the buried waistband and shortened the internal thigh caps.
Head 0.970 / 0.975 / 0.980 / 0.965 → 0.971 / 0.975 / 0.980 / 0.966. Body 0.965 / 0.919 / 0.968 / 0.961 → 0.965 / 0.919 / 0.968 / 0.961. Sleeve poke 0% → 0%.
All 235 poses clear both thighs and the frames. Both lenses now meet their rims. The red tips are gone, but the cheeks are still patchy. Two tiny interior surfaces near the nape collapse to double triangles and account for an export count difference.

## 06
Removed isolated surfaces inside the head before decimation, softened the angled cheek projection and improved lace coverage. Both exports now have 22,329 vertices and 29,416 triangles.
Head 0.971 / 0.975 / 0.980 / 0.966 → 0.970 / 0.974 / 0.979 / 0.966. Body 0.965 / 0.919 / 0.968 / 0.961 → 0.965 / 0.919 / 0.967 / 0.961. Sleeve poke 0% → 0%. Thigh and frame checks remained clear.
The hot cheek highlights are reduced. There is still a pale vertical strip beside each brow and the eyebrow ends blur in the angled views.

## 07
Changed the overlap of the front and angled photos at the temples and protected the sideburn from ear paint.
Head remained 0.970 / 0.974 / 0.979 / 0.966. Body remained 0.965 / 0.919 / 0.967 / 0.961. Sleeve poke 0% → 0%, with both additional checks still clear.
The upper forehead looks smoother and front head detail rose from 0.740 to 0.785, but the outer brow now has a distinct diagonal mark. Reverted to round 06 before carrying over the improved hairline.

## 08
Combined round 06's ear and brow projection with a wider, continuous temple transition from the registered three-quarter view.
Head remained 0.970 / 0.974 / 0.979 / 0.966. Body remained 0.965 / 0.919 / 0.967 / 0.961. Sleeve poke 0% → 0%. The diagonal brow mark is gone, with the smoother hairline intact. Side head detail recovered from 0.715 to 0.754.

## Best round 08

The face stays consistent across the six extra angles. All required outlines pass. All 235 poses passed the sleeve test and the separate thigh-to-shorts and frame-to-polo intersection checks. The nearest frame and chest vertices stayed 3.51 picture units apart. The diagnostic shows run pose 122, the closest thigh-to-hem sample.

Both exports have 29,416 triangles, 22,329 vertices, 18 matching bones and one 2048 × 2048 texture per team. The crown is at row 32 and the soles reach row 954. The browser team flag is confined to the polo. The export checks read the files directly. No in-game test was performed.

The best/ folder contains the exports, comparisons, scores and source snapshots. Rebuild with `.venv/bin/python build.py blond` from the job folder. Run `.venv/bin/python fitcheck.py` for the supplemental pose checks and `.venv/bin/python verify.py` for export checks.

The three-quarter body differs most at the hands and feet. The side jaw still shows a faint paint transition, the nape curls are sharper than the reference, and the shoe laces are painted on.

## After round 08

Rebuilt with: thicker cloth at the shoulders (the thin shell had torn into slits), a longer cord, hair painted from hair only, the angled picture used on the head only, a side view of the nose, and plain cloth on the shoulder tops, under the arms and on the sides of the shorts. best/ holds this version.
