# For whoever starts the job on the Mac (needs network, once)

Copy this folder out of the repository first, so the helper cannot touch the game. Then, inside the copy:

    python3.13 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
    python build.py bearded

`bpy` 5.3.1 needs Python 3.13 and an Apple silicon Mac (macOS 13 or later). The build was run on Linux with the network off, never on a Mac.
Before starting the helper, check that the printed scores are close to `baseline/scores.json` and `baseline/poke.json`. Start it with the virtual environment active, on `JOB.md`.
Look at `faces.jpg` of the best round yourself. A better score with a worse face is not better.

Do not merge this folder into main. Main is the live site.
