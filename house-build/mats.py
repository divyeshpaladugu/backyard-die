# Real surfaces for the House: wood with grain, brushed paint with wear and dirt in the corners, woven cloth, leather, brick, shingles, leaves
from kit import hexc
import bpy
class G:
    def __init__(s,rough=.6):
        s.m=bpy.data.materials.new('r');s.m.use_nodes=True;s.t=s.m.node_tree;s.b=next(n for n in s.t.nodes if n.type=='BSDF_PRINCIPLED');s.b.inputs['Roughness'].default_value=rough;s.b.inputs['Specular IOR Level'].default_value=.35;s.co=s.n('ShaderNodeTexCoord').outputs['Object'];s.rnd=s.n('ShaderNodeObjectInfo').outputs['Random']
    def n(s,k,**i):
        q=s.t.nodes.new(k)
        for a,v in i.items():
            a=a.replace('_',' ')
            if hasattr(v,'is_output'):s.t.links.new(v,q.inputs[a])
            else:q.inputs[a].default_value=v
        return q
    def math(s,op,a,b=0,c=False):
        q=s.t.nodes.new('ShaderNodeMath');q.operation=op;q.use_clamp=c
        for i,v in enumerate((a,b)):
            if hasattr(v,'is_output'):s.t.links.new(v,q.inputs[i])
            else:q.inputs[i].default_value=v
        return q.outputs[0]
    def pos(s,sc=(1,1,1),off=True):  # own place on every piece, so no two boards are the same
        q=s.t.nodes.new('ShaderNodeVectorMath');q.operation='MULTIPLY_ADD';s.t.links.new(s.co,q.inputs[0]);q.inputs[1].default_value=sc
        if off:
            r=s.t.nodes.new('ShaderNodeCombineXYZ');v=s.math('MULTIPLY',s.rnd,91.7);w=s.math('MULTIPLY',s.rnd,57.3);[s.t.links.new(v,r.inputs[0]),s.t.links.new(w,r.inputs[1]),s.t.links.new(v,r.inputs[2])];s.t.links.new(r.outputs[0],q.inputs[2])
        return q.outputs[0]
    def noise(s,sc,f=1,d=4,dist=0,r=.55,off=True):return s.n('ShaderNodeTexNoise',Vector=s.pos(sc if isinstance(sc,tuple) else (sc,)*3,off),Scale=f,Detail=d,Distortion=dist,Roughness=r).outputs[0]
    def rng(s,v,a,b,c=0,d=1):return s.n('ShaderNodeMapRange',Value=v,From_Min=a,From_Max=b,To_Min=c,To_Max=d).outputs[0]
    def mix(s,f,a,b,how='MIX'):
        q=s.t.nodes.new('ShaderNodeMixRGB');q.blend_type=how
        for i,v in enumerate((f,a,b)):
            if hasattr(v,'is_output'):s.t.links.new(v,q.inputs[i])
            else:q.inputs[i].default_value=v if i==0 else (hexc(v) if isinstance(v,str) else (v,v,v,1) if isinstance(v,(int,float)) else v)
        return q.outputs[0]
    def hsv(s,c,val,h=.5,sat=1):return s.n('ShaderNodeHueSaturation',Color=c,Value=val,Hue=h,Saturation=sat).outputs[0]
    def corners(s,c,k=.55,d=.5,dirt='#3a2a20'):  # dirt and shade where things meet
        a=s.n('ShaderNodeAmbientOcclusion',Distance=d);a.samples=4;return s.mix(s.math('MULTIPLY',s.math('SUBTRACT',1,a.outputs['AO']),k,True),c,dirt)
    def out(s,c,h=None,st=.3,dist=.03):
        s.t.links.new(c,s.b.inputs['Base Color'])
        if h is not None:s.t.links.new(s.n('ShaderNodeBump',Height=h,Strength=st,Distance=dist).outputs[0],s.b.inputs['Normal'])
        return s.m
    def rough(s,v):s.t.links.new(v,s.b.inputs['Roughness']);return s
AX={'x':(.35,7,7),'y':(7,.35,7),'z':(7,7,.35)}
def dk(h,k):
    v=[int(h[i:i+2],16) for i in(1,3,5)];return '#%02x%02x%02x'%tuple(max(0,min(255,int(x*k))) for x in v)
def wood(c,ax='y',rough=.5,worn=.5,var=.22):
    g=G(rough);a=AX[ax];gr=g.noise(a,1.3,8,.9,.65);fine=g.noise(tuple(x*(6 if x>1 else 2) for x in a),1,3);ring=g.rng(gr,.36,.66)
    col=g.mix(ring,dk(c,.5),dk(c,1.08));col=g.mix(g.rng(fine,.55,.72,0,.4),col,dk(c,.42));col=g.hsv(col,g.rng(g.rnd,0,1,1-var,1+var*.6),g.rng(g.math('FRACT',g.math('MULTIPLY',g.rnd,7.1)),0,1,.49,.512))
    if worn:col=g.mix(g.rng(g.noise(.9,1,5,off=False),.5,.72,0,worn),col,g.hsv(col,1.25,sat=.7))
    g.rough(g.rng(gr,.3,.7,rough+.18,rough-.08));return g.out(g.corners(col,.6,.35),g.math('ADD',gr,g.math('MULTIPLY',fine,.5)),.35,.03)
def paint(c,ax='x',rough=.5,chip=0,dirt=.4,under='#8d7458',soft=.09):  # brushed paint over boards
    g=G(rough);gr=g.noise(tuple(x*2.2 for x in AX[ax]),1,4,.3);big=g.noise(.7,1,5)
    col=g.hsv(g.mix(0,c,c),g.rng(big,.3,.7,1-soft,1+soft*.6));col=g.mix(g.rng(gr,.5,.75,0,.16),col,dk(c,.6));col=g.hsv(col,g.rng(g.rnd,0,1,.96,1.03));h=gr
    if chip:
        k=g.noise(tuple(x*.75 for x in AX[ax]),1.5,9,.5,.72);w=g.rng(k,.68-chip*.1,.70-chip*.1,0,.75);col=g.mix(w,col,g.mix(gr,dk(under,.6),under));h=g.math('SUBTRACT',gr,g.math('MULTIPLY',w,.9))
    g.rough(g.rng(gr,.3,.7,rough-.08,rough+.15));return g.out(g.corners(col,dirt,.45),h,.22,.025)
def wall(c,c2=None):  # rolled wall paint, a little uneven, darker up in the corners
    g=G(.75);b=g.noise(.45,1,5);p=g.noise(24,1,2);col=g.hsv(g.mix(0,c,c),g.rng(b,.3,.7,.86,1.07));sc=g.noise((2.6,2.6,.8),1,8,.6,.7);col=g.mix(g.rng(sc,.6,.74,0,.18),col,dk(c,.62));return g.out(g.corners(col,.62,1.1,dk(c,.22)),p,.16,.012)
def cloth(c,c2=None,plaid=0,fold=.5,f=52):  # a woven couch, rug or cushion: threads, soft creases, worn where people sit
    g=G(.9);g.b.inputs['Sheen Weight'].default_value=.12;g.b.inputs['Sheen Roughness'].default_value=.5
    x=g.n('ShaderNodeTexWave',Vector=g.pos((1,1,1),False),Scale=f/3.14,Distortion=1.2,Detail=1);x.wave_type='BANDS';x.bands_direction='X';z=g.n('ShaderNodeTexWave',Vector=g.pos((1,1,1),False),Scale=f/3.14,Distortion=1.2,Detail=1);z.bands_direction='DIAGONAL'
    t=g.math('MULTIPLY',x.outputs[1],z.outputs[1]);cr=g.noise((1.1,1.1,2.0),1.1,4,1.6,.5);wr=g.noise(1.3,1,4);sp=g.noise(40,1,2)
    col=g.mix(g.rng(t,0,1),dk(c,.7),dk(c,1.12));col=g.mix(g.rng(sp,.35,.68,0,.4),col,c2 or dk(c,.55));col=g.hsv(col,g.rng(wr,.3,.72,.8,1.14))
    if plaid:
        for d,k in((0,plaid),(1,plaid)):
            w=g.n('ShaderNodeSeparateXYZ',Vector=g.pos((k,k,k),False)).outputs[0 if d==0 else 2];fr=g.math('FRACT',w);col=g.mix(g.rng(fr,.60,.61,0,.42),col,c2);col=g.mix(g.math('MULTIPLY',g.math('COMPARE',fr,.3),.0),col,c2)
    return g.out(g.corners(col,.8,.5,dk(c,.16)),g.math('ADD',g.math('MULTIPLY',t,.12),g.math('MULTIPLY',cr,fold*2.4)),.55,.09)
def leather(c):
    g=G(.42);v=g.n('ShaderNodeTexVoronoi',Vector=g.pos((1,1,1)),Scale=17);cr=g.noise((1,1,1.7),1.0,4,1.4,.5);w=g.noise(1.1,1,5)
    col=g.hsv(g.mix(0,c,c),g.rng(w,.3,.7,.78,1.12));col=g.mix(g.rng(cr,.58,.7,0,.4),col,dk(c,1.5));g.rough(g.rng(w,.3,.7,.52,.34));return g.out(g.corners(col,.85,.45,dk(c,.12)),g.math('ADD',g.math('MULTIPLY',v.outputs[0],.1),g.math('MULTIPLY',cr,.75)),.4,.06)
def pile(c,c2,edge=None):  # a rug
    g=G(.95);f=g.noise(26,1,3);b=g.noise(1.1,1,4);col=g.mix(g.rng(f,.3,.7),dk(c,.55),dk(c,1.15));col=g.mix(g.rng(g.noise(7,1,3),.45,.75,0,.22),col,c2);col=g.hsv(col,g.rng(b,.3,.7,.84,1.1));return g.out(g.corners(col,.7,.5,dk(c,.15)),f,.8,.05)
def leafy(c):
    g=G(.5);g.b.inputs['Subsurface Weight'].default_value=0;b=g.noise(5,1,4);col=g.mix(g.rng(b,.3,.7),dk(c,.5),dk(c,1.2));col=g.hsv(col,g.rng(g.rnd,0,1,.75,1.2),g.rng(g.rnd,0,1,.48,.515));return g.out(g.corners(col,.6,.3,'#0c1a08'),b,.4,.03)
def bricks(c,mortar,w=.5,h=.2,gap=.02,flat=False,z='z'):
    g=G(.85);m=g.t.nodes.new('ShaderNodeCombineXYZ');s=g.n('ShaderNodeSeparateXYZ',Vector=g.pos((1,1,1),False));g.t.links.new(g.math('ADD',s.outputs[0],s.outputs[1]) if not flat else s.outputs[1],m.inputs[0]);g.t.links.new(s.outputs[2] if not flat else s.outputs[0],m.inputs[1])
    q=g.n('ShaderNodeTexBrick',Vector=m.outputs[0],Scale=1.0,Mortar_Size=gap,Brick_Width=w,Row_Height=h,Color1=hexc(dk(c,.72)),Color2=hexc(dk(c,1.18)),Mortar=hexc(mortar),Bias=0.0);n=g.noise(9,1,6);col=g.mix(g.rng(n,.45,.75,0,.45),q.outputs[0],dk(c,.45));return g.out(g.corners(col,.5,.4),g.math('SUBTRACT',g.math('MULTIPLY',n,.5),q.outputs[1]),.7,.05)
def soil(c,c2,bare):  # lawn ground with worn patches
    g=G(1);n=g.noise(.5,1,6,.4,off=False);f=g.noise(12,1,5,off=False);col=g.mix(g.rng(f,.3,.7),dk(c,.5),c2);col=g.mix(g.rng(n,.54,.64),col,g.mix(g.rng(f,.3,.7),dk(bare,.65),bare));return g.out(g.corners(col,.7,.6,'#10160a'),f,.8,.06)
def lit(top,low,k):  # a window with a lamp on somewhere inside: brighter low down, never one flat color
    g=G(.4);s=g.n('ShaderNodeSeparateXYZ',Vector=g.pos((1,1,1),False));n=g.noise((1.6,1,.7),1,3,off=False);col=g.mix(g.rng(s.outputs[2],-1,1),low,top);col=g.hsv(col,g.rng(n,.3,.7,.62,1.15));g.t.links.new(col,g.b.inputs['Emission Color']);g.b.inputs['Emission Strength'].default_value=k;g.b.inputs['Base Color'].default_value=(.02,.02,.03,1);return g.m
