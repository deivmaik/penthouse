# Bakes the light of the Cycles scene onto the points of the model and writes view/scene.bin + scene.json for the walk-in page
import bpy,bmesh,os,sys,json,math,numpy as np,time
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sc=bpy.context.scene; t0=time.time(); SP=int(sys.argv[sys.argv.index('--')+1])
FINE={'roof':.3,'floors':.12,'walls':.14,'marble':.12,'rugs':.12,'fire':.12,'slabs':.2}; FLAT={'roof':6,'floors':5,'walls':6,'marble':5,'rugs':4,'slabs':6,'ceilings':6}; SKIP={'city','glass','cameras'}
dg=bpy.context.evaluated_depsgraph_get()
for o in sc.objects:
    for m in o.modifiers:
        if m.type=='SUBSURF': m.render_levels=m.levels=1
dg.update(); parts=[]; glassy=[]
def arrays(me,mw):
    me.transform(mw); n=len(me.vertices); co=np.empty(n*3,'f4'); me.vertices.foreach_get('co',co); L=len(me.loops); vi=np.empty(L,'i4'); me.loops.foreach_get('vertex_index',vi); no=np.empty(L*3,'f4'); me.corner_normals.foreach_get('vector',no)
    uv=np.zeros(L*2,'f4'); u=me.uv_layers.active; u and u.data.foreach_get('uv',uv); P=len(me.polygons); ls=np.empty(P,'i4'); lt=np.empty(P,'i4'); me.polygons.foreach_get('loop_start',ls); me.polygons.foreach_get('loop_total',lt); return co.reshape(-1,3),vi,no.reshape(-1,3),uv.reshape(-1,2),ls,lt
for o in sc.objects:
    if o.type!='MESH': continue
    c=o.users_collection[0].name
    if c=='city': continue
    e=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(e,preserve_all_data_layers=True,depsgraph=dg); mt=o.data.materials[0].name
    if c=='curtains': me.flip_normals() if np.mean([p.normal.y for p in me.polygons])<0 else None # single cloth: take the light of the room side
    bb=np.array([o.matrix_world@v.co for v in me.vertices]); lo,hi=bb.min(0),bb.max(0); st=FINE.get(c,.25 if max(hi-lo)>.5 else 0)
    if c=='facade' or o.name=='roof_top' or o.name=='base_slab': st=0
    if c in('glass',): st=0
    if len(me.polygons)<400 and st and not(c in('flame',)):
        bm=bmesh.new(); bm.from_mesh(me)
        for ax in range(3):
            k=math.ceil((lo[ax]+.02)/st)
            while k*st<hi[ax]-.02:
                p=[0,0,0]; p[ax]=k*st; n=[0,0,0]; n[ax]=1; bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=p,plane_no=n,dist=1e-5); k+=1
        bm.to_mesh(me); bm.free()
    cx,cz=(lo[0]+hi[0])/2,(lo[2]+hi[2])/2; z=0 if cx<10.29 else (1 if cz<3.45 else 2)
    if mt=='marble' and c=='marble': z=0
    parts.append((z,mt,c)+arrays(me,o.matrix_world)); bpy.data.meshes.remove(me)
print('parts',len(parts),'corners',sum(len(p[4]) for p in parts),round(time.time()-t0,1),flush=True)
# one invisible white copy, its corners pulled 8 % into each face and lifted 2 mm, receives the light
sel=[i for i,p in enumerate(parts) if p[1] not in('glass','guard','flame','ember','led','mirror','brass')]
C,N,F0,F1=[],[],[],[]; off=0
for i in sel:
    z,mt,c,co,vi,no,uv,ls,lt=parts[i]; q=co[vi]; pid=np.repeat(np.arange(len(ls)),lt); cen=np.zeros((len(ls),3),'f4'); np.add.at(cen,pid,q); cen/=lt[:,None]; C.append(q+(cen[pid]-q)*.08+no*.002); N.append(no); F0.append(ls+off); F1.append(lt); off+=len(vi)
C=np.concatenate(C); N=np.concatenate(N); F0=np.concatenate(F0); F1=np.concatenate(F1); me=bpy.data.meshes.new('bake'); me.vertices.add(len(C)); me.vertices.foreach_set('co',C.ravel()); me.loops.add(len(C)); me.loops.foreach_set('vertex_index',np.arange(len(C),dtype='i4')); me.polygons.add(len(F0)); me.polygons.foreach_set('loop_start',F0); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(F0),bool)); me.normals_split_custom_set(N)
w=bpy.data.materials.new('white'); w.use_nodes=True; w.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.8,.8,.8,1); w.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0; me.materials.append(w)
ca=me.color_attributes.new('light','FLOAT_COLOR','CORNER'); me.color_attributes.active_color=ca; b=bpy.data.objects.new('bake',me); sc.collection.objects.link(b)
for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission','visible_volume_scatter','visible_shadow'): setattr(b,a,False)
sc.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
for d in p.devices: d.use=d.type=='METAL'
k=sc.cycles; k.device='GPU'; k.samples=SP; k.max_bounces=6; k.diffuse_bounces=5; k.transparent_max_bounces=12; k.sample_clamp_indirect=4; k.caustics_reflective=False; k.caustics_refractive=False; k.use_adaptive_sampling=False
bpy.ops.object.select_all(action='DESELECT'); b.select_set(True); bpy.context.view_layer.objects.active=b; sc.render.bake.target='VERTEX_COLORS'; sc.render.bake.use_clear=True; sc.render.bake.margin=0
bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},target='VERTEX_COLORS',use_clear=True); print('baked',round(time.time()-t0,1),flush=True)
col=np.empty(len(C)*4,'f4'); ca=me.color_attributes['light']; ca.data.foreach_get('color',col); col=col.reshape(-1,4)[:,:3]; print('light mean',col.mean(0),'max',np.percentile(col,99.9),'zero',(col.sum(1)<1e-5).mean()); at=0; L={}
for i in sel: n=len(parts[i][4]); L[i]=col[at:at+n]; at+=n
# weld: average the light of corners that share a point and a direction, then join by zone and material
import collections; G=collections.defaultdict(list)
for i,p in enumerate(parts):
    z,mt,c,co,vi,no,uv,ls,lt=p; l=L.get(i); l=np.zeros((len(vi),3),'f4') if l is None else l
    key=np.c_[vi,np.round(no*6).astype('i4')]; _,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel(); s=np.zeros((inv.max()+1,3)); np.add.at(s,inv,l); ct=np.bincount(inv); l=(s/ct[:,None])[inv].astype('f4')
    if c in FLAT: # large plain faces: even out what is left of the grain, only between points of one face direction
        a=np.arange(len(vi)); nx=a+1; e=ls+lt-1; nx[e]=ls; A=np.r_[inv,inv[nx]]; B=np.r_[inv[nx],inv]; k=A!=B; A,B=A[k],B[k]; q=np.zeros((len(ct),3)); q[inv]=l; dg_=np.maximum(np.bincount(A,minlength=len(ct)),1)[:,None]
        for _ in range(FLAT[c]):
            s=np.zeros_like(q); r=np.log(q+.01).mean(1); wt=np.exp(-((r[A]-r[B])/.45)**2)[:,None]; np.add.at(s,A,(q[B]-q[A])*wt); q=q+.6*s/dg_
        l=q[inv].astype('f4')
    tri=[]; 
    for j in range(3,lt.max()+1):
        q=ls[lt>=j]; tri.append(np.c_[q,q+j-2,q+j-1])
    G[(z,mt)].append((co[vi],no,uv,l,np.concatenate(tri)))
out=bytearray(); meta=[]; tot=0
def put(a):
    while len(out)%4: out.append(0)
    o=len(out); out.extend(a.tobytes()); return o
for (z,mt),g in sorted(G.items()):
    co=np.concatenate([x[0] for x in g]); no=np.concatenate([x[1] for x in g]); uv=np.concatenate([x[2] for x in g]); l=np.concatenate([x[3] for x in g]); o=0; T=[]
    for x in g: T.append(x[4]+o); o+=len(x[0])
    T=np.concatenate(T); lo,hi=co.min(0),co.max(0); sp=np.maximum(hi-lo,1e-4); u0=np.floor(uv.min(0)); us=max((uv-u0).max(),1e-4)
    P=np.round((co-lo)/sp*65535).astype('u2'); Nq=np.round(no*127).astype('i1'); Uq=np.round((uv-u0)/us*65535).astype('u2'); Lq=np.round(np.sqrt(np.clip(l,0,9)/9)*65535).astype('u2')
    rec=np.zeros(len(P),dtype=[('p','u2',3),('n','i1',3),('u','u2',2),('l','u2',3)]); rec['p']=P; rec['n']=Nq; rec['u']=Uq; rec['l']=Lq//64*64
    un,ix,inv=np.unique(rec,return_index=True,return_inverse=True); T=inv.ravel()[T].astype('u4'); tot+=len(un)
    pad=lambda a,t: np.c_[a,np.zeros(len(a),t)].astype(t)
    meta.append(dict(zone=int(z),mat=mt,n=len(un),lo=lo.tolist(),sp=sp.tolist(),u0=u0.tolist(),us=float(us),p=put(pad(un['p'],'u2')),nn=put(pad(un['n'],'i1')),u=put(un['u'].copy()),l=put(pad(un['l'],'u2')),i=put(T),ni=int(T.size)))
mats={}
for m in bpy.data.materials:
    if not m.use_nodes or m.name=='white': continue
    q=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
    if q: im=m.node_tree.nodes.get('BASE'); mats[m.name]=dict(c=list(q.inputs['Base Color'].default_value)[:3],r=q.inputs['Roughness'].default_value,m=q.inputs['Metallic'].default_value,e=[x*q.inputs['Emission Strength'].default_value for x in list(q.inputs['Emission Color'].default_value)[:3]],a=q.inputs['Alpha'].default_value,t=os.path.basename(im.image.filepath) if im else None)
open(W+'/view/scene.bin','wb').write(out); json.dump(dict(meshes=meta,mats=mats),open(W+'/view/scene.json','w')); print('verts',tot,'MB',round(len(out)/1e6,1),'time',round(time.time()-t0,1))
