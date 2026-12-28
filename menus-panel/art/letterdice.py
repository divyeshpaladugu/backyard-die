from kit import *
# four white dice that spell PLAY; the letter is on the front face, dots on the others
def one(ch,rz,rx,ry):
    s=reset();s.render.resolution_x=s.render.resolution_y=420;s.cycles.samples=48
    m=mat('#fffaf0',.3,coat=.5);pm=mat('#1d1512',.4);rm=mat('#e02a1a',.4,coat=.3)
    o=[cube(m,bev=.13)]
    for face,n in(('t',{'P':3,'L':5,'A':2,'Y':6}[ch]),('r',{'P':6,'L':3,'A':4,'Y':5}[ch]),('l',{'P':2,'L':4,'A':6,'Y':3}[ch])):
        for u,w in F[n-1]:
            u*=.25;w*=.25
            p,q=((u,w,.5),(.09,.09,.03)) if face=='t' else ((.5,u,w),(.03,.09,.09)) if face=='r' else ((-.5,u,w),(.03,.09,.09))
            o.append(ball(pm,p,1,q))
    f=bpy.data.fonts.load('/tmp/m/r2/bs900.ttf');c=bpy.data.curves.new('t','FONT');c.font=f;c.body=ch;c.align_x='CENTER';c.size=1.0;c.extrude=.012;c.resolution_u=12
    t=bpy.data.objects.new('t',c);bpy.context.scene.collection.objects.link(t);bpy.context.view_layer.update()
    h=t.dimensions.y;k=.8/h;t.scale=(k*1.05,k,1);t.rotation_euler=(math.pi/2,0,0);t.location=(0,-.503,-.40);t.data.materials.append(rm);o.append(t)
    g=grp(o,(0,0,0),(rx,ry,rz),1.0)
    c=s.camera;c.data.lens=150;c.location=(0,-9,2.6);c.rotation_euler=(Vector((0,0,0))-c.location).to_track_quat('-Z','Y').to_euler()
    shot('pl-'+ch,s)
A={'P':(-.24,.02,-.07),'L':(.2,0,.05),'A':(-.13,.03,.06),'Y':(.26,0,-.06)}
for ch in sys.argv[1:]:one(ch,*A[ch])
