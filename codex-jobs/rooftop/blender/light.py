"""Write the game lighting beside the completed packed textures."""
from pathlib import Path
import json
import shutil
import sys
import numpy as np
from packed import linear, srgb, load

# Camera branch of the Blender world in look.py. Interpolate linear RGB.
from palette import RAMP,CLOUDS
def sky_sample(height):
    positions = [t for t,c in RAMP]
    rgb = linear(np.array([list(bytes.fromhex(c)) for t,c in RAMP])/255.)
    sample = [np.interp(height, positions, column) for column in rgb.T]
    return '#'+bytes(srgb(np.array(sample))).hex().upper()

def beyond():
    # The game draws a flat plane under everything, out to about 390 ft. The sea
    # ends about 84 ft out, so that plane shows between the sea's edge and the true
    # horizon. In the horizon color it reads as sky, and the sea's edge is the
    # horizon. In a sand color it would be a strip of land behind the sea.
    color = np.array(list(bytes.fromhex(RAMP[0][1])))/255.
    return linear(color).round(6).tolist()

def write(root):
    header,mesh,indices,maps = load(root,'.png')
    out = dict(sunFrom=header['dir'],
               sun=[c/header['dir'][1] for c in header['direct']],
               sky=header['sky'],bounce=[.36,.31,.24],grass=header['grass'],
               horizon=sky_sample(0),low=sky_sample(.13),
               middle=sky_sample(.32),top=sky_sample(.9),clouds=CLOUDS,
               beyond=beyond(),bulbs=True,glow=.3)
    (root/'light.json').write_text(json.dumps(out,indent=2)+'\n')
    shutil.copyfile(root/'yard.bin',root/'yard.bytes')

if __name__=='__main__':
    write(Path(sys.argv[1]))
