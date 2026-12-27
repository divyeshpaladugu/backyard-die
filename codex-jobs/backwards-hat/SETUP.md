# For whoever starts the job on the Mac

Run this AFTER the bearded guy's job is finished, so his fixes carry over.

1. Copy this folder out of the repository, and reuse the bearded job's virtual environment.
2. Copy `guy.py` from the best bearded round over `chars/backwards-hat/guy.py`.
3. If the bearded job changed `tools/bake.py`, `tools/paint.py`, `tools/pack.py` or `tools/sdf.py`, carry those changes over by hand. Do not overwrite the files: the ones here also know `hi`, `flat_shoes`, `part2_bone` and `sleeve_x` from `views.json`. Do not replace `compare.py` or `poke.py`.
4. Run `python build.py backwards-hat`. It should finish without errors and look wrong. Save its `scores.json` as the starting score.
5. Start the helper on `JOB.md`.

Look at `faces.jpg` of the best round yourself. Do not merge this folder into main. Main is the live site.
