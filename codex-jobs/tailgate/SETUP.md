# For whoever starts the job on the Mac

Copy this folder out of the repository first, so the helper cannot touch the game. In the copy:

    python3.13 -m venv .venv && . .venv/bin/activate && pip install bpy numpy pillow
    cd blender && python look.py --build && cd .. && python compare.py check

The first build should show the finished Frat House on the right side of `check/compare.jpg`, like `baseline/compare.jpg`. Then start the helper on JOB.md with the environment active.

Never merge this folder into main: main is the live site.
