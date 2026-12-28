"""Render the standalone Unity assets, without bpy or yard.blend.

Usage: python packed.py ../yard ../previews [--webp] [--samples 3]
"""
from pathlib import Path
import argparse, ast, ctypes as ct, json, math, os, struct, subprocess, sys
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
NAMES = ('hard','soft','tuft','leaf')
CAMERAS = ('picture','aim2','def','kick_left','kick_right','dog','house','rear')
def camera_specs():
    # Only read the literal camera coordinates. Never execute the scene builder.
    for node in ast.parse((HERE/'look.py').read_text()).body:
        if isinstance(node,ast.Assign) and getattr(node.targets[0],'id',None)=='VIEWS':
            return ast.literal_eval(node.value)
    raise ValueError('Missing VIEWS')

def linear(a):
    return np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)

def srgb(a):
    a=np.clip(a,0,1)
    return np.rint(255*np.where(a<=.0031308,12.92*a,1.055*a**(1/2.4)-.055)).astype('u1')

def load(root,ext):
    data=(root/'yard.bin').read_bytes()
    size,=struct.unpack_from('<I',data)
    h=json.loads(data[4:4+size])
    base=4+size
    mesh,idx=[],[]
    for key in NAMES:
        info=h[key]
        n=info['n']
        def read(field,dtype,rows,cols):
            off=base+info[field]
            assert off%4==0 and off>=base
            return np.frombuffer(data,dtype,rows*cols,off).reshape(rows,cols)
        p=read('p','<i2',n,3).astype('f')/256
        # hard has no c in the current format. Unity's default vertex tint is white.
        c=linear(read('c','u1',n,4)[:,:3].astype('f')/255) if 'c' in info else np.ones((n,3),'f')
        uv=read('u','<u2',n,2).astype('f')/65535 if 'u' in info else np.zeros((n,2),'f')
        i=read('x','<u4' if info['w'] else '<u2',info['i'],1).ravel().astype('uint32')
        assert i.max()<n and len(i)%3==0
        print(key,n,'vertices',len(i)//3,'triangles', 'black',sum(c.max(1)==0))
        mesh.append(np.ascontiguousarray(np.column_stack([p,c,uv]),'f'))
        idx.append(i)
    maps=[]
    for key in ('things','leaf','ground','tile'):
        im=Image.open(root/(key+ext)).convert('RGBA')
        assert im.width==im.height and im.width in (1024,2048)
        a=np.array(im,'f')/255
        if key in ('things','leaf'):
            a[:,:,:3]=linear(a[:,:,:3])
        if key!='ground': a=a[::-1]
        maps.append(np.ascontiguousarray(a))
    return h,mesh,idx,maps

def table(header):
    # Game-side stand-in only. Match look.py's dimensions, kept separate from the file.
    # The live shader uses direct / dir.y from the ground bake, just
    # like the exported light.json. 'sun' is the source lamp strength.
    sun=np.array(header['direct'])/header['dir'][1]
    verts,indices=[],[]
    def box(center,size):
        for ax in range(3):
            for sign in [-1,1]:
                normal=np.eye(3)[ax]*sign
                tangent=np.eye(3)[(ax+1)%3]
                bitangent=np.cross(normal,tangent)
                first=len(verts)
                light=np.array(header['sky'])*(.9+.1*normal[1])+sun*max(0,normal@header['dir'])
                color=linear(np.array([230,221,203])/255)*light
                for x,y in ((-1,-1),(1,-1),(1,1),(-1,1)):
                    p=np.array(center)+(normal+tangent*x+bitangent*y)*np.array(size)*.5
                    verts.append([*p,*color,0,0])
                indices.extend(first+i for i in (0,1,2,0,2,3))
    box((0,2.2,0),(4,.6,8))
    for x in (-1.8,1.8):
        for z in (-3.75,3.75):
            box((x,1.2,z),(.36,2.4,.36))
    return np.array(verts,'f'),np.array(indices,'uint32')

def compile_renderer():
    tmp=HERE.parent/'cache'/'compiler'
    tmp.mkdir(parents=True,exist_ok=True)
    lib=tmp/('raster.dylib' if sys.platform=='darwin' else 'raster.so')
    source=HERE/'raster.cpp'
    if not lib.exists() or lib.stat().st_mtime<source.stat().st_mtime:
        subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-fPIC',
                        '-dynamiclib' if sys.platform=='darwin' else '-shared',source,'-o',lib],
                       check=True,env=dict(os.environ,TMPDIR=str(tmp)))
    draw=ct.CDLL(str(lib)).render
    draw.argtypes=[ct.c_int,ct.c_int,ct.c_float]+[ct.c_void_p]*7
    draw.restype=None
    return draw

def sheets(out,ref):
    comparison=Image.new('RGB',(1532,1344),'white')
    comparison.paste(Image.open(ref).convert('RGB').resize((756,1344)))
    comparison.paste(Image.open(out/'picture.png'),(776,0))
    comparison.save(out/'compare.jpg',quality=94)
    turns=Image.new('RGB',(1600,844),'white')
    for i,k in enumerate(CAMERAS[1:5]):
        turns.paste(Image.open(out/(k+'.png')),(400*i,0))
    turns.save(out/'around.jpg',quality=94)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('--webp',action='store_true')
    parser.add_argument('--samples',type=int,default=3,help='Supersampling per axis')
    reference=HERE.parent/'reference/picture.jpg'
    if not reference.exists():
        reference=HERE.parent.parent/'reference/picture.jpg'
    parser.add_argument('--reference',type=Path,default=reference)
    args=parser.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    h,mesh,idx,maps=load(args.root,'.webp' if args.webp else '.png')
    verts,indices=table(h)
    mesh.append(verts)
    idx.append(indices)
    draw=compile_renderer()
    ptrs=lambda a:(ct.c_void_p*len(a))(*(v.ctypes.data for v in a))
    dims=np.array([len(im) for im in maps],'i')
    counts=np.array([len(i) for i in idx],'i')
    specs=camera_specs()
    for name in CAMERAS:
        eye,target,angle=specs[name]
        unit=lambda x:x/np.linalg.norm(x)
        forward=unit(np.subtract(target,eye))
        right=unit(np.cross(forward,[0,1,0]))
        up=np.cross(right,forward)
        w,height=(756,1344) if name=='picture' else (900,640) if name in ('dog','house','rear') else (390,844)
        n=args.samples
        focal=height*n*.5/math.tan(math.radians(angle)*.5)
        from palette import RAMP
        sky=linear(np.array([list(bytes.fromhex(c)) for t,c in RAMP])/255.)
        params=np.array([eye,right,up,forward,h['dir'],h['direct'],h['sky'],h['grass'],*sky],'f')
        pixels=np.empty((height*n,w*n,3),'f')
        draw(w*n,height*n,focal,params.ctypes.data,pixels.ctypes.data,ptrs(maps),dims.ctypes.data,
             ptrs(mesh),ptrs(idx),counts.ctypes.data)
        result=pixels.reshape(height,n,w,n,3).mean((1,3))
        assert np.isfinite(result).all()
        Image.fromarray(srgb(result)).save(args.out/(name+'.png'))
        print(name,flush=True)
    sheets(args.out,args.reference)
if __name__=='__main__':
    main()
