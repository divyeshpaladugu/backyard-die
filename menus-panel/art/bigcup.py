from kit import *
def cupbig(name,word='PLAY',dieup=None,W=720,H=720,txt=1):
    s=reset();s.render.resolution_x=W;s.render.resolution_y=H;s.cycles.samples=72
    red=mat('#d9150c',.38,coat=.35);w=mat('#fffaf0',.35,coat=.5);inn=mat('#fff6ea',.5)
    # base step, two pressed rings, straight printed panel, rolled lip
    P=[(0,-1.3),(.98,-1.3),(1.03,-1.26),(1.05,-1.12),(1.10,-1.09),(1.12,-.98),(1.09,-.95),(1.115,-.92),(1.135,-.80),(1.105,-.77),(1.13,-.73),(1.30,.86),(1.34,.90),(1.36,1.0)]
    # square the edges softly
    Q=[]
    for a,b in zip(P,P[1:]):
        for k in range(5):t=k/5;Q.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
    Q.append(P[-1]);lathe(Q,red,n=128);o=tor(w,(0,0,1.04),1.37,.085);lathe([(1.31,1.03),(1.03,-.9),(0,-.95)],inn,n=128)
    cyl(mat('#1fa2e6',.08),(0,0,.84),1.283,.02,0,v=128)
    if word:
        f=bpy.data.fonts.load('/tmp/m/r2/bs900.ttf');c=bpy.data.curves.new('t','FONT');c.font=f;c.body=word;c.align_x='CENTER';c.align_y='CENTER';c.size=1.86;c.extrude=.012;c.resolution_u=12
        t=bpy.data.objects.new('t',c);bpy.context.scene.collection.objects.link(t);bpy.context.view_layer.objects.active=t;bpy.ops.object.select_all(action='DESELECT');t.select_set(True)
        m=t.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=.009
        bpy.ops.object.convert(target='MESH')
        for v in t.data.vertices:
            x,z,d=v.co.x,v.co.y+.09,v.co.z;r=1.13+(z+.73)/1.59*.17+.012+max(d,0)*.5;a=x/1.2
            v.co=(r*math.sin(a),-r*math.cos(a),z)
        t.data.materials.clear();t.data.materials.append(w)
    if dieup is not None:die(mat('#fffaf0',.3,coat=.5),mat('#1d1512',.4),(.12,-.1,dieup),(.45,.35,.6),.92)
    c=s.camera;c.data.lens=78;c.location=(0,-9,2.75);c.rotation_euler=(Vector((0,0,.12))-c.location).to_track_quat('-Z','Y').to_euler()
    # a warm strip light down one side so the plastic reads as plastic
    l=bpy.data.lights.new('s','AREA');l.shape='RECTANGLE';l.size=.5;l.size_y=4;l.energy=160;q=bpy.data.objects.new('s',l);s.collection.objects.link(q);q.location=(-3.6,-3.4,1);q.rotation_euler=(-q.location).to_track_quat('-Z','Y').to_euler()
    shot(name,s)
if __name__=='__main__':cupbig('bigcup')
