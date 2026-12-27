#!/usr/bin/env python3
"""python build.py backwards-hat          build everything, then score it
   Works offline: the cut-out pictures are already in chars/backwards-hat/views/."""
import sys,os,subprocess,time,shutil
R=os.path.dirname(os.path.abspath(__file__));c=sys.argv[1];d=os.path.join(R,'chars',c);o=os.path.join(d,'out');os.makedirs(o,exist_ok=True)
env=dict(os.environ,PYTHONPATH=os.pathsep.join([d,os.path.join(R,'tools')]),PYTHONWARNINGS='ignore')
steps=[('shape',d+'/guy.py'),('bake',R+'/tools/bake.py'),('paint',R+'/tools/paint.py'),('angle',R+'/tools/angle.py'),('rig',R+'/tools/pack.py'),('glb',R+'/tools/glb.py'),('compare',R+'/tools/compare.py'),('angles',R+'/tools/angles.py'),('poke',R+'/tools/poke.py')]
for v in('front','three','side','back'):shutil.copy(f'{d}/views/{v}.png',o)
for n,f in steps:
    t=time.time();p=subprocess.run([sys.executable,f],cwd=o,env=env,capture_output=True,text=True)
    if p.returncode:print(p.stdout[-1500:],p.stderr[-3000:]);sys.exit(f'{n} failed')
    print(f'{n}: {time.time()-t:.0f}s');n in('angle','compare','poke') and print('\n'.join(l for l in p.stdout.splitlines() if ' | ' not in l))
