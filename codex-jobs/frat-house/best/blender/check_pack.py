"""Audit the files using only the same offsets and channel rules as the game."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from packed import load, NAMES, CAMERAS

def check(root):
    h,mesh,indices,images=load(root,'.png')
    sun=np.array([-7.8,13.4,8.2])
    assert np.allclose(h['dir'],sun/np.linalg.norm(sun))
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
            assert lo[:,1].min()>=0 and hi[:,1].max()<.25
        elif key=='hard':
            # Separate the two posts and their bases from coplanar concrete slabs.
            inner=p[inside]
            post=((abs(abs(inner[:,:,0])-5)<.43)&(abs(inner[:,:,2])<.43)).all(1)
            x,y,z=inner.transpose(2,0,1)
            path=((x>=-4.1)&(x<=1.1)&(z>=-16.8)&(z<=-8.5)&(y==3/256)).all(1)
            assert (post|path).all()
        elif key=='soft':
            cord=p[inside]
            assert abs(cord[:,:,0]).max()<=5.01 and abs(cord[:,:,2]).max()<.08
            assert cord[:,:,1].min()>=9.8
        else:
            assert not inside.any()
            assert (v[:,3:6].max(1)>0).all()
            assert 'u' in h[key] and 'c' in h[key]
    assert total<=105000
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
        print(name,a.size,'WebP',webp.stat().st_size,'PNG',png.stat().st_size)
    size=sum(f.stat().st_size for f in files)
    print('Binary',files[0].stat().st_size,'payload',size)
    assert size<=6000000
    for k in (*CAMERAS,'compare','around'):
        ext='.jpg' if k in ('compare','around') else '.png'
        im=Image.open(root/(k+ext))
        im.verify()
    print('Passed')
if __name__=='__main__':
    check(Path(sys.argv[1]))
