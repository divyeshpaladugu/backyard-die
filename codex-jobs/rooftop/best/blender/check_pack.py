"""Audit the Rooftop export using the game offsets, channel rules and play limits."""
import argparse, json
from pathlib import Path
import numpy as np
from PIL import Image
from packed import load, NAMES, CAMERAS

JOB=Path(__file__).resolve().parent.parent
SUN_FROM=np.array([-.25,.93,.28])
SUN_FROM/=np.linalg.norm(SUN_FROM)

def preflight():
    """Check the cached Rooftop build before any costly lighting bakes."""
    import bpy
    from place import SUN
    assert np.allclose(SUN,SUN_FROM)
    cache=JOB/'cache'
    bpy.ops.wm.open_mainfile(filepath=str(cache/'yard.blend'))
    objects=bpy.context.scene.objects
    total=2
    for o in objects:
        p=np.array([v.co[:] for v in o.data.vertices])
        assert np.isfinite(p).all() and np.abs(p).max()<127.9, o.name
        if o.name=='ground':
            assert (p[:,1]==0).all()
            assert np.allclose(p.min(0),[-17.5,0,-17.5]) and np.allclose(p.max(0),[17.5,0,23.5])
            continue
        assert o['kind'] in ('HARD','PAINT','SOFT','FAR','TUFT','LEAF')
        total+=sum(len(f.vertices)-2 for f in o.data.polygons)
        assert o['kind']!='PAINT'
        if o.name=='city':
            assert p[:,1].min()<0 and p[:,1].max()>8
            assert (np.abs(p[:,[0,2]]).max(1)>23.5).all()
        if o.name=='parapet':
            assert p[:,1].max()>3.3 and p[:,1].min()<=0
        if o.name=='hidden':
            assert len(p)==3 and p[:,1].max()<.25
        if o.name not in ('posts','cord'):
            for face in o.data.polygons:
                q=p[list(face.vertices)]
                assert q[:,0].max()<-9.002 or q[:,0].min()>9.002 or q[:,2].max()<-11.002 or q[:,2].min()>16.002,o.name
    assert len([o for o in objects if o.get('kind')=='LEAF'])==1
    assert {'parapet','city','posts','cord','ground','stair hut','door','coping','planters','hidden','water tower','festoon lights','lamp','cedar bench','vents and trim','skylight glass'}<=set(objects.keys())
    for key in ('wear','tile','leaf','pool','masonry'):
        im=Image.open(cache/(key+'.png'))
        assert im.size==(1024,1024)
        if key=='leaf': assert set(np.unique(im.getchannel('A')))=={0,255}
    assert total<100000
    print('Rooftop build checks passed, including lawn:',total)

def check(root,preview=None):
    preview=preview or root
    h,mesh,indices,images=load(root,'.png')
    assert np.allclose(h['dir'],SUN_FROM)
    from turf import GRASS
    assert np.allclose(h['grass'],GRASS)
    assert np.all(np.asarray(h['sky'])>=[.26,.28,.38])
    white=np.asarray(h['sky'])+h['direct']
    assert (white>0).all() and np.max(1.055*white**(1/2.4)-.055)<=.88
    assert h['box']==[-17.5,-17.5,35,41]
    total=2
    for key,v,i in zip(NAMES,mesh,indices):
        total+=len(i)//3
        assert len(i)==h[key]['i'] and len(v)==h[key]['n']
        p=v[i,:3].reshape(-1,3,3)
        assert np.isfinite(v).all() and v[:,3:].min()>=0 and v[:,3:].max()<=1
        collapsed=np.linalg.norm(np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]),axis=1)==0
        print(key,'collapsed after quantization',collapsed.sum())
        lo,hi=p.min(1),p.max(1)
        inside=(hi[:,0]>=-9)&(lo[:,0]<=9)&(hi[:,2]>=-11)&(lo[:,2]<=16)
        if key=='tuft':
            assert not inside.any()
            assert lo[:,1].min()>=0 and hi[:,1].max()<.25
        elif key=='hard':
            # Only the two original posts and their bases may enter the playing area.
            inner=p[inside]
            post=((abs(abs(inner[:,:,0])-5)<.43)&(abs(inner[:,:,2])<.43)).all(1)
            assert post.all()
        elif key=='soft':
            cord=p[inside]
            assert abs(cord[:,:,0]).max()<=5.01 and abs(cord[:,:,2]).max()<.08
            assert cord[:,:,1].min()>=9.8
        else:
            assert not inside.any()
            assert (v[:,3:6].max(1)>0).all()
            assert 'u' in h[key] and 'c' in h[key]
    assert total<100000
    print('Total including lawn',total)
    files=[root/'yard.bin']
    for name in ('things','ground','tile','leaf'):
        png=root/(name+'.png')
        webp=root/(name+'.webp')
        files.append(webp)
        a,b=Image.open(png),Image.open(webp)
        size=2048 if name=='things' else 1024
        assert a.size==b.size==(size,size)
        if name=='leaf':
            assert np.array_equal(np.array(a.getchannel('A')),np.array(b.getchannel('A')))
            assert set(np.unique(a.getchannel('A')))=={0,255}
        if name in ('tile','ground'):
            assert np.array_equal(np.asarray(a.convert('RGB')),np.asarray(b.convert('RGB')))
        print(name,a.size,'WebP',webp.stat().st_size,'PNG',png.stat().st_size)
    size=sum(f.stat().st_size for f in files)
    print('Binary',files[0].stat().st_size,'payload',size)
    assert size<=6000000
    # After light.py runs, check the delivery copies against the same header.
    if (root/'light.json').is_file() or (root/'yard.bytes').is_file():
        from palette import RAMP,CLOUDS
        light=json.loads((root/'light.json').read_text())
        assert (root/'yard.bytes').read_bytes()==files[0].read_bytes()
        assert np.allclose(light['sunFrom'],SUN_FROM)
        assert np.allclose(light['sun'],np.asarray(h['direct'])/h['dir'][1])
        assert np.allclose(light['sky'],h['sky']) and np.allclose(light['grass'],GRASS)
        assert np.allclose(light['bounce'],[.24,.20,.16])
        assert light['bulbs'] and light['glow']==1 and light['clouds']==CLOUDS
        assert [light[k] for k in ('horizon','low','middle','top')]==['#'+c for _,c in RAMP]
        assert np.isfinite(light['beyond']).all() and len(light['beyond'])==3
        from light import beyond
        assert np.array_equal(light['beyond'],beyond())
        assert size+(root/'light.json').stat().st_size <= 6000000
        print('Phone payload with lighting',size+(root/'light.json').stat().st_size)
    for k in (*CAMERAS,'compare','around'):
        ext='.jpg' if k in ('compare','around') else '.png'
        im=Image.open(preview/(k+ext))
        im.verify()
    from measure import measure,white
    print('Upward white RGB %',white(h).round(2))
    metrics=measure(preview/'picture.png')
    assert metrics['table'][2].max()<=88
    for patch in ['left wall','right door','defense left','defense right']:
        assert 50<=metrics[patch][0]<=65,patch
    for patch in ['near roof','far roof']:
        assert 45<=metrics[patch][0]<=60,patch
    print('Passed')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',nargs='?',type=Path,
                        default=JOB if (JOB/'yard.bin').is_file() else JOB/'yard')
    parser.add_argument('--preview',type=Path,help='Directory of packed camera pictures')
    parser.add_argument('--preflight',action='store_true',help='Only inspect the unbaked Rooftop cache')
    args=parser.parse_args()
    if args.preflight: preflight()
    else: check(args.root,args.preview)
