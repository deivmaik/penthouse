# The penthouse, built from spec.py. Run in Blender; saves out/penthouse.blend
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from kit import *; import spec as S
random.seed(4); U=S.LEVEL['upper']; R=S.ROOF_CEIL
BRASS_C=(.62,.44,.22)
mat('walnut',img='walnut.jpg',size=(4.8,4.8),rough=.42,bump=.12,bimg=True); mat('walnut_floor',img='walnut_floor.jpg',size=(4.8,4.8),rough=.38,bump=.15,bimg=True)
mat('marble',img='marble.jpg',size=(8.8,7.0),rough=.16); mat('limestone',img='limestone.jpg',size=(2.4,2.4),rough=.24); mat('tread',img='tread.jpg',size=(2.6,2.6),rough=.38)
mat('blackstone',img='blackstone.jpg',size=(4,4),rough=.22); mat('tubstone',img='tubstone.jpg',size=(2.2,2.2),rough=.48,bump=.08); mat('boucle',img='boucle.jpg',size=(.42,.42),rough=.95,bump=.6,bscale=170,sheen=.3)
mat('linen',img='linen.jpg',size=(.5,.5),rough=.92,sheen=.25,bump=.12,bscale=500); mat('rug',img='rug.jpg',size=(1.1,1.1),rough=1,bump=.7,bscale=130,sheen=.25); mat('wool',img='wool.jpg',size=(.4,.4),rough=.95,bump=.4,bscale=260,sheen=.3)
mat('bedding',color=(.80,.76,.69),rough=.9,sheen=.2,bump=.1,bscale=60); mat('throw',color=(.33,.23,.16),rough=.95,sheen=.35,bump=.5,bscale=220)
mat('plaster',color=(.70,.655,.59),rough=.9,bump=.03,bscale=30); mat('ceiling',color=(.76,.73,.68),rough=.95); mat('brass',color=BRASS_C,rough=.30,metal=1); mat('bronze',color=(.045,.037,.030),rough=.42,metal=.75)
mat('piano',color=(.006,.006,.007),rough=.10,coat=1); mat('ivory',color=(.82,.79,.72),rough=.3); mat('gold_iron',color=(.42,.29,.12),rough=.38,metal=.9); mat('sound',color=(.42,.24,.10),rough=.4)
mat('leather',color=(.13,.065,.035),rough=.42,bump=.15,bscale=300); mat('black',color=(.012,.012,.013),rough=.6); mat('ceramic',color=(.78,.76,.72),rough=.18); mat('clay',color=(.20,.15,.115),rough=.75,bump=.15,bscale=70)
mat('leaf',color=(.035,.06,.022),rough=.55); mat('twig',color=(.10,.065,.04),rough=.8); mat('mirror',color=(.86,.86,.85),rough=.02,metal=1); mat('concrete',color=(.33,.32,.31),rough=.9)
mat('alabaster',img='tubstone.jpg',size=(.7,.7),rough=.45,emit=(1,.66,.36),strength=1.15); mat('shade',color=(.9,.78,.6),rough=.9,emit=(1,.62,.32),strength=3.2); mat('led',color=(1,.8,.55),emit=(1,.66,.38),strength=2.6)
mat('flame',color=(1,.4,.08),emit=(1,.30,.055),strength=13); mat('ember',color=(.12,.05,.03),emit=(1,.20,.02),strength=.55); mat('sheer',color=(.80,.76,.70),rough=.95,alpha=.42); mat('gravel',color=(.22,.21,.20),rough=1)
soft_flame(MATS['flame']); veined_glow(MATS['alabaster'])
for i,c in enumerate([(.42,.37,.29),(.12,.10,.085),(.27,.13,.08),(.50,.46,.38),(.10,.13,.14),(.33,.24,.15)]): mat('book%d'%i,color=c,rough=.8)
glass('glass',refl=1.7); glass('guard',tint=(.95,.975,.965),refl=.22)
# ---------- shell
def ops(f,w): return [(a,b,z0,z1) for i,ff,ww,a,b,z0,z1,k,s in S.OPENINGS if ff==f and ww==w]
OUT=.04
for f,z in S.LEVEL.items():
    for w,x0,y0,x1,y1 in S.WALLS[f]:
        full = w in('w_west','w_north','w_east','w_stair','p_esc','p_lift','p_hall')
        h=(U if full else S.LOW_CEIL) if f=='lower' else R-U; o=ops(f,w)
        if w=='w_west' and f=='lower': o=o+[(S.FIRE['y0'],S.FIRE['y1'],S.FIRE['z0'],S.FIRE['z1'])]
        for i,p in enumerate(wall_pieces((x0,y0,x1,y1),z,h,o)): box(f'{f}_{w}_{i}',*p,'walnut' if w=='w_stair' else 'plaster','walls')
        out={'w_west':(-S.EXT-OUT,-S.GL,-S.EXT,12.9),'w_east':(20.5+S.EXT,-S.GL,20.5+S.EXT+OUT,12.9),'w_north':(-S.EXT,12.9,20.5+S.EXT,12.9+OUT)}.get(w)
        if out:
            for i,p in enumerate(wall_pieces(out,z,h,ops(f,w))): box(f'{f}_{w}_clad{i}',*p,'bronze','facade')
fx0,fx1=-S.EXT-OUT,20.5+S.EXT+OUT
box('base_slab',fx0,-S.GL,-S.BASE_T,fx1,12.9+OUT,-.02,'bronze','slabs'); box('floor_lower',0,0,-.02,20.5,12.4,0,'limestone','floors')
for i,r in enumerate([(0,8.8,10,12.4),(10.3,0,20.5,9.0),(10.3,9.0,13.2,12.4),(13.2,9.0,15.35,10.4)]):
    x0,y0,x1,y1=r; box(f'slab_{i}',x0,y0,S.LOW_CEIL,x1,y1,U-.02,'ceiling','slabs'); box(f'floor_upper_{i}',x0,y0,U-.02,x1,y1,U,'walnut_floor','floors',grain='x')
box('bath_floor',16.55,0,U,20.5,6.4,U+.006,'limestone','floors'); box('gallery_edge',0,8.77,S.LOW_CEIL-.0,8.8,8.8,U+.01,'walnut','slabs',grain='x'); box('gallery_edge_brass',0,8.762,S.LOW_CEIL+.02,8.8,8.77,S.LOW_CEIL+.035,'brass','slabs')
box('roof',fx0,-S.GL,R,fx1,12.9+OUT,R+S.ROOF_T,'ceiling','roof'); box('roof_top',fx0+.3,.15,R+S.ROOF_T,fx1-.3,12.64,R+S.ROOF_T+.03,'gravel','roof')
for i,r in enumerate([(fx0,-S.GL-.02,fx1,.15),(fx0,12.64,fx1,12.96),(fx0,-S.GL,fx0+.3,12.9),(fx1-.3,-S.GL,fx1,12.9)]): box(f'parapet{i}',r[0],r[1],R-.02 if i==0 and False else R+.02,r[2],r[3],R+S.ROOF_T+.5,'bronze','roof')
# marble: one wall, 8.8 x 7 m, with the fire cut out of it
F=S.FIRE
for i,p in enumerate(wall_pieces((0,0,S.CLAD,8.8),0,R,[(F['y0'],F['y1'],F['z0'],F['z1'])])): box(f'marble_{i}',*p,'marble','marble')
box('marble_end',0,8.8,0,S.CLAD+.012,8.815,R,'brass','marble')
d=F['depth']; b=.02
box('fire_back',-d-.02,F['y0'],F['z0'],-d,F['y1'],F['z1'],'black','fire'); box('fire_floor',-d,F['y0'],F['z0']-.02,.02,F['y1'],F['z0'],'black','fire'); box('fire_top',-d,F['y0'],F['z1'],.0,F['y1'],F['z1']+.02,'black','fire')
box('fire_s',-d,F['y0']-.02,F['z0'],0,F['y0'],F['z1'],'black','fire'); box('fire_n',-d,F['y1'],F['z0'],0,F['y1']+.02,F['z1'],'black','fire')
for i,q in enumerate([(F['y0']-b,F['z0']-b,F['y1']+b,F['z0']),(F['y0']-b,F['z1'],F['y1']+b,F['z1']+b),(F['y0']-b,F['z0'],F['y0'],F['z1']),(F['y1'],F['z0'],F['y1']+b,F['z1'])]): box(f'fire_trim{i}',.04,q[0],q[1],S.CLAD+.012,q[2],q[3],'brass','fire')
box('burner',-.26,F['y0']+.1,F['z0'],-.14,F['y1']-.1,F['z0']+.035,'ember','fire')
for i in range(120):
    y=F['y0']+.12+i*(F['y1']-F['y0']-.24)/119+random.uniform(-.02,.02); flame(f'flame{i}',-.20+random.uniform(-.05,.05),y,F['z0']+.022,random.uniform(.06,.27)*(.70+.30*math.sin(i*.31+1)),random.uniform(.012,.034),'flame','fire',i)
H=S.HEARTH; box('hearth',0,H['y0'],H['z0'],H['depth'],H['y1'],H['z1'],'blackstone','fire',.006,grain='y'); box('hearth_line',.02,H['y0']+.02,H['z0']-.012,H['depth']-.02,H['y1']-.02,H['z0'],'brass','fire')
# glazing
def pane(n,x0,z0,x1,z1): box(n,x0,-.085,z0,x1,-.073,z1,'glass','glass')
def post(n,x,z0,z1,w=.055): box(n,x-w/2,-.15,z0,x+w/2,.0,z1,'bronze','mullions')
def rail(n,x0,x1,z,h=.055): box(n,x0,-.14,z-h/2,x1,-.01,z+h/2,'bronze','mullions')
M=S.MULLIONS_LIVING
for i,x in enumerate(M): post(f'mul_l{i}',min(max(x,.0275),10-.0275),0,R)
for a,c in zip(M,M[1:]):
    pane(f'pane_l{a}',a,0,c,S.TRANSOM_LIVING); pane(f'pane_u{a}',a,S.TRANSOM_LIVING,c,R)
rail('sill_l',0,10,.03,.06); rail('head_l',0,10,R-.03,.06); rail('transom_l',0,10,S.TRANSOM_LIVING,.05)
for f,mm,z0,z1 in(('lo',S.MULLIONS_EAST_LOWER,0,S.LOW_CEIL),('up',S.MULLIONS_EAST_UPPER,U,R)):
    for i,x in enumerate(mm): post(f'mul_{f}{i}',min(max(x,10.3275),20.4725),z0,z1)
    for a,c in zip(mm,mm[1:]): pane(f'pane_{f}{a}',a,z0,c,z1)
    rail(f'sill_{f}',10.3,20.5,z0+.03,.06); rail(f'head_{f}',10.3,20.5,z1-.03,.06)
box('spandrel',10.0,-S.GL,S.LOW_CEIL,20.5,0,U,'bronze','facade'); box('pier',10.0,-S.GL,0,10.3,0,R,'bronze','facade')
# doors and side windows
for i,f,w,a,b_,z0,z1,k,s in S.OPENINGS:
    r=[q for q in S.WALLS[f] if q[0]==w][0]; z=S.LEVEL[f]; alongx=(r[3]-r[1])>(r[4]-r[2]); mid=((r[2]+r[4])/2 if alongx else (r[1]+r[3])/2)
    def slab(n,a0,b0,za,zb,t,m,c,off=0): 
        q=(a0,mid-t/2+off,za,b0,mid+t/2+off,zb) if alongx else (mid-t/2+off,a0,za,mid+t/2+off,b0,zb); return box(n,*q,m,c)
    if i=='d_dress': # two leaves, each slides into its own side
        m=(a+b_)/2
        for q,(u,v,w) in enumerate(((a+.005,m-.002,m-.07),(m+.002,b_-.005,m+.05))): slab(f'{i}{q}',u,v,z+.005,z+z1-.005,.05,'walnut','doors'); slab(f'{i}_pull{q}',w,w+.02,z+.85,z+1.25,.085,'brass','doors')
    elif k in('door','slide'): slab(i,a+.005,b_-.005,z+.005,z+z1-.005,.05,'walnut','doors'); slab(i+'_pull',b_-.12,b_-.10,z+.85,z+1.25,.085,'brass','doors')
    if k=='lift': slab(i,a,(a+b_)/2-.004,z,z+z1,.05,'brass','doors'); slab(i+'b',(a+b_)/2+.004,b_,z,z+z1,.05,'brass','doors')
    if k=='open':
        th=(r[4]-r[2] if alongx else r[3]-r[1])+.02
        slab(i+'_a',a,a+.02,z,z+z1,th,'bronze','doors'); slab(i+'_b',b_-.02,b_,z,z+z1,th,'bronze','doors'); slab(i+'_t',a,b_,z+z1-.02,z+z1,th,'bronze','doors')
    if k=='window':
        slab(i,a,b_,z+z0,z+z1,.012,'glass','glass'); e=.05
        for n,q in enumerate([(a,a+e,z0,z1),(b_-e,b_,z0,z1),(a,b_,z0,z0+e),(a,b_,z1-e,z1)]): slab(f'{i}_f{n}',q[0],q[1],z+q[2],z+q[3],.10,'bronze','mullions')
# ---------- floating stair
X0,X1=S.STAIR_X
def ty(i): return S.STAIR_Y0+(i-1)*S.GOING
for i in range(1,S.RISERS):
    z=i*S.RISE; box(f'tread_{i:02d}',X0,ty(i),z-S.TREAD_T,X1+.02,ty(i)+S.TREAD,z,'tread','stair',.008,grain='x',off=(i*.37,i*.23))
me=bpy.data.meshes.new('sg'); yb,yt=ty(1)+.05,8.80; zb=lambda y:(y-S.STAIR_Y0)/S.GOING*S.RISE+S.RISE
P=[(yb,zb(yb)-.16),(yt,zb(yt)-.34),(yt,U+S.GUARD_H-.02),(yt-.45,zb(yt-.45)+.88),(yb,zb(yb)+.88)]; x=X0-.012
me.from_pydata([(x-.006,y,z) for y,z in P]+[(x+.006,y,z) for y,z in P],[],[(0,1,2,3,4),(9,8,7,6,5)]+[(i,i+5,(i+1)%5+5,(i+1)%5) for i in range(5)]); add('stair_guard',me,'guard','stair')
tube('stair_rail',[(X0-.012,yb,zb(yb)+.90),(X0-.012,yt-.45,zb(yt-.45)+.90),(X0-.012,yt,U+S.GUARD_H),(X0-.012,8.83,U+S.GUARD_H),(X0-.10,8.84,U+S.GUARD_H)],.019,'brass','stair',14)
tube('wall_rail',[(X1-.07,yb,zb(yb)+.90),(X1-.07,yt-.2,zb(yt-.2)+.90)],.014,'brass','stair',12)
for k in range(5): y=yb+.2+k*1.18; tube(f'wr{k}',[(X1-.07,y,zb(y)+.90),(X1,y,zb(y)+.90)],.007,'brass','stair',8)
box('gal_guard',.06,8.826,U,8.788,8.838,U+S.GUARD_H-.02,'guard','stair'); box('gal_shoe',.05,8.80,U,8.80,8.865,U+.07,'bronze','stair'); tube('gal_rail',[(.05,8.832,U+S.GUARD_H),(8.788,8.832,U+S.GUARD_H)],.019,'brass','stair',14)
for k in range(4): x=.05+k*2.18+2.18/1; 
# ---------- soft and loose furniture, living
def sofa():
    x0,x1=5.0,6.10; y0,y1=3.10,7.30; c='sofa'
    box('sofa_plinth',x0+.10,y0+.12,.02,x1-.08,y1-.12,.12,'bronze',c); cushion('sofa_base',(x0+x1)/2,(y0+y1)/2,.205,x1-x0,y1-y0,.17,'boucle',c,.004,.05,wrinkle=.003)
    for k in range(3): cushion(f'sofa_seat{k}',x0+.41,y0+.30+(k+.5)*1.20,.345,.86,1.195,.17,'boucle',c,.028,.06,seed=k,wrinkle=.008)
    cushion('sofa_back',x1-.14,(y0+y1)/2,.42,.24,y1-y0,.50,'boucle',c,.006,.085,wrinkle=.004)
    for k in range(3): cushion(f'sofa_bc{k}',x1-.35,y0+.30+(k+.5)*1.20,.545,.22,1.14,.36,'boucle',c,.045,.09,(0,.16,0),k+5,.012)
    for k,y in enumerate((y0+.14,y1-.14)): cushion(f'sofa_arm{k}',x0+.53,y,.345,1.05,.27,.28,'boucle',c,.006,.085,seed=k+9,wrinkle=.004)
    for k,(y,m,r,w) in enumerate([(3.66,'throw',.30,.50),(4.06,'linen',.36,.56),(6.70,'linen',.30,.54)]): pillow(f'pillow{k}',x1-.62,y,.655,w,w*.92,.19,m,c,(.10*(-1)**k,r,.12*(-1)**k),k+20)
    fallen('sofathrow','throw',c,.010)
sofa()
def barrel(x,y,z,deg,m,tag,c='chairs'):
    """low lounge chair: wrap-round back, loose round-cornered seat, small swivel base. Faces +y before turning"""
    bm=bmesh.new(); N=40; a0,a1=math.radians(-205),math.radians(25); rows=[]
    for i in range(N+1):
        t=i/N; a=a0+(a1-a0)*t; e=min(t,1-t)*N; top=.70-.17*max(0,1-e/9)**1.5; ro,ri=.42,.31; ca,sa=math.cos(a),math.sin(a); rows.append([bm.verts.new((r*ca,r*sa*.98,h)) for r,h in ((ro-.05,.14),(ro,.20),(ro+.012,.42),(ro,top-.06),(ro-.055,top),(ri,top-.05),(ri-.01,.40),(ri+.02,.16))])
    k=len(rows[0])
    for a,b in zip(rows,rows[1:]):
        for j in range(k): bm.faces.new((a[j],b[j],b[(j+1)%k],a[(j+1)%k]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1][::-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); sh=add(tag+'_shell',me,m,c,True); s=sh.modifiers.new('ss','SUBSURF'); s.levels=1; s.render_levels=2
    st=cushion(tag+'_seat',0,.05,.335,.66,.70,.20,m,c,.035,.10,seed=len(tag),wrinkle=.008); bk=cushion(tag+'_back',0,-.235,.535,.50,.16,.32,m,c,.04,.07,(-.18,0,0),3,.01)
    bs=cyl(tag+'_base',0,0,.0,.02,.24,'brass',c); ps=cyl(tag+'_post',0,0,.02,.16,.05,'brass',c); f=[sh,st,bk,bs,ps]
    for o in f: o.data.transform(Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(deg),4,'Z')); o.data.update()
barrel(2.05,2.10,.021,-14,'linen','chair1'); barrel(3.65,1.95,.021,14,'linen','chair2')
cushion('rug',3.65,4.65,.008,5.10,6.00,.026,'rug','rugs',.001,.012,wrinkle=.0015,res=30)
box('table_a',2.85,4.05,.02,3.85,5.35,.34,'tubstone','tables',.018,3,grain='y'); box('table_b',2.95,5.475,.02,3.75,6.425,.27,'blackstone','tables',.018,3,grain='y')
cyl('side1',2.85,1.85,.46,.48,.20,'brass','tables'); cyl('side1p',2.85,1.85,.04,.46,.018,'brass','tables'); cyl('side1b',2.85,1.85,.02,.041,.14,'brass','tables'); cyl('cup',2.80,1.88,.48,.55,.035,'ceramic','decor')
def books(x,y,z,n,a=0,c='decor',w=.30,d=.23):
    o=[]; 
    for k in range(n): h=random.uniform(.022,.042); s=random.uniform(.86,1); o.append(box(f'bk{x:.1f}{k}',x-w*s/2,y-d*s/2,z,x+w*s/2,y+d*s/2,z+h,f'book{random.randrange(6)}',c,.002)); z+=h
    rot_about(o,x,y,a); return z
z=books(3.20,4.40,.34,3,12); lathe('bowl',3.42,5.02,.34,[(.05,0),(.09,.008),(.17,.05),(.20,.085),(.19,.085),(.15,.045),(.05,.018),(0,.016)],'clay','decor')
lathe('dish',3.35,5.95,.27,[(.06,0),(.16,.02),(.20,.045),(.19,.045),(.14,.025),(0,.012)],'brass','decor')
def branches(x,y,z,n,h,c='decor',spread=.35,leaf=True):
    from mathutils import noise
    for k in range(n):
        a=random.uniform(0,6.28); s=random.uniform(.3,1)*spread; pts=[]
        for j in range(9): t=j/8; pts.append((x+math.cos(a)*s*t**1.6+.03*noise.noise(Vector((k,t*4,0))),y+math.sin(a)*s*t**1.6+.03*noise.noise(Vector((k,t*4,9))),z+h*t*random.uniform(.99,1.01)*(1-.12*s)))
        tube(f'tw{x:.1f}{k}',pts,.004,'twig',c,5)
        if leaf:
            v,f=[],[]
            for j in range(3,9):
                for q in range(9):
                    p=Vector(pts[j])+Vector((random.gauss(0,.045),random.gauss(0,.045),random.gauss(0,.05))); d=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(.2,.6))).normalized(); e=d.cross(Vector((0,0,1))).normalized(); L=random.uniform(.028,.05); b=len(v); v+=[p,p+d*L*.5+e*L*.22,p+d*L,p+d*L*.5-e*L*.22]; f.append((b,b+1,b+2,b+3))
            me=bpy.data.meshes.new('lf'); me.from_pydata(v,[],f); add(f'lf{x:.1f}{k}',me,'leaf',c)
lathe('vase',8.42,3.62,0,[(.12,0),(.17,.05),(.20,.22),(.17,.42),(.09,.55),(.075,.60),(.085,.63),(.07,.63),(.06,.58),(0,.55)],'clay','decor'); branches(8.42,3.62,.58,9,1.15)
# floor lamp beside the second chair
cyl('fl_b',4.72,1.47,0,.025,.15,'brass','lamps'); cyl('fl_p',4.72,1.47,.025,1.42,.011,'brass','lamps'); cyl('fl_s',4.72,1.47,1.30,1.58,.19,'shade','lamps',r2=.155)
# ---------- grand piano: keys at the east end, curved side and open lid to the room
def piano():
    c='piano'; px=lambda t:t; x0,x1,y0,y1=5.90,8.00,.95,2.45
    curve=[(7.52,2.45),(7.30,2.435),(7.12,2.38),(6.98,2.27),(6.88,2.13),(6.78,2.00),(6.64,1.90),(6.46,1.84),(6.28,1.78),(6.12,1.68),(6.00,1.54),(5.93,1.37),(5.90,1.20),(5.92,1.06),(5.99,.97),(6.08,.95)]
    out=[(7.60,y0),(7.60,y1)]+curve; cxy=(6.95,1.6)
    inn=[]; n=len(out)
    for i,(x,y) in enumerate(out):
        a,b=Vector(out[i-1]),Vector(out[(i+1)%n]); p=Vector((x,y)); d1=(p-a).normalized(); d2=(b-p).normalized(); nn=Vector((-(d1+d2).y,(d1+d2).x)).normalized(); k=1/max(.5,nn.dot(Vector((-d1.y,d1.x)))); inn.append(tuple(p+nn*.045*k))
    bm=bmesh.new(); L=[[bm.verts.new((x,y,z)) for x,y in q] for q,z in((out,.60),(out,.955),(inn,.955),(inn,.80))]
    for a,b in zip(L,L[1:]):
        for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    bm.faces.new(L[0][::-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('rim'); bm.to_mesh(me); bm.free(); o=add('piano_rim',me,'piano',c,True); o.modifiers.new('es','EDGE_SPLIT').split_angle=math.radians(35)
    prism('piano_board',inn,.795,.805,'sound',c); 
    pl=[(7.42,1.02),(7.42,2.36)]+[(x+.02,y-.09) for x,y in curve[2:-2]]+[(6.05,1.03)]; prism('piano_plate',pl,.845,.862,'gold_iron',c)
    for i in range(36): t=i/35; ya=1.06+t*1.24; xb=6.02+.0*t if t<.3 else 6.02+(t-.3)*1.35; tube(f'str{i}',[(7.40,ya,.885),(min(xb+.06,7.2),1.05+t*(1.2 if xb>6.9 else .72),.885)],.0016,'brass',c,4)
    box('fallboard',7.40,1.0,.80,7.46,2.40,.955,'piano',c,.004); box('keybed',7.42,y0+.03,.60,8.06,y1-.03,.665,'piano',c,.006); box('cheek1',7.42,y0,.62,8.05,y0+.09,.80,'piano',c,.01); box('cheek2',7.42,y1-.09,.62,8.05,y1,.80,'piano',c,.01)
    for i in range(52): w=(y1-y0-.2)/52; box(f'wk{i}',7.86,y0+.1+i*w+.0008,.665,8.01,y0+.1+(i+1)*w-.0008,.725,'ivory',c)
    for i in range(51):
        if i%7 in(0,2,3,5,6): w=(y1-y0-.2)/52; box(f'bk{i}',7.86,y0+.1+(i+1)*w-.006,.72,7.955,y0+.1+(i+1)*w+.006,.738,'black',c)
    # the case stops behind the keys: fallboard over them, cheeks at both ends, open to the player
    box('fallfront',7.825,y0+.05,.745,7.85,y1-.05,.945,'piano',c,.004)
    for q,(a,b) in enumerate(((y0,y0+.05),(y1-.05,y1))): box(f'cheekup{q}',7.56,a,.78,7.86,b,.955,'piano',c,.006)
    box('deskshelf',7.46,1.0,.93,7.84,2.40,.955,'piano',c,.004); me=bpy.data.meshes.new('md'); me.from_pydata([(7.55,1.25,.955),(7.55,2.15,.955),(7.44,2.10,1.18),(7.44,1.30,1.18)],[],[(0,1,2,3)]); o=add('music',me,'piano',c); o.modifiers.new('s','SOLIDIFY').thickness=.012
    # lid, hinged along the straight side, propped at 38 degrees
    lid=[(7.42,y0),(7.42,y1)]+curve; o=prism('piano_lid',lid,.957,.980,'piano',c,.003); o.data.transform(Matrix.Translation((0,y0,.957))@Matrix.Rotation(math.radians(38),4,'X')@Matrix.Translation((0,-y0,-.957)))
    tube('prop',[(7.10,2.30,.95),(7.10,y0+1.30*math.cos(math.radians(38)),.957+1.30*math.sin(math.radians(38)))],.008,'piano',c,8)
    for x,y in((7.62,1.12),(7.62,2.28),(6.20,1.25)): lathe(f'leg{x}{y}',x,y,.07,[(.035,0),(.045,.05),(.055,.40),(.07,.50),(.075,.535)],'piano',c,24); cyl(f'cast{x}{y}',x,y,0,.075,.026,'brass',c,16)
    for y in(1.66,1.74): tube(f'lyre{y}',[(7.35,y,.62),(7.35,y,.12)],.011,'piano',c,8)
    box('pedalbox',7.29,1.58,.08,7.43,1.82,.14,'piano',c,.01)
    for y in(1.63,1.70,1.77): box(f'ped{y}',7.41,y-.012,.09,7.52,y+.012,.10,'brass',c,.004)
    cushion('pstool',8.42,1.70,.43,.36,.80,.10,'leather',c,.012,.03,wrinkle=.003)
    for x in(8.29,8.55):
        for y in(1.37,2.03): box(f'psl{x}{y}',x-.018,y-.018,0,x+.018,y+.018,.39,'piano',c,.003)
piano()
# the rim's east end is closed by the key slip; open the rim there visually with the keys on top
# ---------- chandelier: nine alabaster discs on brass rods, one spiral
C=S.CHANDELIER; cyl('ch_plate',C['x'],C['y'],R-.03,R,.42,'brass','chandelier')
for k in range(9):
    t=k/8; a=math.radians(k*84+20); r=.28+.52*math.sin(math.pi*(t*.8+.15)); z=C['z0']+.3145+(C['z1']-C['z0']-.569)*t; rad=[.30,.22,.27,.20,.31,.23,.26,.19,.24][k]; x,y=C['x']+r*math.cos(a),C['y']+r*math.sin(a); f=a+.9+.35*k
    o1=lathe(f'ch_disc{k}',0,0,0,[(0,-.016),(rad*.03,-.0161),(rad*.35,-.0175),(rad*.7,-.019),(rad*.96,-.013),(rad,0),(rad*.96,.013),(rad*.7,.019),(rad*.35,.0175),(rad*.03,.0161),(0,.016)],'alabaster','chandelier',56); ring=tube(f'ch_ring{k}',[((rad+.006)*math.cos(q*math.pi/28),(rad+.006)*math.sin(q*math.pi/28),0) for q in range(56)],.0085,'brass','chandelier',8,True)
    T=Matrix.Translation((x,y,z))@Matrix.Rotation(f,4,'Z')@Matrix.Rotation(math.pi/2,4,'X')
    for o in(o1,ring): o.data.transform(T); o.data.update()
    cx,cy=C['x']+.30*math.cos(a),C['y']+.30*math.sin(a); tube(f'ch_rod{k}',[(x,y,z+rad+.006),(cx+(x-cx)*.55,cy+(y-cy)*.55,z+rad+(R-z-rad)*.5),(cx,cy,R-.03)],.0045,'brass','chandelier',8); light_point(f'ch_l{k}',(x,y,z),16*rad/.25,(1,.70,.42),rad*.8)
# ---------- curtains in the double height
curtain('cur_w',.10,.17,.95,.17,.015,R-.02,'linen','curtains',.115,.05,1); curtain('cur_e',9.15,.17,9.93,.17,.015,R-.02,'linen','curtains',.115,.05,2)
# ---------- library under the gallery and study shelves above
def shelves(n,x0,x1,z0,z1,bays,rows,c='library',y1=12.4,d=.38,gap=None):
    box(n+'_back',x0,y1-.02,z0,x1,y1,z1,'walnut',c); w=(x1-x0)/bays
    for i in range(bays+1): xx=x0+i*w; box(f'{n}_v{i}',max(x0,xx-.015),y1-d,z0,min(x1,xx+.015),y1-.02,z1,'walnut',c)
    for j in range(rows+1):
        zz=z0+(z1-z0)*j/rows; box(f'{n}_h{j}',x0,y1-d,max(z0,zz-.015),x1,y1-.02,min(z1,zz+.015),'walnut',c,grain='x')
        if j: box(f'{n}_led{j}',x0+.03,y1-.035,zz-.028,x1-.03,y1-.022,zz-.016,'led',c)
    for i in range(bays):
        for j in range(rows):
            zz=z0+(z1-z0)*j/rows+.015; hh=(z1-z0)/rows-.06; xx=x0+i*w+.03; end=x0+(i+1)*w-.03; q=random.random()
            if j==0 and rows>3: box(f'{n}_dr{i}',xx-.012,y1-d-.004,zz-.01,end+.012,y1-d+.016,zz+hh+.03,'walnut',c); continue
            if q<.18: lathe(f'{n}_o{i}{j}',(xx+end)/2,y1-.2,zz,[(.05,0),(.10,.06),(.09,.16),(.035,.24),(.04,.26),(0,.25)],random.choice(['clay','ceramic','brass']),c,28); continue
            stop=xx+(end-xx)*random.uniform(.45,.95)
            if q<.34: books(xx+.2,y1-.2,zz,random.randint(2,4),0,c,.26,.2); xx+=.42
            while xx<stop: t=random.uniform(.018,.045); h=min(hh,random.uniform(.19,.31)); dd=random.uniform(.15,.22); box(f'{n}_b',xx,y1-.05-dd,zz,xx+t-.002,y1-.05,zz+h,f'book{random.randrange(6)}',c); xx+=t
shelves('lib',.35,9.65,0,S.LOW_CEIL,5,6); shelves('std',.35,8.35,U,R,4,7)
barrel(1.15,11.25,.02,-120,'leather','rd1'); barrel(3.05,11.25,.02,120,'leather','rd2'); cyl('rt',2.1,11.55,.50,.53,.30,'blackstone','tables'); cyl('rtp',2.1,11.55,.0,.50,.03,'brass','tables'); cushion('rug2',2.1,11.05,.008,3.4,1.8,.024,'rug','rugs',.001,.012,wrinkle=.001)
def table_lamp(n,x,y,z,h=.46,r=.13,c='lamps',e=14): cyl(n+'b',x,y,z,z+.02,.07,'brass',c); cyl(n+'p',x,y,z+.02,z+h*.62,.008,'brass',c,12); cyl(n+'s',x,y,z+h*.58,z+h,r,'shade',c,r2=r*.8); light_point(n+'l',(x,y,z+h*.75),e,(1,.66,.38),.08)
table_lamp('tl0',2.1,11.55,.53)
# study
def desk():
    c='study'; box('desk_top',1.9,9.625,U+.70,4.1,10.475,U+.74,'walnut',c,.004,grain='x')
    for x in(1.98,3.98): box(f'desk_l{x}',x-.02,9.70,U,x+.02,10.40,U+.70,'brass',c)
    box('desk_dr',2.2,9.75,U+.60,3.8,10.42,U+.70,'walnut',c,.003,grain='x'); table_lamp('tl1',2.25,9.85,U+.74,.48); books(3.75,9.95,U+.74,3,8,c); box('lap',2.85,9.88,U+.742,3.18,10.12,U+.755,'bronze',c,.003)
    barrel(3.0,11.05,U+.016,180,'leather','dkc'); cushion('rug3',3.0,10.35,U+.006,3.6,2.6,.02,'rug','rugs',.001,.01,wrinkle=.001)
desk(); box('gal_bench',6.6,11.0,U+.36,8.2,11.45,U+.44,'leather','study',.03,4)
for x in(6.75,8.05): box(f'gbl{x}',x-.015,11.05,U,x+.015,11.40,U+.36,'brass','study')
# ---------- dining and kitchen
box('dt_top',12.20,1.60,.71,13.30,4.60,.75,'blackstone','dining',.012,3,grain='y')
for y in(2.2,4.0): cyl(f'dt_leg{y}',12.75,y,0,.71,.20,'brass','dining',56)
def dchair(x,y,deg,z=0,h=.46,tag='dc',m='boucle'):
    o=[cushion(f'{tag}s',0,0,h-.04,.48,.48,.10,m,'dining',.015,.045,wrinkle=.002,res=10),cushion(f'{tag}b',0,-.23,h+.20,.46,.075,.38,m,'dining',.01,.035,(.10,0,0),wrinkle=.002,res=10)]
    for a in(-1,1):
        for b_ in(-1,1): o.append(tube(f'{tag}l',[(a*.19,b_*.18,h-.08),(a*.215,b_*.215,0)],.012,'brass','dining',8))
    if h>.6: o.append(tube(f'{tag}f',[(-.2,.2,.2),(.2,.2,.2)],.009,'brass','dining',8))
    for q in o: q.data.transform(Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(deg),4,'Z')); q.data.update()
for k in range(4): dchair(12.0,1.98+k*.75,-90); dchair(13.5,1.98+k*.75,90)
lathe('dbowl',12.75,3.1,.75,[(.07,0),(.12,.01),(.22,.07),(.24,.10),(.23,.10),(.19,.06),(0,.02)],'ceramic','decor'); box('dp_bar',12.72,1.9,1.98,12.78,4.3,2.02,'brass','dining',.004)
for k in range(5): cyl(f'dpg{k}',12.75,2.05+k*.525,1.80,1.98,.055,'alabaster','dining',28,r2=.04); light_point(f'dpl{k}',(12.75,2.05+k*.525,1.75),5,(1,.7,.42),.05)
for y in(2.3,3.9): tube(f'dpr{y}',[(12.75,y,2.02),(12.75,y,3.2)],.004,'brass','dining',6)
cushion('rug4',12.75,3.1,.008,3.0,4.3,.02,'wool','rugs',.001,.01,wrinkle=.001)
box('isl',17.02,1.42,0,18.08,4.58,.86,'walnut','kitchen'); box('isl_top',16.95,1.35,.86,18.15,4.65,.92,'marble','kitchen',.006,grain='y'); box('isl_ov',16.62,1.35,.89,16.97,4.65,.92,'marble','kitchen',.004,grain='y')
for k in range(4): dchair(16.60,1.85+k*.77,-90,0,.66,'st','leather')
box('kc',19.85,.55,.0,20.5,5.8,.88,'walnut','kitchen'); box('kt',19.83,.55,.88,20.5,5.8,.92,'marble','kitchen',.004,grain='y'); box('ks',20.48,.55,.92,20.5,5.8,1.05,'marble','kitchen'); tube('tap',[(20.35,3.1,.92),(20.35,3.1,1.22),(20.28,3.1,1.29),(20.15,3.1,1.27),(20.14,3.1,1.20)],.012,'brass','kitchen'); box('sinkb',19.98,2.75,.915,20.26,3.45,.922,'bronze','kitchen'); box('hob',19.95,4.2,.92,20.4,5.0,.926,'black','kitchen')
for i,(a,b_) in enumerate([(15.35,16.05),(16.05,16.8),(16.8,17.55),(18.55,19.2),(19.2,19.85)]): box(f'tall{i}',a+.003,5.8,.0,b_-.003,6.4,3.2,'walnut','kitchen'); box(f'tallp{i}',b_-.045,5.775,.9,b_-.03,5.80,1.5,'brass','kitchen')
box('ovens',16.10,5.79,.95,16.75,5.80,2.05,'black','kitchen'); books(17.5,4.1,.92,2,90,'kitchen'); lathe('kb',17.55,2.2,.92,[(.06,0),(.15,.05),(.17,.08),(.16,.08),(.12,.04),(0,.02)],'clay','kitchen')
for y in(2.2,3.8): cyl(f'kp{y}',17.55,y,1.75,1.95,.10,'alabaster','kitchen',r2=.05); tube(f'kr{y}',[(17.55,y,1.95),(17.55,y,3.2)],.004,'brass','kitchen',6); light_point(f'kl{y}',(17.55,y,1.70),14,(1,.72,.45),.08)
box('tall_over',17.55,5.8,2.42,18.55,6.4,3.2,'walnut','kitchen')
# pantry, hall, guest toilet
for y0,y1 in((8.35,8.85),(6.55,6.95)): 
    for z in(.4,.9,1.4,1.9,2.4): box(f'ps{y0}{z}',15.6 if y0>8 else 18.7,y0,z,20.5,y1,z+.03,'walnut','service',grain='x')
box('hall_con',10.32,7.6,.70,10.68,9.2,.76,'blackstone','hall',.004,grain='y'); box('hall_m',10.30,7.75,1.05,10.32,9.05,2.35,'mirror','hall'); table_lamp('tl2',10.50,7.85,.76,.5); lathe('hv',10.50,8.8,.76,[(.05,0),(.09,.08),(.06,.24),(.05,.26),(0,.25)],'clay','hall',32); cushion('rug5',11.7,9.4,.008,1.5,4.2,.02,'wool','rugs',.001,.01,wrinkle=.001)
def wc(x,y,z,deg,n):
    o=[lathe(n+'b',0,.30,0,[(.15,0.05),(.17,.12),(.185,.36),(.19,.41),(.13,.41),(.10,.25),(0,.2)],'ceramic','sanitary',40,1,1.35),lathe(n+'l',0,.30,.41,[(.19,0),(.19,.02),(.18,.03),(0,.032)],'ceramic','sanitary',40,1,1.35),box(n+'p',-.17,-.0,.05,.17,.14,.41,'ceramic','sanitary',.02),box(n+'fl',-.11,-.012,.98,.11,.0,1.12,'brass','sanitary')]
    for q in o: q.data.transform(Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(deg),4,'Z')); q.data.update()
wc(15.40,7.75,0,90,'wc1'); box('wb1',13.6,8.42,.72,14.7,8.85,.86,'blackstone','sanitary',.006); lathe('wb1b',14.15,8.62,.86,[(.10,0),(.17,.05),(.19,.11),(.18,.11),(.14,.05),(0,.02)],'tubstone','sanitary'); box('wm1',13.7,8.83,1.1,14.6,8.85,2.3,'mirror','sanitary'); tube('wt1',[(14.15,8.8,1.12),(14.15,8.68,1.12),(14.15,8.67,1.08)],.010,'brass','sanitary')
# escape stair, from the lower floor to the upper
for k in range(10):
    z=k*.18; box(f'es_a{k}',16.55+k*.28,9.05,max(0,z-.0),16.55+(k+1)*.28,10.25,z+.18,'concrete','service')
for k in range(9): z=1.98+k*.18; box(f'es_b{k}',19.07-(k+1)*.28,11.2,z-.18,19.07-k*.28,12.4,z,'concrete','service')
box('es_l',19.07,9.0,1.62,20.5,12.4,1.80,'concrete','service'); box('es_t',15.35,10.4,U-.2,16.55,12.4,U,'concrete','service'); box('es_t2',15.35,9.0,U-.2,16.55,10.4,U,'concrete','service')
# ---------- main bedroom
def bedroom():
    c='bedroom'; z=U; box('hb_panel',10.30,1.55,z+.02,10.36,5.05,z+1.35,'wool',c,.015,3)
    for k in range(5): cushion(f'hb{k}',10.40,1.55+.35+k*.70,z+.78,.09,.695,1.12,'linen',c,.012,.03,wrinkle=.003,seed=k)
    box('bed_pl',10.55,2.42,z+.02,12.5,4.18,z+.10,'bronze',c); cushion('bed_base',11.53,3.30,z+.21,2.16,2.02,.22,'linen',c,.004,.04,wrinkle=.003); cushion('mattress',11.50,3.30,z+.42,2.06,1.92,.24,'bedding',c,.012,.07,wrinkle=.003)
    fallen('duvet','bedding',c,.030)
    fallen('bedthrow','throw',c,.012)
    for k,y in enumerate((2.80,3.80)): pillow(f'plb{k}',10.64,y,z+.80,.90,.56,.22,'linen',c,(0,-.30,0),k); pillow(f'plf{k}',10.86,y+.02,z+.765,.84,.50,.21,'bedding',c,(.02*(-1)**k,-.50,.05*(-1)**k),k+3)
    pillow('plc',11.09,3.30,z+.725,.66,.36,.16,'throw',c,(0,-.62,0),8)
    for k,y in enumerate((1.93,4.67)): box(f'ns{k}',10.36,y-.27,z+.24,10.80,y+.27,z+.44,'walnut',c,.004,grain='y'); box(f'nst{k}',10.36,y-.27,z+.44,10.80,y+.27,z+.455,'blackstone',c); table_lamp(f'nl{k}',10.56,y+(.06 if k else -.06),z+.455,.48,.125,c,22)
    books(10.66,4.52,z+.455,2,80,c,.2,.15); cushion('bench',13.02,3.30,z+.38,.46,1.60,.13,'boucle',c,.012,.05,wrinkle=.004)
    for y in(2.65,3.95): box(f'bnl{y}',12.86,y-.012,z,13.18,y+.012,z+.32,'brass',c)
    cushion('rug6',12.35,3.30,z+.008,3.7,3.6,.03,'rug','rugs',.001,.014,wrinkle=.0015,res=26)
    barrel(14.95,1.25,z,38,'boucle','bc1',c); cyl('bst',14.15,1.15,z+.46,z+.48,.19,'blackstone',c); cyl('bsp',14.15,1.15,z,z+.46,.016,'brass',c); cyl('bcup',14.12,1.18,z+.48,z+.55,.034,'ceramic',c)
    box('bcon',15.98,2.2,z+.30,16.40,4.6,z+.66,'walnut',c,.004,grain='y'); box('bcont',15.96,2.2,z+.66,16.40,4.6,z+.68,'marble',c); lathe('bv',16.18,2.7,z+.68,[(.06,0),(.10,.05),(.11,.18),(.05,.32),(.055,.35),(0,.34)],'clay',c,36); branches(16.18,2.7,z+1.0,6,.62,c,.22)
    box('bart',16.37,3.0,z+1.15,16.40,4.4,z+2.35,'linen',c); 
    for i,q in enumerate([(2.98,1.13,3.0,2.37),(4.4,1.13,4.42,2.37),(2.98,1.13,4.42,1.15),(2.98,2.35,4.42,2.37)]): box(f'bfr{i}',16.355,q[0],z+q[1],16.40,q[2],z+q[3],'brass',c)
    curtain('bcu_w',10.38,.20,11.35,.20,z+.015,R-.02,'linen','curtains',.115,.05,3); curtain('bcu_e',15.55,.20,16.33,.20,z+.015,R-.02,'linen','curtains',.115,.05,4)
    curtain('bsh_w',11.35,.10,12.0,.10,z+.015,R-.02,'sheer','curtains',.10,.03,6)
bedroom()
# ---------- bathroom
def bath():
    c='bath'; z=U+.006; x,y=18.55,1.35; pr=[(.34,0),(.40,.02),(.45,.16),(.475,.40),(.48,.56),(.47,.58),(.445,.575),(.43,.50),(.40,.24),(.33,.16),(0,.15)]; lathe('tub',x,y,z,pr,'tubstone',c,96,1.98,1)
    lathe('water',x,y,z+.42,[(.405,0),(0,.0005)],'glass',c,72,1.98,1); tube('tubtap',[(18.55,2.0,z),(18.55,2.0,z+.95),(18.55,1.94,z+1.0),(18.55,1.72,z+1.0),(18.55,1.70,z+.94)],.013,'brass',c)
    cyl('bstl',17.25,1.2,z,z+.46,.17,'walnut',c); cushion('btow',17.25,1.2,z+.50,.26,.22,.08,'boucle',c,.01,.03)
    box('van',16.55,2.5,z+.46,17.10,4.7,z+.82,'walnut',c,.004,grain='y'); box('vant',16.55,2.48,z+.82,17.12,4.72,z+.86,'marble',c,.003,grain='y'); box('vanm',16.55,2.6,z+1.10,16.57,4.6,z+2.35,'mirror',c)
    for y in(3.05,4.15): lathe(f'vb{y}',16.85,y,z+.86,[(.10,0),(.17,.04),(.20,.12),(.19,.12),(.15,.05),(0,.02)],'tubstone',c); tube(f'vt{y}',[(16.57,y,z+1.06),(16.72,y,z+1.06),(16.73,y,z+1.02)],.010,'brass',c)
    for y in(2.5,3.6,4.7): cyl(f'vl{y}',16.62,y,z+1.45,z+1.85,.035,'alabaster',c,20); light_point(f'vll{y}',(16.70,y,z+1.65),7,(1,.72,.46),.05)
    wc(20.5,3.75,z,90,'wc2'); box('stub',19.25,3.18,z,20.5,3.26,z+1.30,'tubstone',c); box('shg1',18.80,4.72,z,20.5,4.732,z+2.2,'guard',c); box('shg2',18.80,4.732,z,18.812,5.35,z+2.2,'guard',c); box('shf',18.80,4.72,z+2.2,20.5,4.74,z+2.225,'brass',c); box('sht',18.82,4.74,z,20.5,6.4,z+.004,'blackstone',c)
    box('shw',20.47,4.74,z,20.5,6.4,R,'marble',c); box('shw2',18.80,6.37,z,20.5,6.4,R,'marble',c); tube('shp',[(20.44,5.6,z+1.0),(20.44,5.6,z+2.15),(20.10,5.6,z+2.15)],.011,'brass',c); cyl('shh',20.05,5.6,z+2.10,z+2.12,.14,'brass',c); cushion('bmat',18.3,2.45,z+.01,1.0,.6,.02,'boucle','rugs',.001,.01)
    curtain('bacu',19.75,.18,20.40,.18,z+.01,R-.02,'linen','curtains',.115,.045,8)
bath()
# ---------- dressing room
def dress():
    c='dressing'; z=U
    def run(x0,x1,y0,y1,front,bays,n):
        w=(x1-x0)/bays; back=y1 if front<0 else y0; box(n+'bk',x0,back-.02 if front<0 else back,z,x1,back if front<0 else back+.02,R,'walnut',c)
        for i in range(bays+1): xx=min(x1-.03,x0+i*w); box(f'{n}v{i}',xx,y0,z,xx+.03,y1,R,'walnut',c)
        for zz in(.0,.42,2.2,R-U-.04): box(f'{n}h{zz:.1f}',x0,y0,z+zz,x1,y1,z+zz+.03,'walnut',c,grain='x')
        box(n+'led',x0+.03,(y0+y1)/2-.01,z+2.185,x1-.03,(y0+y1)/2+.01,z+2.20,'led',c)
        for i in range(bays):
            a,b_=x0+i*w+.06,x0+(i+1)*w-.03; ym=(y0+y1)/2; f=y0 if front<0 else y1
            if i%3==2: 
                for zz in(.8,1.2,1.6): box(f'{n}s{i}{zz}',a,y0+.02,z+zz,b_,y1-.02,z+zz+.02,'walnut',c,grain='x'); cushion(f'{n}k{i}{zz}',(a+b_)/2,ym,z+zz+.09,.36,.30,.13,random.choice(['linen','wool','throw','boucle']),c,.01,.03,res=8)
                continue
            tube(f'{n}r{i}',[(a,ym,z+2.05),(b_,ym,z+2.05)],.011,'brass',c,8); xx=a+.05
            while xx<b_-.05: L=random.uniform(.75,1.25); t=random.uniform(.035,.06); cushion(f'{n}g',xx,ym,z+2.0-L/2,t,.44,L,random.choice(['linen','wool','throw','bedding','leather','boucle']),c,.004,.017,res=8,wrinkle=.006); xx+=t+.008
            if i%2==0: box(f'{n}d{i}',a-.02,y0+.02 if front>0 else y0,z+.04,b_,y1 if front>0 else y1-.02,z+.40,'walnut',c); box(f'{n}dp{i}',(a+b_)/2-.12,f+(-.012 if front<0 else 0),z+.22,(a+b_)/2+.12,f+(0 if front<0 else .012),z+.232,'brass',c)
    run(11.8,20.45,8.25,8.85,-1,10,'wn'); run(12.0,14.75,6.55,7.12,1,3,'ws'); run(18.1,20.45,6.55,7.12,1,3,'we'); cushion('rug7',16.0,7.68,z+.006,6.0,.8,.018,'rug','rugs',.001,.01,wrinkle=.001); box('dmir',16.0,6.55,z+.05,16.9,6.57,z+2.5,'mirror',c)
dress()
# ---------- the city, one panorama 300 m away
def city():
    r=300; n=180; v,f,uv=[],[],[]; h=2*math.pi; vb,vt=-.555,.667
    for i in range(n+1):
        a=-h/2+h*i/n; x=5-r*math.sin(a); y=-1-r*math.cos(a); v+=[(x,y,3+r*vb),(x,y,3+r*vt)]
    me=bpy.data.meshes.new('city'); me.from_pydata(v,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]); ul=me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        for li in p.loop_indices: k=me.loops[li].vertex_index; ul.data[li].uv=(.5+((k//2)/n-.5)*360/140,k%2)
    m=bpy.data.materials.new('city'); m.use_nodes=True; nn=m.node_tree.nodes; l=m.node_tree.links; nn.clear(); o=nn.new('ShaderNodeOutputMaterial'); e=nn.new('ShaderNodeEmission'); t=nn.new('ShaderNodeTexImage'); t.name='BASE'; t.extension='MIRROR'; t.image=bpy.data.images.load(os.path.join(TEX,'city.jpg')); e.inputs[1].default_value=1.0; l.new(t.outputs[0],e.inputs[0]); l.new(e.outputs[0],o.inputs[0]); me.materials.append(m)
    ob=bpy.data.objects.new('city',me); collection('city').objects.link(ob)
city()
# ---------- light
W=(1,.80,.60); W2=(1,.75,.52)
light_area('marble_graze',(.28,4.4,R-.03),.10,105,W,(0,math.radians(-6),0),8.4); light_area('stair_graze',(9.80,4.6,R-.03),.10,230,W,(0,math.radians(6),0),8.0)
for i,(x,y,e) in enumerate([(3.35,5.2,150),(5.5,5.2,120),(6.9,1.9,110),(2.8,2.0,90),(8.0,6.5,70),(3.3,7.4,70)]): light_spot(f'sp{i}',(x,y+.4,R-.04),(x,y,0),e,W,34,.7)
light_area('fire_l',(.12,5.2,.85),1.7,30,(1,.42,.14),(0,math.radians(-90),0),.5); light_area('hearth_l',(.22,5.2,.20),.3,10,W2,(0,0,0),4.8)
for x in(1.5,3.5,5.5,7.5,9.0): light_spot(f'ug{x}',(x,10.6,3.17),(x,10.6,0),30,W,70); light_spot(f'st{x}',(x,10.4,R-.04),(x,10.4,U),30,W,62)
light_area('lib_g',(5,11.85,3.16),9,26,W,(math.radians(-18),0,0),.08); light_area('std_g',(4.4,11.85,R-.04),7.8,26,W,(math.radians(-18),0,0),.08)
light_point('fl_l',(4.72,1.47,1.45),20,W2,.10)
for x,y in((11.3,1.2),(11.3,5.2),(14.4,1.2),(14.4,5.2),(16.0,3.0),(19.0,1.4),(19.0,4.6),(11.7,8.0),(11.7,11.0),(14.3,7.6),(17.8,7.7),(14.2,9.6)): light_spot(f'lo{x}{y}',(x,y,3.17),(x,y,0),95,W,95)
light_area('kit_g',(17.6,5.70,3.16),4.3,14,W,(math.radians(12),0,0),.06)
light_area('bed_cove',(10.42,3.3,R-.04),.07,120,W,(0,math.radians(-5),0),5.6)
for x,y in((13.9,4.9),(14.9,2.6),(12.2,3.3)): light_spot(f'be{x}',(x,y,R-.04),(x,y,U),75,W,80)
for x,y in((18.5,1.4),(17.6,3.6),(19.6,5.5),(19.9,3.8),(11.7,10.6),(11.0,7.6),(13.5,7.7),(16.2,7.7),(18.9,7.7),(14.2,9.6)): light_spot(f'up{x}{y}',(x,y,R-.04),(x,y,U),80,W,95)
light_point('es1',(18,10.9,3.0),20,(1,.9,.8)); light_point('es2',(18,10.9,6.6),20,(1,.9,.8))
light_area('living_fill',(5,4.4,R-.02),8,170,W,(0,0,0),7); light_area('bed_fill',(13.4,3.2,R-.02),5,60,W,(0,0,0),5)
for k in range(6): light_area(f'tr{k}',(9.4,ty(3+3*k)+.1,(3+3*k)*S.RISE-.10),.9,5,W,(0,0,0),.10)
w=bpy.data.worlds.new('dusk'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.045,.075,.16,1); w.node_tree.nodes['Background'].inputs[1].default_value=.8
light_area('sky_in',(5,-2.5,5.5),12,120,(.36,.52,1),(math.radians(62),0,0),7)
# ---------- cameras. The first is the living room at eye height.
def cam(n,loc,at,lens,sy=0,sx=0):
    c=bpy.data.cameras.new(n); c.lens=lens; c.sensor_width=36; c.shift_y=sy; c.shift_x=sx; c.clip_start=.05; c.clip_end=900; o=bpy.data.objects.new(n,c); o.location=loc; o.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); collection('cameras').objects.link(o); return o
C1=cam('01_living_eye_height',(5.05,11.05,1.60),(4.95,0,1.60),17.6,.075,.042)
C2=cam('02_from_the_gallery',(8.15,9.02,U+1.62),(4.1,1.2,1.0),18)
C3=cam('03_main_bedroom',(15.75,6.0,U+1.35),(11.65,1.9,U+1.17),20,.0)
sc=bpy.context.scene; sc.camera=C1; sc.unit_settings.system='METRIC'; sc.unit_settings.scale_length=1
if __name__=='__main__':
    p=os.path.join(os.path.dirname(TEX),'out','penthouse.blend'); bpy.ops.wm.save_as_mainfile(filepath=p,compress=True)
    dg=bpy.context.evaluated_depsgraph_get(); print('OBJECTS',len(bpy.data.objects),'FACES',sum(len(o.evaluated_get(dg).data.polygons) for o in bpy.data.objects if o.type=='MESH'))
