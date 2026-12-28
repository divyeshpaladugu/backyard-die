"""Write the game lighting beside the completed packed textures."""
from pathlib import Path
import json
import shutil
import sys
import numpy as np
from packed import linear, srgb, load

# Camera branch of the Blender world in look.py. Interpolate linear RGB.
RAMP = [(0., 'FAF1DC'), (.065, 'D6E9F8'), (.245, 'A9D2F7'), (.74, '74ACDF')]

def sky_sample(height):
    positions = [t for t,c in RAMP]
    rgb = linear(np.array([list(bytes.fromhex(c)) for t,c in RAMP])/255.)
    sample = [np.interp(height, positions, column) for column in rgb.T]
    return '#'+bytes(srgb(np.array(sample))).hex().upper()

def beyond(vertices,indices,atlas):
    # The outer grass has its own baked UVs. Average the linear radiance of
    # the distant strips by world area, excluding borders and atlas padding.
    tris = vertices[indices].reshape(-1,3,vertices.shape[1])
    p = tris[:,:,:3]
    outside = ((p[:,:,0].max(1)<=-39) | (p[:,:,0].min(1)>=39) |
               (p[:,:,2].max(1)<=-39) | (p[:,:,2].min(1)>=45))
    chosen = tris[outside & (p[:,:,1]==0).all(1)]
    assert len(chosen)>0
    # Interior samples use a deterministic, uniform barycentric grid.
    u,v = np.mgrid[1:121,1:121]/122.
    w = 1.-u-v
    bary = np.stack((u,v,w),-1)[w>.008]
    areas,colors = [],[]
    for face in chosen:
        a,b,c = face[:,:3].astype(float)
        areas.append(np.linalg.norm(np.cross(b-a,c-a)))
        uv = bary @ face[:,-2:]
        x,y = (uv*atlas.shape[0]).astype(int).T
        colors.append(atlas[y,x,:3].mean(0))
    return np.average(colors,axis=0,weights=areas).round(6).tolist()

def write(root):
    header,mesh,indices,maps = load(root,'.png')
    out = dict(sunFrom=header['dir'],
               sun=[c/header['dir'][1] for c in header['direct']],
               sky=header['sky'],bounce=[.32,.33,.18],grass=header['grass'],
               horizon=sky_sample(0),low=sky_sample(.13),
               middle=sky_sample(.32),top=sky_sample(.9),clouds='#FAFCFF',
               beyond=beyond(mesh[0],indices[0],maps[0]),bulbs=True,glow=.05)
    (root/'light.json').write_text(json.dumps(out,indent=2)+'\n')
    shutil.copyfile(root/'yard.bin',root/'yard.bytes')

if __name__=='__main__':
    write(Path(sys.argv[1]))
