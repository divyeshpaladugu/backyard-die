# Putting the splash preview in the menu mock-up

It replaces the films `it/bo-<id>.webp` in the Shop's try-on page and in the Locker. The die flies in and drops in the cup, the splash and its sound start on that frame, and the two guys breathe while they wait and react.

1. Copy these from the branch `claude/project-thread-uzfejz`, keeping the folders: `splash-preview/`, `cup-explosions/fx.js`, `cup-explosions/yard/`, `cup-explosions/sounds/`, `sounds/hits.wav`.
2. After three.js r128, load `yard.js`, `fx.js` and `preview.js`, in that order. `window.YARD` is the path to the folder that holds `yard/`, set before `yard.js`.
```
<script>window.YARD='cup-explosions/'</script>
<script src="splash-preview/yard.js"></script><script src="cup-explosions/fx.js"></script><script src="splash-preview/preview.js"></script>
```
3. Give it a box that has a size. It fills the box and follows its size.
```
const p = SplashPreview(box, { base:'splash-preview/', fx:'cup-explosions/',
  hits:{ url:'sounds/hits.wav', at:1.54, len:.75, vol:.7 },
  crew:{ a:{guy:'bearded', look:'flannel'}, b:{guy:'backwards-hat', look:'rugby'} } });
await p.ready; p.play('twister');     // call play from the tap itself, or iPhones keep the sound off
```
- `play(id)` plays once and goes back to the guys waiting. Never call it on a timer: Divyesh does not want it going over and over in the Locker. Calling it again starts over.
- `p.sound = false` mutes it. Tie it to the Sound effects switch.
- Make one and move its box between the Shop and the Locker. Call `p.destroy()` if the page will not be used again. It stops drawing while its box is hidden.
- To show the player's own two guys, change `crew`. `guys/` has only the two above. The other models and outfits have the same format as in the match page's `chars/`: put `<guy>.bin` and `<guy>-<look>.jpg` there. Only these two were looked at in the poses, so check a new guy in Cannonball and Dice Storm, where the arms cover the face.
- `thumbs/<id>.jpg` are new pictures for the rows (240 wide).
- The guys' reactions belong to this preview only.
