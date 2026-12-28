# Cup explosions (preview)

What happens when a die sinks in a cup. Looks only.

- `fx.js`: the eight explosions. Each is worked out from the time since the sink and one seed, so two phones show the same thing.
- `stage.html`, `stage.css`: the preview's buttons.
- `sounds/`: one recording per explosion, cut to its timing, so it starts on the frame the die goes in.
- `build.py`: makes `index.html` and `yard.js` from the browser game. Edit the files above, then run it.

Limits every explosion keeps: over in 2.65 seconds, nothing left behind, no camera change, at most 13 draw calls and about 45,000 triangles.
