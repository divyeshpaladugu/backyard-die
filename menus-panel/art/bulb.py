# one party-light bulb, lit and off, hanging down. python bulb.py
from kit import *
from PIL import Image,ImageFilter
import numpy as np
for on in(1,0):
    s=reset();s.render.resolution_x=240;s.render.resolution_y=360;s.cycles.samples=160
    c=s.camera;c.location=(0,-12,1.2);c.rotation_euler=(-Vector((0,0,0))+Vector((0,12,-1.2))).to_track_quat('-Z','Y').to_euler();c.data.type='ORTHO';c.data.ortho_scale=4.2
    sk=mat('#23283a',.45,coat=.3);
    lathe([(0,1.62),(.2,1.62),(.27,1.55),(.3,1.3),(.36,1.24),(.36,1.12),(.32,1.08),(.32,.62),(.27,.56),(0,.56)],sk)
    for z in(.98,.86,.74):tor(sk,(0,0,z),.33,.022)
    prof=[(.24,.6),(.27,.5),(.36,.34),(.55,.12),(.72,-.16),(.77,-.46),(.7,-.78),(.5,-1.03),(.25,-1.16),(0,-1.2)]
    if on:
        g=mat('#ffb62e',.12,coat=1);b=next(n for n in g.node_tree.nodes if n.type=='BSDF_PRINCIPLED');N=g.node_tree
        lw=N.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.42;r=N.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.12;e[0].color=hexc('#fff6cf');e[1].position=.85;e[1].color=hexc('#ff9d12');m_=e.new(.42);m_.color=hexc('#ffd454')
        N.links.new(lw.outputs['Facing'],r.inputs[0]);N.links.new(r.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.95;b.inputs['Base Color'].default_value=hexc('#5a3000')
        lathe(prof,g)
    else:
        lathe(prof,mat('#8fa3d6',.1,coat=1));
    s.render.filepath=f'/tmp/m/r2/out/bulb-{on}.png';bpy.ops.render.render(write_still=True)
    im=Image.open(f'/tmp/m/r2/out/bulb-{on}.png').convert('RGBA')
    if on:
        W=480;o=Image.new('RGBA',(W,480),(0,0,0,0));y,x=np.mgrid[0:480,0:W];d=np.hypot(x-240,y-266)/205;a=np.clip(1-d,0,1)**1.7*.72;g=np.zeros((480,W,4),np.uint8);g[...,:3]=(255,214,92);g[...,3]=a*255;o=Image.fromarray(g);o.alpha_composite(im,(120,60));o=o.resize((192,192),Image.LANCZOS)
    else:o=Image.new('RGBA',(480,480),(0,0,0,0));o.alpha_composite(im,(120,60));o=o.resize((192,192),Image.LANCZOS)
    o.save(f'/tmp/m/r2/site/img/bulb-{"on" if on else "off"}.webp',quality=92);o.save(f'/tmp/m/r2/out/bulb-{"on" if on else "off"}.png')
