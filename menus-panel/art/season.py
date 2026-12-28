from kit import *
import season_cloth as sc
import r3art,more
def flam():
    p=mat('#ff5c94',.22,coat=.7);d=mat('#e63c7c',.3,coat=.4);w=mat('#fffaf0',.3);k=mat('#231725',.3)
    L=[tor(p,(0,0,-.75),.92,.42)];L[0].scale=(1.12,.95,.95)
    c=bpy.data.curves.new('n','CURVE');c.dimensions='3D';c.bevel_depth=.24;c.bevel_resolution=12;sp=c.splines.new('NURBS');P=[(-.95,0,-.75),(-1.15,0,-.1),(-.8,0,.45),(-.45,0,.85),(-.55,0,1.45),(-1.0,0,1.5),(-1.15,0,1.4)];sp.points.add(len(P)-1);sp.use_endpoint_u=True;sp.order_u=4
    for q,v in zip(sp.points,P):q.co=v+(1,)
    o=bpy.data.objects.new('n',c);bpy.context.scene.collection.objects.link(o);c.materials.append(p);L.append(o)
    L.append(ball(p,(-1.02,0,1.42),.34,(1.1,.95,1)))
    L.append(cyl(w,(-1.38,0,1.3),.17,.3,.02,(0,-2.0,0),.12));L.append(cyl(k,(-1.52,0,1.14),.13,.3,.01,(0,-2.75,0),.02))
    for s in(-1,1):L.append(ball(w,(-1.1,s*.28,1.5),.1,(1,.6,1)));L.append(ball(k,(-1.12,s*.335,1.5),.055,(1,.6,1)))
    L.append(cyl(d,(1.25,0,-.2),.3,.75,.05,(0,.75,0),.02))
    for s in(-1,1):L.append(ball(d,(.35,s*.82,-.42),.45,(1.25,.4,.7)))
    grp(L,(.12,0,-.1),(0,0,.42),.86)
def grad(cols,kind):
    m=mat('#ffffff',.3,coat=.5);nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');c=nt.nodes.new('ShaderNodeTexCoord')
    if kind=='ball':
        mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(.75,.62,0);g=nt.nodes.new('ShaderNodeTexGradient');g.gradient_type='RADIAL';r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';e=r.color_ramp.elements;n=len(cols)
        e[0].color=hexc(cols[0]);e[1].position=1/n;e[1].color=hexc(cols[1])
        for i in range(2,n):x=e.new(i/n);x.color=hexc(cols[i])
        nt.links.new(c.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],g.inputs[0]);nt.links.new(g.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Base Color'])
    else:
        g=nt.nodes.new('ShaderNodeTexChecker');g.inputs['Scale'].default_value=6.001;g.inputs[1].default_value=hexc(cols[0]);g.inputs[2].default_value=hexc(cols[1]);nt.links.new(c.outputs['Generated'],g.inputs[0]);nt.links.new(g.outputs[0],b.inputs['Base Color'])
    return m
r3art.cloth=lambda k:sc.sheet('/tmp/m/r2/cl-flamingo.png')
J={'flamingo':flam,'die-beach':lambda:die(grad(['#e02a1a','#fffaf0','#ffc814','#fffaf0','#2c7be0','#fffaf0'],'ball'),mat('#141c33',.4),s=1.65),'die-pool':lambda:die(grad(['#4fc3ec','#a6e4fa'],'t'),mat('#123a6b',.4),s=1.65),'sh-flamingo':r3art.shirt('flamingo','#fff6e4')}
for k in sys.argv[1:]:s=reset();J[k]();shot(k,s)
