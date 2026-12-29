# Dusk city seen from about 230 m up, looking south, as a 140 degree cylindrical panorama (2:1).
import bpy, random, math, sys
from mathutils import noise, Vector
out=sys.argv[sys.argv.index('--')+1]; W=int(sys.argv[sys.argv.index('--')+2])
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; random.seed(11)
def bmat(seed_off,base,lit,glassy):
    m=bpy.data.materials.new('b%d'%seed_off); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links
    b=n['Principled BSDF']; b.inputs['Base Color'].default_value=(*base,1); b.inputs['Roughness'].default_value=.18 if glassy else .7
    b.inputs['Metallic'].default_value=.55 if glassy else 0
    uv=n.new('ShaderNodeUVMap'); 
    fl=n.new('ShaderNodeVectorMath'); fl.operation='FLOOR'; l.new(uv.outputs[0],fl.inputs[0])
    fr=n.new('ShaderNodeVectorMath'); fr.operation='FRACTION'; l.new(uv.outputs[0],fr.inputs[0])
    wn=n.new('ShaderNodeTexWhiteNoise'); wn.noise_dimensions='2D'; l.new(fl.outputs[0],wn.inputs[0])
    # whole floors lit together, some bays dark
    sp=n.new('ShaderNodeSeparateXYZ'); l.new(fl.outputs[0],sp.inputs[0])
    wf=n.new('ShaderNodeTexWhiteNoise'); wf.noise_dimensions='1D'; l.new(sp.outputs[1],wf.inputs['W'])
    ad=n.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.45; l.new(wf.outputs[0],ad.inputs[0])
    m2=n.new('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=.55; l.new(wn.outputs[0],m2.inputs[0]); l.new(m2.outputs[0],ad.inputs[2])
    gt=n.new('ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=1-lit; l.new(ad.outputs[0],gt.inputs[0])
    sf=n.new('ShaderNodeSeparateXYZ'); l.new(fr.outputs[0],sf.inputs[0])
    def win(o,a,b_):
        g=n.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=a; l.new(o,g.inputs[0])
        h=n.new('ShaderNodeMath'); h.operation='LESS_THAN'; h.inputs[1].default_value=b_; l.new(o,h.inputs[0])
        k=n.new('ShaderNodeMath'); k.operation='MULTIPLY'; l.new(g.outputs[0],k.inputs[0]); l.new(h.outputs[0],k.inputs[1]); return k
    a,b2=win(sf.outputs[0],.08,.92),win(sf.outputs[1],.22,.85)
    p=n.new('ShaderNodeMath'); p.operation='MULTIPLY'; l.new(a.outputs[0],p.inputs[0]); l.new(b2.outputs[0],p.inputs[1])
    q=n.new('ShaderNodeMath'); q.operation='MULTIPLY'; l.new(p.outputs[0],q.inputs[0]); l.new(gt.outputs[0],q.inputs[1])
    cr=n.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].color=(1,.52,.2,1); e[1].color=(1,.86,.62,1); l.new(wn.outputs[1],cr.inputs[0])
    st=n.new('ShaderNodeMath'); st.operation='MULTIPLY'; st.inputs[1].default_value=1.5; l.new(q.outputs[0],st.inputs[0])
    l.new(cr.outputs[0],b.inputs['Emission Color']); l.new(st.outputs[0],b.inputs['Emission Strength'])
    return m
mats=[bmat(1,(.05,.06,.08),.33,True),bmat(2,(.10,.09,.085),.30,False),bmat(3,(.03,.035,.045),.24,True),bmat(4,(.14,.12,.11),.36,False)]
G=-232.0
verts=[[] for _ in mats]; faces=[[] for _ in mats]; uvs=[[] for _ in mats]
def tower(x,y,w,d,h,mi,z0=G):
    v,f,u=verts[mi],faces[mi],uvs[mi]; b=len(v)
    v+= [(x-w/2,y-d/2,z0),(x+w/2,y-d/2,z0),(x+w/2,y+d/2,z0),(x-w/2,y+d/2,z0),(x-w/2,y-d/2,z0+h),(x+w/2,y-d/2,z0+h),(x+w/2,y+d/2,z0+h),(x-w/2,y+d/2,z0+h)]
    r=random.randint(0,4000); c=3.2; fh=3.8
    for (a,bb,cc,dd,L) in ((0,1,5,4,w),(1,2,6,5,d),(2,3,7,6,w),(3,0,4,7,d)):
        f.append((b+a,b+bb,b+cc,b+dd)); n=round(L/c); u.extend([(r,r),(r+n,r),(r+n,r+round(h/fh)),(r,r+round(h/fh))])
    f.append((b+4,b+5,b+6,b+7)); u.extend([(.01,.01)]*4)
for gx in range(-62,63):
    for gy in range(1,60):
        x=gx*78+random.uniform(-10,10); y=-(110+gy*92)+random.uniform(-12,12)
        if gx%9==4 or gy%11==7: continue                         # avenues
        dist=math.hypot(x,y); dens=noise.noise(Vector((x/900,y/900,3)))*.5+.5
        core=math.exp(-((x-520)**2+(y+1250)**2)/(2*520**2))+.8*math.exp(-((x+900)**2+(y+2100)**2)/(2*600**2))
        if 1500<-y+.25*x<1760: continue                           # river
        h=random.lognormvariate(3.35,.42)*(0.7+dens)+core*random.uniform(20,230)
        if dist<420: h=min(h,random.uniform(40,150))
        w=random.uniform(26,48); d=random.uniform(26,52); mi=random.choices(range(4),(.3,.3,.2,.2))[0]
        tower(x,y,w,d,h,mi)
        if h>120 and random.random()<.6: tower(x,y,w*.6,d*.6,h*random.uniform(.08,.18),mi,G+h)
for i in range(4):
    me=bpy.data.meshes.new('c'); me.from_pydata(verts[i],[],faces[i]); uvl=me.uv_layers.new()
    uvl.data.foreach_set('uv',[c for p in uvs[i] for c in p]); me.materials.append(mats[i])
    sc.collection.objects.link(bpy.data.objects.new('city%d'%i,me))
def plane(z,m,s=30000,y=-15000):
    me=bpy.data.meshes.new('g'); me.from_pydata([(-s,y-s,z),(s,y-s,z),(s,y+s,z),(-s,y+s,z)],[],[(0,1,2,3)]); me.materials.append(m); sc.collection.objects.link(bpy.data.objects.new('g',me))
# ground: dark, with street light along the avenues
g=bpy.data.materials.new('g'); g.use_nodes=True; n=g.node_tree.nodes; l=g.node_tree.links; b=n['Principled BSDF']; b.inputs['Base Color'].default_value=(.02,.022,.03,1); b.inputs['Roughness'].default_value=.35
tc=n.new('ShaderNodeTexCoord'); vo=n.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=.045; l.new(tc.outputs['Object'],vo.inputs[0])
lt=n.new('ShaderNodeMath'); lt.operation='LESS_THAN'; lt.inputs[1].default_value=.10; l.new(vo.outputs[0],lt.inputs[0]); mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=9; l.new(lt.outputs[0],mu.inputs[0])
b.inputs['Emission Color'].default_value=(1,.55,.22,1); l.new(mu.outputs[0],b.inputs['Emission Strength']); plane(G,g)
wm=bpy.data.materials.new('w'); wm.use_nodes=True; b=wm.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.01,.015,.02,1); b.inputs['Roughness'].default_value=.12
me=bpy.data.meshes.new('riv'); me.from_pydata([(-6000,-3000-20,G+.5),(6000,-20,G+.5),(6000,-250,G+.5),(-6000,-3250,G+.5)],[],[(0,1,2,3)]); me.materials.append(wm); sc.collection.objects.link(bpy.data.objects.new('r',me))
# sky: afterglow low in the west (right hand looking south), blue above
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; bg=n['Background']
tc=n.new('ShaderNodeTexCoord'); s=n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Generated'],s.inputs[0])
def ramp(stops):
    r=n.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
    while len(e)<len(stops): e.new(.5)
    for x,(p,c) in zip(e,stops): x.position=p; x.color=(*c,1)
    return r
warm=ramp([(0,(.62,.24,.10)),(.035,(.80,.36,.16)),(.09,(.62,.36,.27)),(.20,(.25,.25,.34)),(.42,(.075,.12,.24)),(1,(.018,.036,.10))])
cool=ramp([(0,(.17,.13,.17)),(.05,(.22,.17,.22)),(.13,(.15,.16,.26)),(.3,(.07,.11,.22)),(.55,(.035,.065,.16)),(1,(.014,.03,.09))])
l.new(s.outputs[2],warm.inputs[0]); l.new(s.outputs[2],cool.inputs[0])
mp=n.new('ShaderNodeMapRange'); mp.inputs[1].default_value=.75; mp.inputs[2].default_value=-.85; mp.interpolation_type='SMOOTHSTEP'; l.new(s.outputs[0],mp.inputs[0])
mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; l.new(mp.outputs[0],mx.inputs[0]); l.new(cool.outputs[0],mx.inputs[6]); l.new(warm.outputs[0],mx.inputs[7])
l.new(mx.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=.9
# haze
v=bpy.data.materials.new('haze'); v.use_nodes=True; 
cam=bpy.data.cameras.new('c'); cam.type='PANO'; cam.panorama_type='CENTRAL_CYLINDRICAL'
H=math.radians(140); cam.central_cylindrical_range_u_min=-H/2; cam.central_cylindrical_range_u_max=H/2
cam.central_cylindrical_range_v_min=-.555; cam.central_cylindrical_range_v_max=.667; cam.central_cylindrical_radius=1; cam.clip_end=60000
co=bpy.data.objects.new('c',cam); co.location=(5,-1,3); co.rotation_euler=(math.pi/2,0,math.pi); sc.collection.objects.link(co); sc.camera=co
sc.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices()
for d in pr.devices: d.use=True
sc.cycles.device='GPU'; sc.cycles.samples=96; sc.cycles.use_denoising=True; sc.cycles.max_bounces=3
sc.render.resolution_x=W; sc.render.resolution_y=W//2; sc.render.resolution_percentage=100
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.9
# distance haze through mist pass
sc.view_layers[0].use_pass_mist=True; sc.world.mist_settings.start=600; sc.world.mist_settings.depth=6500; sc.world.mist_settings.falloff='LINEAR'
sc.render.image_settings.file_format='PNG'; sc.render.filepath=out
bpy.ops.render.render(write_still=True)
