# Render the yard from the game's cameras and put the main view beside the picture: python compare.py OUTDIR
import os, subprocess, sys
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True)
subprocess.check_call([sys.executable, os.path.join(here, 'blender/look.py'), out, 'picture', 'aim2', 'def', 'kick_left', 'kick_right', 'dog', 'house', *sys.argv[2:]])
a = Image.open(os.path.join(here, 'reference/picture.jpg')).convert('RGB').resize((756, 1344)); b = Image.open(f'{out}/picture.png').convert('RGB')
s = Image.new('RGB', (1532, 1344), 'white'); s.paste(a, (0, 0)); s.paste(b, (776, 0)); s.save(f'{out}/compare.jpg', quality=90)
v = [Image.open(f'{out}/{k}.png').convert('RGB') for k in ('aim2', 'def', 'kick_left', 'kick_right')]
s = Image.new('RGB', (4*400, 844), 'white'); [s.paste(i, (n*400, 0)) for n, i in enumerate(v)]; s.save(f'{out}/around.jpg', quality=90)
