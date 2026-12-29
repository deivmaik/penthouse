# Lets the duvet and the two throws fall as real cloth. Writes tex/cloth.npz, which model.py picks up
import sys,bpy,bmesh,os,math,random,numpy as np,time
from mathutils import noise,Vector
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); U=3.6; out={}; t0=time.time()
def reset(): bpy.ops.wm.read_factory_settings(use_empty=True)
def solid(x0,x1,y0,y1,z0,z1,b=.05):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=Vector(((x0+x1)/2+v.co.x*(x1-x0),(y0+y1)/2+v.co.y*(y1-y0),(z0+z1)/2+v.co.z*(z1-z0)))
    if b: bmesh.ops.bevel(bm,geom=list(bm.edges),offset=b,segments=4,profile=.5,affect='EDGES')
    me=bpy.data.meshes.new('c'); bm.to_mesh(me); bm.free(); return coll(me)
def coll(me,th=.006):
    o=bpy.data.objects.new('c',me); bpy.context.scene.collection.objects.link(o); m=o.modifiers.new('c','COLLISION'); o.collision.thickness_outer=th; o.collision.cloth_friction=18; return o
def drop(name,x0,x1,y0,y1,z,n,frames,bend,mass,shrink,keep=None,seed=0):
    nx=max(8,round((x1-x0)/n)); ny=round((y1-y0)/n); v=[]
    for i in range(nx+1):
        for j in range(ny+1): x=x0+(x1-x0)*i/nx; y=y0+(y1-y0)*j/ny; v.append((x,y,z+.03*noise.noise(Vector((x*3+seed,y*3,1)))+.012*noise.noise(Vector((x*9,y*9+seed,4)))))
    f=[(i*(ny+1)+j,(i+1)*(ny+1)+j,(i+1)*(ny+1)+j+1,i*(ny+1)+j+1) for i in range(nx) for j in range(ny)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=bpy.data.objects.new(name,me); sc=bpy.context.scene; sc.collection.objects.link(o); m=o.modifiers.new('cl','CLOTH'); s=m.settings
    s.quality=8; s.mass=mass; s.tension_stiffness=s.compression_stiffness=12; s.shear_stiffness=5; s.bending_stiffness=bend; s.tension_damping=s.compression_damping=8; s.shear_damping=6; s.air_damping=1.6; s.shrink_min=shrink
    if keep: g=o.vertex_groups.new(name='pin'); g.add([k for k,q in enumerate(v) if keep(q)],1,'REPLACE'); s.vertex_group_mass='pin'; s.pin_stiffness=.4
    c=m.collision_settings; c.collision_quality=4; c.distance_min=.006; c.use_self_collision=True; c.self_distance_min=.006; m.point_cache.frame_start=1; m.point_cache.frame_end=frames; sc.frame_end=frames
    for k in range(1,frames+1): sc.frame_set(k)
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); q=bpy.data.meshes.new_from_object(e); a=np.array([p.co[:] for p in q.vertices]); out[name+'_v']=a; out[name+'_f']=np.array(f); print(name,len(a),'z',a[:,2].min().round(3),a[:,2].max().round(3),round(time.time()-t0,1),flush=True); bpy.data.objects.remove(o); return q
want=sys.argv[sys.argv.index('--')+1:] or ['bed','sofa']
if 'bed' in want:
  reset(); solid(10.45,12.61,2.29,4.31,U+.10,U+.33,.03); solid(10.47,12.53,2.34,4.26,U+.30,U+.555,.07); solid(9,15,1,6,U-.2,U+.03,0)
  d=drop('duvet',11.12,12.98,1.93,4.67,U+.62,.021,75,1.6,.35,-.06); coll(d,.030)
  drop('bedthrow',11.92,12.44,1.86,4.74,U+.68,.022,70,.5,.3,-.05,seed=3)
if 'sofa' in want:
  reset(); solid(5.0,6.1,3.1,7.3,.12,.29,.04); solid(5.0,5.88,3.4,7.05,.25,.435,.05); solid(5.005,6.055,7.02,7.30,.20,.49,.085); solid(5.86,6.1,3.1,7.3,.2,.67,.08); solid(4,8,2,9,-.2,.03,0)
  drop('sofathrow',5.10,5.72,6.52,7.70,.53,.02,48,.35,.3,-.05,keep=lambda q:q[1]<6.66,seed=7)
p=W+'/tex/cloth.npz'; out={**(dict(np.load(p)) if os.path.exists(p) else {}),**out}
np.savez_compressed(W+'/tex/cloth.npz',**out)
