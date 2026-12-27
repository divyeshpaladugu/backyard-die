import numpy as np, json,struct
from pathlib import Path
from PIL import Image
import io
out=Path('chars/blond/out')
glb=(out/'model.glb').read_bytes()
assert glb[:4]==b'glTF' and len(glb)==struct.unpack_from('<I',glb,8)[0]
n=struct.unpack_from('<I',glb,12)[0]
g=json.loads(glb[20:20+n])
assert len(g['images'])==1 and len(g['textures'])==1
mv=g['bufferViews'][g['images'][0]['bufferView']]
off=28+n+mv.get('byteOffset',0)
assert Image.open(io.BytesIO(glb[off:off+mv['byteLength']])).size==(2048,2048)
prim=g['meshes'][0]['primitives']
acc=g['accessors']
verts=sum(acc[p['attributes']['POSITION']]['count'] for p in prim)
tris=sum(acc[p['indices']]['count']//3 for p in prim)
assert verts<=65000 and tris<=30000
buf=(out/'model.bin').read_bytes()
n=struct.unpack_from('<I',buf)[0];h=json.loads(buf[4:4+n])
assert set(h['bones'])==set(g['nodes'][i]['name'] for i in g['skins'][0]['joints'])
assert len(h['bones'])==18 and h['v']<=65000 and h['i']==3*tris
coords=np.frombuffer(buf,offset=4+n,dtype='<f4',count=h['v']*3).reshape(-1,3)*512
assert coords[:,1].max()==922 and coords[:,1].min()==0
for name in ['red','blue']:
 assert Image.open(out/f'model-{name}.jpg').size==(2048,2048)
mesh=np.load(out/'mesh.npz');W=np.load(out/'rig.npz')['W']
assert set(mesh['pt'])==set(range(1,8))
assert (W[mesh['F'][mesh['pt']==2],h['bones'].index('chest')]==1).all()
assert np.allclose(W.sum(axis=1),1)
print(f'GLB {verts} vertices, browser {h["v"]} vertices, {tris} triangles, one 2048 texture per team, 18 matching bones, 7 parts, height 922. Part 2 follows chest.')
