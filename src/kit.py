# Small modelling kit on top of bpy: everything in metres, UVs in metres / material size.
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix
TEX=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'tex')
MATS={}; COL={}
def collection(n):
    if n not in COL:
        c=bpy.data.collections.new(n); bpy.context.scene.collection.children.link(c); COL[n]=c
    return COL[n]
def mat(name,color=(.8,.8,.8),rough=.5,metal=0,img=None,size=(1,1),emit=None,strength=0,bump=0,bscale=200,coat=0,sheen=0,trans=0,alpha=1,sss=0,bimg=False,hue=None):
    """size: metres covered by one picture (u,v)"""
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']
    b.inputs['Base Color'].default_value=(*color,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    m['size']=size
    if img:
        t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(os.path.join(TEX,img),check_existing=True); l.new(t.outputs[0],b.inputs['Base Color']); t.name='BASE'
        if bimg:
            bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.002; l.new(t.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
    if bump and not bimg:
        tc=n.new('ShaderNodeTexCoord'); no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=bscale; no.inputs['Detail'].default_value=3
        bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.004
        l.new(tc.outputs['Object'],no.inputs[0]); l.new(no.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
    if coat: b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.05
    if sheen: b.inputs['Sheen Weight'].default_value=sheen; b.inputs['Sheen Roughness'].default_value=.5
    if emit: b.inputs['Emission Color'].default_value=(*emit,1); b.inputs['Emission Strength'].default_value=strength
    if trans: b.inputs['Transmission Weight'].default_value=trans; b.inputs['IOR'].default_value=1.45
    if alpha<1: b.inputs['Alpha'].default_value=alpha
    MATS[name]=m; return m
def glass(name,tint=(.93,.96,.95),refl=1.0):
    """thin architectural glass: light passes straight through, reflection by angle"""
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear()
    o=n.new('ShaderNodeOutputMaterial'); mx=n.new('ShaderNodeMixShader'); tr=n.new('ShaderNodeBsdfTransparent'); gl=n.new('ShaderNodeBsdfGlossy'); fr=n.new('ShaderNodeFresnel'); ge=n.new('ShaderNodeNewGeometry'); io=n.new('ShaderNodeMix'); io.inputs[2].default_value=1.42; io.inputs[3].default_value=1/1.42; l.new(ge.outputs['Backfacing'],io.inputs[0]); l.new(io.outputs[0],fr.inputs[0]) # light is not bent here, so the back face must reflect like the front, never as a mirror
    tr.inputs[0].default_value=(*tint,1); gl.inputs['Roughness'].default_value=.015; 
    k=n.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=refl; l.new(fr.outputs[0],k.inputs[0]); l.new(k.outputs[0],mx.inputs[0]); l.new(tr.outputs[0],mx.inputs[1]); l.new(gl.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],o.inputs[0])
    m['size']=(1,1); m['glass']=1; MATS[name]=m; return m
def uvbox(me,m,grain='z',off=(0,0)):
    """box projection. grain: world axis the picture's height follows on faces that hold it"""
    su,sv=m.get('size',(1,1)); uv=me.uv_layers.get('UVMap') or me.uv_layers.new(name='UVMap')
    g='xyz'.index(grain)
    for p in me.polygons:
        ax=max(range(3),key=lambda i:abs(p.normal[i])); axes=[i for i in range(3) if i!=ax]
        v=g if g in axes else axes[1]; u=[a for a in axes if a!=v][0]
        for li in p.loop_indices:
            c=me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv=((c[u]+off[0])/su,(c[v]+off[1])/sv)
def add(name,me,m,col='misc',smooth=False,grain='z',uv=True,off=(0,0)):
    if isinstance(m,str): m=MATS[m]
    me.materials.append(m)
    if uv: uvbox(me,m,grain,off)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(name,me); collection(col).objects.link(o); return o
def _bev(bm,w,seg):
    if w>0: bmesh.ops.bevel(bm,geom=list(bm.edges),offset=w,segments=seg,profile=.5,affect='EDGES',clamp_overlap=True)
def box(name,x0,y0,z0,x1,y1,z1,m,col='misc',bevel=0,seg=2,grain='z',off=(0,0),smooth=None):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=Vector(((x0+x1)/2+v.co.x*(x1-x0),(y0+y1)/2+v.co.y*(y1-y0),(z0+z1)/2+v.co.z*(z1-z0)))
    _bev(bm,bevel,seg); me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o=add(name,me,m,col,(bevel>0) if smooth is None else smooth,grain,off=off)
    if bevel>0: wn=o.modifiers.new('wn','WEIGHTED_NORMAL'); wn.keep_sharp=True
    return o
def cyl(name,x,y,z0,z1,r,m,col='misc',seg=48,r2=None,bevel=0):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=z1-z0)
    for v in bm.verts: v.co+=Vector((x,y,(z0+z1)/2))
    if bevel: bmesh.ops.bevel(bm,geom=[e for e in bm.edges if len(e.link_faces)==2 and any(len(f.verts)>4 for f in e.link_faces)],offset=bevel,segments=3,profile=.5,affect='EDGES')
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o=add(name,me,m,col,True); o.modifiers.new('es','EDGE_SPLIT').split_angle=math.radians(40); return o
def lathe(name,x,y,z,prof,m,col='misc',seg=64,sx=1,sy=1):
    bm=bmesh.new(); rings=[[bm.verts.new((x+r*sx*math.cos(2*math.pi*i/seg),y+r*sy*math.sin(2*math.pi*i/seg),z+h)) for i in range(seg)] for r,h in prof]
    for a,b in zip(rings,rings[1:]):
        for i in range(seg): bm.faces.new((a[i],a[(i+1)%seg],b[(i+1)%seg],b[i]))
    if prof[0][0]>1e-4: bm.faces.new(rings[0][::-1])
    if prof[-1][0]>1e-4: bm.faces.new(rings[-1])
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o=add(name,me,m,col,True); o.modifiers.new('es','EDGE_SPLIT').split_angle=math.radians(50); return o
def tube(name,pts,r,m,col='misc',seg=10,closed=False):
    pts=[Vector(p) for p in pts]; bm=bmesh.new(); rings=[]; n=len(pts); up=None
    for i,p in enumerate(pts):
        a=pts[i-1] if (i or closed) else p; b=pts[(i+1)%n] if (i<n-1 or closed) else p; t=(b-a).normalized()
        if up is None: up=Vector((0,0,1)) if abs(t.z)<.9 else Vector((1,0,0))
        s=t.cross(up).normalized(); up=s.cross(t).normalized()
        rings.append([bm.verts.new(p+r*(math.cos(2*math.pi*k/seg)*s+math.sin(2*math.pi*k/seg)*up)) for k in range(seg)])
    for i in range(n if closed else n-1):
        A,B=rings[i],rings[(i+1)%n]
        for k in range(seg): bm.faces.new((A[k],A[(k+1)%seg],B[(k+1)%seg],B[k]))
    if not closed: bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); return add(name,me,m,col,True)
def prism(name,poly,z0,z1,m,col='misc',bevel=0,grain='x',smooth=False):
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new((x,y,z0)) for x,y in poly]); r=bmesh.ops.extrude_face_region(bm,geom=[f])
    for v in [g for g in r['geom'] if isinstance(g,bmesh.types.BMVert)]: v.co.z=z1
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); _b=[e for e in bm.edges if abs(e.verts[0].co.z-e.verts[1].co.z)<1e-6]
    if bevel: bmesh.ops.bevel(bm,geom=_b,offset=bevel,segments=2,profile=.5,affect='EDGES')
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o=add(name,me,m,col,smooth,grain)
    if smooth: o.modifiers.new('es','EDGE_SPLIT').split_angle=math.radians(35)
    return o
def cushion(name,cx,cy,cz,sx,sy,sz,m,col='misc',puff=.03,round_=.09,rot=(0,0,0),seed=0,wrinkle=.006,res=22):
    """an upholstered block: rounded edges, crowned faces, slight creases, a seam-soft outline"""
    from mathutils import noise
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=2); bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=res,use_grid_fill=True)
    h=Vector((sx/2,sy/2,sz/2)); rr=min(round_,*(h*.98)); sd=Vector((seed*3.1,seed*7.7,seed*1.3))
    for v in bm.verts:
        q=v.co.copy(); p=Vector((q.x*h.x,q.y*h.y,q.z*h.z)); core=Vector([max(-h[i]+rr,min(h[i]-rr,p[i])) for i in range(3)]); d=p-core
        if d.length>1e-6: p=core+d.normalized()*rr
        c=[(1-q[i]**2) for i in range(3)]; ax=max(range(3),key=lambda i:abs(q[i])); o=[i for i in range(3) if i!=ax]
        p[ax]+=math.copysign(puff*(c[o[0]]*c[o[1]])**.6,q[ax]); w=noise.noise(p*4.2+sd)*wrinkle+noise.noise(p*11+sd)*wrinkle*.45; p+=Vector(q).normalized()*w; v.co=p
    M=Matrix.Translation((cx,cy,cz))@(Matrix.Rotation(rot[2],4,'Z')@Matrix.Rotation(rot[1],4,'Y')@Matrix.Rotation(rot[0],4,'X')); 
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); mm=MATS[m] if isinstance(m,str) else m; me.materials.append(mm); uvbox(me,mm); me.transform(M); me.update()
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new(name,me); collection(col).objects.link(o); return o
def curtain(name,x0,y0,x1,y1,z0,z1,m,col='misc',fold=.11,amp=.045,seed=0,gather=.75):
    """hanging cloth between two points in plan, folds deeper and freer toward the hem"""
    from mathutils import noise
    L=math.hypot(x1-x0,y1-y0); n=max(24,int(L/fold*14)); nz=26; dx,dy=(x1-x0)/L,(y1-y0)/L; bm=bmesh.new(); g=[]
    for j in range(nz+1):
        t=j/nz; row=[]
        for i in range(n+1):
            s=i/n; ph=2*math.pi*(s*L/fold)+1.1*noise.noise(Vector((s*L*2.2,t*1.3,seed)))*(.4+t); a=amp*(.75+.45*noise.noise(Vector((s*L*3.1,seed*5,1+t*.6))))*(gather+(1-gather)*t*1.6)
            o=a*math.sin(ph)+.25*a*math.sin(2*ph+1); u=s*L+.22*a*math.sin(2*ph)
            row.append(bm.verts.new((x0+dx*u-dy*o,y0+dy*u+dx*o,z1+(z0-z1)*t)))
        g.append(row)
    for a,b in zip(g,g[1:]):
        for i in range(n): bm.faces.new((a[i],b[i],b[i+1],a[i+1]))
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); return add(name,me,m,col,True)
def rot_about(objs,x,y,deg):
    M=Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(deg),4,'Z')@Matrix.Translation((-x,-y,0))
    for o in objs: o.data.transform(M); o.data.update()
def light_area(name,loc,size,energy,color,rot=(0,0,0),sy=None,col='lights'):
    d=bpy.data.lights.new(name,'AREA'); d.energy=energy; d.color=color; d.size=size; 
    if sy: d.shape='RECTANGLE'; d.size_y=sy
    o=bpy.data.objects.new(name,d); o.location=loc; o.rotation_euler=rot; o.visible_camera=False; o.visible_glossy=False; collection(col).objects.link(o); return o
def light_point(name,loc,energy,color,r=.05,col='lights'):
    d=bpy.data.lights.new(name,'POINT'); d.energy=energy; d.color=color; d.shadow_soft_size=r; o=bpy.data.objects.new(name,d); o.location=loc; o.visible_camera=False; o.visible_glossy=False; collection(col).objects.link(o); return o
def light_spot(name,loc,target,energy,color,ang=50,blend=.6,r=.04,col='lights'):
    d=bpy.data.lights.new(name,'SPOT'); d.energy=energy; d.color=color; d.spot_size=math.radians(ang); d.spot_blend=blend; d.shadow_soft_size=r; o=bpy.data.objects.new(name,d); o.location=loc
    o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; o.visible_glossy=False; collection(col).objects.link(o); return o
def wall_pieces(rect,floor_z,h,ops):
    """a wall box with its openings taken out, as plain boxes; ops: (a,b,z0,z1) along its long side"""
    x0,y0,x1,y1=rect; alongx=(x1-x0)>(y1-y0); a0,a1=(x0,x1) if alongx else (y0,y1); out=[]; c=a0
    mk=lambda s,e,za,zb: out.append(((s,y0,za,e,y1,zb) if alongx else (x0,s,za,x1,e,zb)))
    for a,b,za,zb in sorted(ops):
        if a>c+1e-6: mk(c,a,floor_z,floor_z+h)
        if za>1e-6: mk(a,b,floor_z,floor_z+za)
        if zb<h-1e-6: mk(a,b,floor_z+zb,floor_z+h)
        c=b
    if a1>c+1e-6: mk(c,a1,floor_z,floor_z+h)
    return out

def pillow(name,cx,cy,cz,w,h,t,m,col='misc',rot=(0,0,0),seed=0,n=44):
    """a filled pillow: two skins sewn along a seam, corners drawn in, creases that run from them. Thin axis is x"""
    from mathutils import noise
    bm=bmesh.new(); S=[]; sd=Vector((seed*5.3,seed*2.1,seed*9.7))
    for side in(1,-1):
        g=[]
        for i in range(n+1):
            row=[]
            for j in range(n+1):
                u=-1+2*i/n; v=-1+2*j/n; pin=1-.075*(1-v*v)*abs(u)**3*1.0; pjn=1-.075*(1-u*u)*abs(v)**3; y=u*w/2*pin; z=v*h/2*pjn
                e=max(0,(1-abs(u)**2.6))**.55*max(0,(1-abs(v)**2.6))**.55; dep=1-.16*math.exp(-((u-.1)**2+(v-.15)**2)*3.2); x=side*t/2*e*dep
                a=math.atan2(abs(v)-1.05,abs(u)-1.05); r=math.hypot(abs(u)-1,abs(v)-1); cr=math.sin(a*15+noise.noise(Vector((u*2,v*2,side))+sd)*3)*.010*math.exp(-r*2.1)*min(1,e*2.4)
                wr=(noise.noise(Vector((y*7,z*5,side*3))+sd)*.016+noise.noise(Vector((y*19,z*14,side))+sd)*.006)*min(1,e*1.6); z-=.03*h*(1-v)*.5*e; row.append(bm.verts.new((x+side*(cr+wr),y,z)))
            g.append(row)
        for a,b in zip(g,g[1:]):
            for j in range(n): bm.faces.new((a[j],b[j],b[j+1],a[j+1]) if side>0 else (a[j],a[j+1],b[j+1],b[j]))
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); (bm.calc_volume(signed=True)<0 and bmesh.ops.reverse_faces(bm,faces=bm.faces)); me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); mm=MATS[m]; me.materials.append(mm); uvbox(me,mm)
    me.transform(Matrix.Translation((cx,cy,cz))@(Matrix.Rotation(rot[2],4,'Z')@Matrix.Rotation(rot[1],4,'Y')@Matrix.Rotation(rot[0],4,'X'))); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new(name,me); collection(col).objects.link(o); return o
CLOTH=None
def fallen(name,m,col,th,seed=0):
    """cloth that fell in cloth.py"""
    import numpy as np; global CLOTH
    if CLOTH is None: CLOTH=dict(np.load(os.path.join(TEX,'cloth.npz')))
    me=bpy.data.meshes.new(name); me.from_pydata(CLOTH[name+'_v'].tolist(),[],CLOTH[name+'_f'].tolist()); o=add(name,me,m,col,True)
    from mathutils import noise
    A={'duvet':(.013,1),'bedthrow':(.007,1.3),'sofathrow':(.007,1.4)}[name]
    for v in me.vertices: # pressed-in creases of used cloth, sharper along their crest
        p=v.co*A[1]; w=Vector((noise.noise(p*2.1),noise.noise(p*2.1+Vector((9,2,5))),0))*.5; q=1-abs(noise.noise(Vector((p.x*3.2,p.y*5.0,p.z*3.5))+w)); r=1-abs(noise.noise(Vector((p.x*8.5,p.y*6.5,p.z*7))+w*2)); v.co+=v.normal*A[0]*((q**5)*1.0+(r**6)*.45-.5)
    if name=='sofathrow': # hangs in soft folds that open toward the hem, gathered a little at the top
        xm=5.41
        for v in me.vertices:
            x,y,z=v.co; t=max(0,min(1,(.50-z)/.44)); hang=1 if y>7.2 else 0; n1=noise.noise(Vector((x*3,1,z*1.5)))
            v.co.x=xm+(x-xm)*(.80+.10*t*hang)+.02*n1; w=math.sin((x-5.1)*44+2.2*n1+.6*t); w2=math.sin((x-5.1)*21+1.3)
            if hang: v.co.y+=.012+(.006+.024*t)*(w*.7+w2*.5+.6); v.co.z+=.022*t*noise.noise(Vector((x*7,3,0)))
            v.co.z+=(1-hang)*.009*(w*.6+w2*.5+.5)
    me.update()
    so=o.modifiers.new('so','SOLIDIFY'); so.thickness=th; so.offset=0; ss=o.modifiers.new('ss','SUBSURF'); ss.levels=1; ss.render_levels=2; return o
def soft_flame(m):
    """fire: glows from the inside, melts away at the edges, orange below and yellow above"""
    n=m.node_tree.nodes; l=m.node_tree.links; o=next(q for q in n if q.type=='OUTPUT_MATERIAL'); g=n.new('ShaderNodeNewGeometry'); s=n.new('ShaderNodeSeparateXYZ'); r=n.new('ShaderNodeMapRange'); r.inputs[1].default_value=.56; r.inputs[2].default_value=.90; ra=n.new('ShaderNodeValToRGB'); e=ra.color_ramp.elements
    e[0].color=(.55,.07,.006,1); e[1].position=.85; e[1].color=(1,.20,.018,1); q=e.new(.35); q.color=(1,.42,.075,1); em=n.new('ShaderNodeEmission'); em.inputs[1].default_value=2.3; tr=n.new('ShaderNodeBsdfTransparent'); mx=n.new('ShaderNodeMixShader'); lw=n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; pw=n.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=.42
    l.new(g.outputs['Position'],s.inputs[0]); l.new(s.outputs[2],r.inputs[0]); l.new(r.outputs[0],ra.inputs[0]); l.new(ra.outputs[0],em.inputs[0]); l.new(lw.outputs['Facing'],pw.inputs[0]); hi=n.new('ShaderNodeMath'); hi.operation='MULTIPLY_ADD'; hi.inputs[1].default_value=.42; hi.inputs[2].default_value=.30; hi.use_clamp=True; l.new(r.outputs[0],hi.inputs[0]); mm=n.new('ShaderNodeMath'); mm.operation='ADD'; mm.use_clamp=True; l.new(pw.outputs[0],mm.inputs[0]); l.new(hi.outputs[0],mm.inputs[1]); l.new(mm.outputs[0],mx.inputs[0]); l.new(em.outputs[0],mx.inputs[1]); l.new(tr.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],o.inputs[0])
def veined_glow(m,a=.95):
    """alabaster lit from within: the stone picture tints the light"""
    n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']; t=n['BASE']; h=n.new('ShaderNodeBrightContrast'); h.inputs[2].default_value=1.9; mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=a; c=b.inputs['Emission Color'].default_value[:]; A=[i for i in mx.inputs if i.type=='RGBA']; A[0].default_value=c; l.new(t.outputs[0],h.inputs[0]); l.new(h.outputs[0],A[1]); l.new([q for q in mx.outputs if q.type=='RGBA'][0],b.inputs['Emission Color'])
def flame(name,x,y,z,h,w,m,col,seed):
    from mathutils import noise
    bm=bmesh.new(); R=[]; N=14
    for j in range(15):
        t=j/14; r=w*(.55+1.0*t if t<.22 else .77*(1-(t-.22)/.78)**1.15)*(1+.25*noise.noise(Vector((t*4,seed,0)))); dx=.05*t*noise.noise(Vector((t*2.2,seed,3))); dy=.12*h/.3*t*noise.noise(Vector((t*2.6,seed,7))); R.append([bm.verts.new((x+dx+r*.6*math.cos(6.2832*k/N),y+dy+r*1.5*math.sin(6.2832*k/N),z+h*t)) for k in range(N)])
    for a,b in zip(R,R[1:]):
        for k in range(N): bm.faces.new((a[k],a[(k+1)%N],b[(k+1)%N],b[k]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); return add(name,me,m,col,True)
