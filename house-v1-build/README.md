House page, second take (mock-up only, nothing in the Unity game yet).
- house-v1/: the page. Its code is the block "The House, second take" in app.js, plus house.css and flagbox.js.
- house.py: the yard sign and hanging cloth in Blender (`python house.py yard-sign|yard-signy|yard-flagr|yard-flagt 117 64`, needs pip bpy). flags.py: cuts the emblem sheet and makes the layers.
- A flag is four picks: pattern, first color, second color, picture. The page paints it flat, then bends it over the cloth's points and lays the cloth's folds on top, so one cloth picture works for every flag.
- t1.js: taps through everything at 390 x 844 and 360 x 640. Paths assume /tmp/h.
