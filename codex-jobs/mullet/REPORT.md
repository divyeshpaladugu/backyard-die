# Mullet build

View order throughout is front, three-quarter, side, back. Each round contains the two game exports, both team textures, the three comparison sheets, score files and the Python and view settings needed to reproduce it. The supplied poke test writes a picture only for a nonzero penetration. Clean rounds have the JSON results only.

## Starting model

Head outlines 0.876 / 0.837 / 0.835 / 0.876. Body outlines 0.785 / 0.757 / 0.835 / 0.782. All five moves had 0% poke.

I overlaid the starting render and reference alpha masks on the same pixel grid and compared runs across the front and side. At row 450 the hand-side edge of the arm was 260 pixels from centre instead of 210. At row 480 the shirt front was 137 pixels forward instead of 98. The side chin extended to row 264 against 236 in the photo. The wrist sits at row 531, knee at 738 and ankle at 874.

## Round 01
Rebuilt the profile, jaw, ears, open visor, mullet, polo and cargo shorts. Moved joints and weights together, kept the buried arm ends and sampled navy soles and straps. Split the curl and skin masks and aligned the shirt projections.

Head 0.876 / 0.837 / 0.835 / 0.876 → 0.962 / 0.889 / 0.946 / 0.952.

Body 0.785 / 0.757 / 0.835 / 0.782 → 0.961 / 0.896 / 0.967 / 0.950.

Poke 0% across all moves → 0% across all moves.

The face is recognisable again. Gaps at the brim, a bright streak on each cheek, stretched hair by the neck and a pinched wrist remain. The three-quarter head is too wide below the ears. Side head and rear body also need work.

## Round 02
Joined the brim to the band, added forelocks, tapered the rear volume, changed the cheeks, throat, shoulders, hands and hems. Sampled the three-quarter camera more finely around the measured full-body fit.

Head 0.962 / 0.889 / 0.946 / 0.952 → 0.955 / 0.934 / 0.965 / 0.960.

Body 0.961 / 0.896 / 0.967 / 0.950 → 0.966 / 0.924 / 0.972 / 0.962.

Poke 0% across all moves → 0% across all moves.

All required body views pass. The angled head still projects too far at the far cheek, the hair texture stretches and the cheek highlight persists. The curved sole lost half a unit at the ground after simplification.

## Round 03
Smoothed the cheek planes and added overlapping curl tips at the ears, neckline and sides. Reshaped the brim, shoulder slope and ground contact. Limited the angled projection at the cuffs.

Head 0.955 / 0.934 / 0.965 / 0.960 → 0.967 / 0.944 / 0.963 / 0.958.

Body 0.966 / 0.924 / 0.972 / 0.962 → 0.967 / 0.924 / 0.973 / 0.960.

Poke 0% across all moves → 0% across all moves.

The pale cheek marks and sleeve stains have cleared. The three-quarter outline remains 0.006 short. Hair is softer than the reference at the sides and the lower edge of the brim looks flat.

## Round 04
Narrowed the angled visor and cheek profile, turned the lower curls toward the jaw, restored the rear shoulder volume and gave the head higher UV density. Projected the visible underside of the visor separately.

Head 0.967 / 0.944 / 0.963 / 0.958 → 0.965 / 0.955 / 0.963 / 0.959.

Body 0.967 / 0.924 / 0.973 / 0.960 → 0.966 / 0.928 / 0.971 / 0.963.

Poke 0% across all moves → 0% across all moves.

All outline and pose targets now pass. The visor underside has a small pale patch, the outer sleeves have a jog at the shoulder seam, and the inner arms and lower legs show abrupt transitions.

## Round 05
Tried a narrower ear crop and extra crown locks, adjusted the sleeve samples and wrapped the front and rear texture onto the hidden sides of the legs and arms. Limited the team colour conversion to shirt pixels.

Head 0.965 / 0.955 / 0.963 / 0.959 → 0.965 / 0.954 / 0.963 / 0.958.

Body 0.966 / 0.928 / 0.971 / 0.963 → 0.966 / 0.927 / 0.968 / 0.962.

Poke 0% across all moves → 0% across all moves.

The limb seams and the light patch under the brim improved. The ear crop made horizontal bands and a curl cut into the visor. Rejected this round and restored round 04.

## Round 06
Started from round 04. Kept the face, ears and locks, smoothed the inner limbs, changed the underside and used the same stripe coordinates across the chest and sleeves. Reduced the height of the flip-flop straps.

Head 0.965 / 0.954 / 0.963 / 0.958 → 0.965 / 0.955 / 0.963 / 0.959.

Body 0.966 / 0.927 / 0.968 / 0.962 → 0.966 / 0.928 / 0.969 / 0.962.

Poke 0% across all moves → 0% across all moves.

The ears and cuffs are clear and the stripes continue across both sides. The top stripe bends too sharply at the rear shoulder and the nose is dark in profile.

## Round 07
Smoothed the way the upper stripes follow the shoulders, included profile paint on the nose wings, used the front ear pixels and kept the hand out of the pocket projection.

Head 0.965 / 0.955 / 0.963 / 0.959 → 0.965 / 0.955 / 0.963 / 0.959.

Body 0.966 / 0.928 / 0.969 / 0.962 → 0.966 / 0.928 / 0.969 / 0.962.

Poke 0% across all moves → 0% across all moves.

The shoulder bands and nose read better. The two ear views leave a faint line on the lobe and there is a tiny fleck on the back of the sleeve.

## Round 08
Favoured the side photo on the lower ear, eased the nose blend and gave triangle interiors priority over overlapping texture margins during baking.

Head 0.965 / 0.955 / 0.963 / 0.959 → 0.965 / 0.955 / 0.963 / 0.959.

Body 0.966 / 0.928 / 0.969 / 0.962 → 0.966 / 0.928 / 0.969 / 0.962.

Poke 0% across all moves → 0% across all moves.

The ear line is reduced, face and hair stay distinct at the six extra angles and the stripes wrap across the shoulders. The upper flyaways are still chunky, the eye looks small in profile and the back sleeve has a small light mark.

## Best round 08

[Unity model](best/model.glb) · [Browser model](best/model.bin) · [Faces](best/faces.jpg) · [Extra angles](best/angles.jpg) · [Full comparison](best/compare.jpg)

I chose round 08 for the likeness from both sides, the continuous shirt stripes and the cleaner ear blend. All four head outlines and the three required body outlines pass. The sleeve test found 0% poke across the 235 ready, toss, run, grab and dive poses.

| Export | Triangles | Vertices | Bones |
| --- | ---: | ---: | ---: |
| Unity GLB | 29,711 | 25,086 | 18 |
| Browser BIN | 29,734 | 25,155 | 18 |

The mesh spans 922 picture units with both soles reaching row 954. The GLB embeds one 2048 × 2048 texture. The browser uses one of the two team textures at that resolution. Only the shirt is recoloured before JPEG compression. The selected source files and output files match the copies in `best/` byte for byte.

The close-up still shows thicker flyaway curls and a narrower profile eye than the picture. There is a small light mark on the rear sleeve. The three-quarter body differs most in the hand placement and stance, especially the feet.

## After round 08: white trim

tools/even.py now treats white trim as its own material, so the stripes are white, not pink. best/ was rebuilt with it.
