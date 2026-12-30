"""The old oak in the back left corner."""
import math, random, bpy
from mathutils import Vector as V, noise
from kit import clay, lin, tube
from foliage import crown

def bark():
    # Soft vertical ridges stretched up the trunk. Baked into things.
    m = bpy.data.materials.new('bark')
    m.use_nodes = True
    nt = m.node_tree
    new, link = nt.nodes.new, nt.links.new
    pos = new('ShaderNodeTexCoord').outputs['Object']
    def vec(op,a,b):
        f = new('ShaderNodeVectorMath')
        f.operation = op
        link(a,f.inputs[0])
        if isinstance(b,tuple): f.inputs[1].default_value = b
        else: link(b,f.inputs[1])
        return f.outputs[0]
    def pattern(p,scale):
        f = new('ShaderNodeTexNoise')
        f.inputs['Scale'].default_value = scale
        f.inputs['Detail'].default_value = 3.8
        link(p,f.inputs[0])
        return f
    q = vec('MULTIPLY',pos,(1,.145,1))
    warp = vec('MULTIPLY',pattern(q,2.9).outputs['Color'],(.17,.06,.17))
    p = vec('ADD',q,warp)
    grain = pattern(p,9.4).outputs[0]
    tint = new('ShaderNodeValToRGB')
    ramp = tint.color_ramp
    ramp.elements[0].position = .30
    ramp.elements[0].color = (*lin('#523c2c'),1)
    ramp.elements[1].position = .71
    ramp.elements[1].color = (*lin('#ae8660'),1)
    ramp.elements.new(.53).color = (*lin('#856145'),1)
    link(grain,tint.inputs[0])
    relief = new('ShaderNodeBump')
    relief.inputs['Distance'].default_value = .042
    relief.inputs['Strength'].default_value = .52
    link(grain,relief.inputs['Height'])
    b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 1
    b.inputs['Specular IOR Level'].default_value = 0
    link(relief.outputs[0],b.inputs['Normal'])
    link(tint.outputs[0],b.inputs['Base Color'])
    return m

def oak(hard, soft):
    parts = []
    def limb(*points):
        parts.append(tube([p[:3] for p in points],[p[3] for p in points],None,12))
    limb((-10.9,-.24,-12.1,1.35),(-10.86,.58,-12.12,.96),(-10.88,1.55,-12.2,.86),
         (-10.78,3.74,-12.3,.79),(-10.68,5.6,-12.4,.74),(-10.77,6.64,-12.44,.73),
         (-10.99,8.42,-12.68,.57),(-11.64,10.3,-12.77,.44),(-11.3,13,-13.3,.23))
    rng = random.Random(107)
    for j in range(7):
        a = j*math.tau/7+.2
        dx,dz = math.cos(a),math.sin(a)
        end = rng.uniform(1.85,2.65)
        limb((-10.87+dx*end,-.05,-12.1+dz*end,.15),(-10.85+dx*1.28,.26,-12.1+dz*1.31,.32),
             (-10.88+dx*.81,.81,-12.13+dz*.8,.38),(-10.88+dx*.57,1.87,-12.2+dz*.58,.29))
    limb((-10.75,5.94,-12.36,.57),(-9.98,6.45,-12.5,.47),(-8.48,7.43,-12.76,.34),
         (-7.46,7.65,-13.22,.23),(-6.8,7.84,-13.48,.18),(-5.82,8.68,-13.56,.115),(-5.12,10.08,-13.88,.07))
    limb((-8.63,7.34,-12.77,.3),(-8.14,8.53,-12.73,.22),(-7.91,9.1,-12.72,.17),(-7.06,10.87,-13.22,.09))
    limb((-7.02,7.8,-13.39,.13),(-6.08,7.6,-14.15,.09),(-5.36,7.94,-14.5,.075),(-4.18,9.42,-14.8,.045))
    limb((-10.97,7.76,-12.56,.46),(-12.3,8.23,-12.42,.39),(-13.94,9.51,-12.82,.29),(-15.5,10.3,-12,.095))
    limb((-11.17,9.04,-12.78,.39),(-10.27,10.74,-14,.31),(-9.34,11.32,-14.62,.27),(-8.17,13.24,-14.72,.1))
    limb((-11.55,10.12,-12.8,.37),(-12.71,11.78,-10.94,.26),(-13.68,12.42,-9.77,.11))
    trunk = clay(parts,.077,4700,lambda p,n: lin('#715039'), .042,.37,3,'oak')
    for v in trunk.data.vertices:
        p = v.co
        p += v.normal*(.105*noise.noise(V((p.x*3.5,p.y*.4,p.z*3.5))))
    trunk.data.materials.clear()
    trunk.data.materials.append(bark())
    trunk['dens'] = 1.65
    hard.append(trunk)
    for i,(x,y,z,r) in enumerate([
        (-14.8,10,-12,2.33),(-13.5,11.6,-9.68,2.36),(-14.24,12.64,-14.16,2.61),
        (-11.75,10.45,-13.7,2.34),(-11.1,12.3,-12.5,2.15),(-12.08,14,-11,2.4),
        (-9.2,10.15,-13.9,2.14),(-9.55,12.5,-14.4,2.4),(-8.67,14.4,-13.9,2.33),
        (-7.45,10.54,-13.5,2.08),(-6.46,9.65,-14.88,1.41),(-5.38,10.62,-13.48,1.82),
        (-4.09,9.92,-14.25,1.67),(-6.81,12,-14.2,2.07),(-10.62,15.92,-12.7,2.3)]):
        soft.append(crown((x,y,z),(r,r*.82,r*.83),91+i))

def overhang(soft):
    """Light, open boughs along the west boundary cast broken shade through real cards."""
    from foliage import sprays
    import numpy as np
    rng = random.Random(351)
    twigs = []
    def branch(a,b,c,r):
        twigs.append(tube((a,b,c),(r,r*.64,r*.24),'#77543b',6))
    def tip(start,end,count):
        end = V(end)
        start = V(start)
        mid = start.lerp(end,.55)+V((0,.17,0))
        branch(start,mid,end,.062)
        for i in range(count):
            angle = i*2.4+rng.random()*.5
            normal = V((math.cos(angle),rng.uniform(-.75,.92),math.sin(angle))).normalized()
            center = mid.lerp(end,rng.uniform(-.2,1.12))+normal*rng.uniform(.26,.98)
            color = np.array((.35,.332,.205))*rng.uniform(.56,1.55)
            sprays.add(center,normal,rng.uniform(.92,1.35),color,False)
    # The near side of the old oak breaks up light falling on the cedar.
    fork = (-11.12,13.28,-9.42)
    branch((-11.44,10.23,-12.8),(-11.89,12.13,-10.48),fork,.22)
    for x,y,z in [(-10.2,13.42,-8.41),(-10.36,14.05,-9.18),(-10.04,12.59,-9.64),
                  (-11.01,13.78,-7.46),(-10.32,12.4,-8.36)]:
        tip(fork,(x,y,z),13)
    # A tree on the other side of the left fence reaches over the lawn.
    fork = (-19.28,9.27,-1.75)
    branch((-21.6,0,-2.8),(-21.12,7.1,-2.68),fork,.48)
    branch((-21.12,7.1,-2.68),(-20.85,9.9,-3.05),(-20.26,11.1,-4.05),.32)
    for x,y,z in [(-19.2,10.2,-3.7),(-18.08,9.26,-3.4),(-17.55,9.12,-2.83),
                  (-17.45,9.69,-1.38),(-16.4,9.64,-1.46),(-17.02,9.02,-.25),
                  (-17.5,9.35,1.33),(-16.63,9.47,1.27)]:
        tip(fork,(x-1.65,y,z),3)
    tip(fork,(-18.98,9.48,2.1),4)
    from kit import join
    soft.append(join(twigs,'boughs'))
