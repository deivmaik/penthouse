"""Floor plans as architect's drawings, from spec.py. A2, 1:50, cut 1.20 m above each floor. Black and white, line weights only."""
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from draw import *; import spec as S
OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'out'); CUT_X=2.60
F=dict(fill='#fff',w=.13); T=dict(w=.09)
STONE={'living','dining','kitchen','hall','wc','pantry','bath'}; WOOD={'study','gallery','landing','bedroom','dressing'}
CONC={'w_stair','p_core','p_hall','p_lift','p_esc'}
def rot(pts,x,y,a): c,n=math.cos(math.radians(a)),math.sin(math.radians(a)); return [(x+p*c-q*n,y+p*n+q*c) for p,q in pts]
def barrel(s,x,y,a):
    o=[(.42*math.cos(math.radians(t)),.42*math.sin(math.radians(t))) for t in range(-205,26,7)]; i=[(.30*math.cos(math.radians(t)),.30*math.sin(math.radians(t))) for t in range(25,-206,-7)]
    s.poly(rot([(-.30,-.10),(.30,-.10),(.33,.40),(-.33,.40)],x,y,a),**F); s.poly(rot(o+i,x,y,a),**F)
def chair(s,x,y,a,w=.48): h=w/2; s.poly(rot([(-h,-h),(h,-h),(h,h),(-h,h)],x,y,a),**F); s.poly(rot([(-h,-h-.03),(h,-h-.03),(h,-h+.05),(-h,-h+.05)],x,y,a),**F)
def wc(s,x,y,a): s.poly(rot([(-.18,0),(.18,0),(.18,.14),(-.18,.14)],x,y,a),**F); s.poly(rot([(.185*math.cos(t/12*math.pi*2),.32+.25*math.sin(t/12*math.pi*2)) for t in range(12)],x,y,a),**F)
def curtains(s,x0,x1,y): n=int((x1-x0)/.055); s.poly([(x0+(x1-x0)*i/n,y+(.045 if i%2 else -.045)) for i in range(n+1)],stroke=INK,w=.15,close=False)
def lower(s):
    s.rect(1.1,1.65,6.2,7.65,'#fff',INK,.09,'1.6 .9'); s.rect(0,0,.05,8.8,'#fff',INK,.15); s.rect(-.38,4.2,.05,6.2,'#fff',INK,.18); s.rect(-.26,4.3,-.14,6.1,'#fff','none',0); s.rect(.05,2.6,.48,7.8,'#fff',INK,.18)
    s.rect(5,3.1,6.1,7.3,r=.09,**F); s.rect(5.82,3.1,6.1,7.3,r=.08,**F)
    for k in range(3): s.rect(5.0,3.40+k*1.2,5.82,4.60+k*1.2,r=.06,**F)
    s.rect(5,3.1,6.02,3.38,r=.08,**F); s.rect(5,7.02,6.02,7.3,r=.08,**F)
    s.rect(.4,10.15,3.8,11.95,'none',w=.09,dash='1.6 .9'); s.rect(2.85,4.05,3.85,5.35,**F); s.rect(2.95,5.475,3.75,6.425,'#fff',INK,.2); barrel(s,2.05,2.10,-14); barrel(s,3.65,1.95,14); s.ell(2.85,1.85,.20,**F); s.ell(4.72,1.47,.19,**F); s.ell(4.72,1.47,.02,fill=INK)
    crv=[(7.52,2.45),(7.30,2.435),(7.12,2.38),(6.98,2.27),(6.88,2.13),(6.78,2.00),(6.64,1.90),(6.46,1.84),(6.28,1.78),(6.12,1.68),(6.00,1.54),(5.93,1.37),(5.90,1.20),(5.92,1.06),(5.99,.97),(6.08,.95)]
    s.poly([(8.0,.95),(8.0,2.45)]+crv,'#fff',INK,.2); s.rect(7.86,1.05,8.01,2.35,'#fff',INK,.12); s.line(7.45,.95,7.45,2.45,'#fff',.15); s.rect(8.24,1.30,8.60,2.10,r=.03,**F); s.ell(8.42,3.62,.20,**F); s.ell(8.42,3.62,.075,**F)
    s.rect(.35,12.02,9.65,12.4,**F); [s.line(.35+k*1.86,12.02,.35+k*1.86,12.4,w=.13) for k in range(1,5)]; barrel(s,1.15,11.25,-120); barrel(s,3.05,11.25,120); s.ell(2.1,11.55,.30,**F)
    curtains(s,.10,.95,.17); curtains(s,9.15,9.93,.17); s.line(0,8.8,8.8,8.8,w=.13,dash='3 1.4'); s.text(3.4,8.93,'edge of gallery above',2.0); s.ell(4.2,5.0,.92,w=.13,dash='1.4 1'); s.text(4.2,6.75,'chandelier above',2.0)
    s.rect(11.25,.95,14.25,5.25,'#fff',INK,.09,'1.6 .9'); [chair(s,12.0,1.98+k*.75,-90) or chair(s,13.5,1.98+k*.75,90) for k in range(4)]; s.rect(12.2,1.6,13.3,4.6,'#fff',INK,.2)
    [chair(s,16.6,1.85+k*.77,-90,.44) for k in range(4)]; s.rect(16.62,1.35,18.15,4.65,**F); s.line(16.95,1.35,16.95,4.65,w=.13); s.rect(19.83,.55,20.5,5.8,**F); s.rect(19.98,2.75,20.26,3.45,**F); s.rect(19.95,4.2,20.4,5.0,**F); [s.ell(x,y,.07,**T) for x in(20.07,20.28) for y in(4.4,4.78)]
    s.rect(15.35,5.8,17.55,6.4,**F); s.rect(18.55,5.8,19.85,6.4,**F); [s.line(x,5.8,x,6.4,w=.13) for x in(16.05,16.8,19.2)]
    s.rect(15.6,8.35,20.5,8.85,**F); s.rect(18.7,6.55,20.5,6.95,**F); s.rect(10.95,7.3,12.45,11.5,'#fff',INK,.09,'1.6 .9'); s.rect(10.3,7.6,10.68,9.2,**F)
    wc(s,15.4,7.75,90); s.rect(13.6,8.42,14.7,8.85,**F); s.ell(14.15,8.62,.19,**F)
def upper(s):
    s.rect(0,0,10,8.8,'#fff','none',0); s.line(.05,0,8.8,8.8,w=.13,dash='2.4 1.4'); s.line(.05,8.8,10,0,w=.13,dash='2.4 1.4'); s.rect(0,0,.05,8.8,'#fff',INK,.15)
    s.ell(4.2,5.0,.92,fill='#fff',w=.13)
    for k in range(9): t=k/8; a=math.radians(k*84+20); r=.28+.52*math.sin(math.pi*(t*.8+.15)); s.ell(4.2+r*math.cos(a),5+r*math.sin(a),.045,fill=INK,w=0)
    s.rect(.05,8.80,8.8,8.865,'#fff',INK,.2); s.line(0,8.8,8.8,8.8,w=.13)
    s.rect(1.2,9.05,4.8,11.65,'#fff',INK,.09,'1.6 .9'); s.rect(1.9,9.625,4.1,10.475,**F); barrel(s,3.0,11.05,180); s.rect(.35,12.02,8.35,12.4,**F); [s.line(.35+k*2,12.02,.35+k*2,12.4,w=.13) for k in range(1,4)]; s.rect(6.6,11.0,8.2,11.45,**F); s.line(6,8.87,6,12.02,w=.13,dash='1.2 .9')
    s.rect(10.5,1.5,14.2,5.1,'#fff',INK,.09,'1.6 .9'); s.rect(10.3,1.55,10.45,5.05,**F); s.rect(10.36,1.66,10.8,2.2,**F); s.rect(10.36,4.4,10.8,4.94,**F); s.rect(10.45,2.3,12.6,4.3,r=.06,**F); s.line(11.35,2.3,11.35,4.3,w=.13); s.rect(10.52,2.4,10.98,3.2,r=.08,**F); s.rect(10.52,3.4,10.98,4.2,r=.08,**F); s.rect(12.02,2.24,12.48,4.36,'#fff',INK,.13); s.rect(12.79,2.5,13.25,4.1,r=.05,**F)
    barrel(s,14.95,1.25,38); s.ell(14.15,1.15,.19,**F); s.rect(15.96,2.2,16.4,4.6,**F); curtains(s,10.38,11.35,.2); curtains(s,15.55,16.33,.2)
    s.ell(18.55,1.35,.95,.48,**F); s.ell(18.55,1.35,.84,.40,**T); s.ell(17.25,1.2,.17,**F); s.rect(16.55,2.48,17.12,4.72,**F); s.ell(16.85,3.05,.2,**F); s.ell(16.85,4.15,.2,**F); wc(s,20.5,3.75,90); s.rect(19.25,3.18,20.5,3.26,'#fff',INK,.15); s.rect(18.8,4.72,20.5,6.4,'#fff',INK,.2); s.ell(20.05,5.6,.14,**T); s.line(18.8,4.72,20.5,4.72,w=.13); s.line(18.8,4.72,18.8,5.35,w=.13)
    s.rect(11.8,8.25,20.45,8.85,**F); s.rect(12,6.55,14.75,7.12,**F); s.rect(18.1,6.55,20.45,7.12,**F); [s.line(11.8+k*.865,8.25,11.8+k*.865,8.85,w=.13) for k in range(1,10)]; [s.line(x,6.55,x,7.12,w=.13) for x in(12.917,13.833,18.883,19.667)]; s.line(11.9,8.55,20.35,8.55,w=.13,dash='1 .8')

def op(o,pad=.001):
    i,f,w,a,b,z0,z1,k,sw=o; r=[q for q in S.WALLS[f] if q[0]==w][0]; ax=(r[3]-r[1])>(r[4]-r[2]); return (SB(a,r[2]-pad,b,r[4]+pad) if ax else SB(r[1]-pad,a,r[3]+pad,b)),r,ax
def finishes(s,f):
    for i,n,p,_ in S.ROOMS[f]:
        P=Polygon(p); x0,y0,x1,y1=P.bounds; L=[]
        if i in STONE: L=[[(.0+k*1.2,y0),(k*1.2,y1)] for k in range(int(x0/1.2),int(x1/1.2)+1)]+[[(x0,k*1.2),(x1,k*1.2)] for k in range(int(y1/1.2)+1)]
        if i in WOOD:
            L=[[(x0,k*.24),(x1,k*.24)] for k in range(int(y1/.24)+1)]+[[(x0+((k*7)%11)*.21+j*2.4,k*.24),(x0+((k*7)%11)*.21+j*2.4,(k+1)*.24)] for k in range(int(y0/.24),int(y1/.24)+1) for j in range(5)]
        if L: s.lines(clip(L,P),.05,'#999')
def walls(s,f):
    O=[(o,)+op(o) for o in S.OPENINGS if o[1]==f]; void=unary_union([q[1] for q in O]); FB=SB(-.45,4.18,.02,6.22)
    band=lambda a,b: SB(-b,-S.GL,20.5+b,12.4+b).difference(SB(-a,-1,20.5+a,12.4+a)); W={w:SB(*r) for w,*r in S.WALLS[f]}
    conc=unary_union([band(0,.25)]+[g for w,g in W.items() if w in CONC]+[SB(10.0,-.02,10.3,.02)]).difference(void); part=unary_union([g for w,g in W.items() if w.startswith('p_') and w not in CONC]).difference(void).difference(conc)
    fire=SB(-.38,4.2,0,6.2) if f=='lower' else SB(-9,-9,-8,-8); conc=conc.difference(fire); insu=band(.25,.44).difference(void); insu=insu.difference(FB) if f=='lower' else insu; clad=band(.44,.50).difference(void); allw=unary_union([conc,part,insu,clad])
    s.shape(allw,'#fff',0,'none'); s.hatch(conc); gap=void.union(FB) if f=='lower' else void
    s.insul(-.44,-.15,-.25,12.65,gap); s.insul(20.75,-.15,20.94,12.65,gap); s.insul(-.25,12.65,20.75,12.84,gap)
    s.shape(insu,'none',HAIR); s.shape(part,'#fff',.35); s.shape(clad,'#fff',EDGE); s.shape(conc,'none',CUT)
    for w,g in W.items(): # partitions: board on both sides
        if w.startswith('p_') and w not in CONC: x0,y0,x1,y1=g.bounds; hz=(x1-x0)>(y1-y0); s.lines(clip([[(x0,y),(x1,y)] for y in(y0+.03,y1-.03)] if hz else [[(x,y0),(x,y1)] for x in(x0+.03,x1-.03)],part),HAIR)
    if f=='lower': s.rect(-.38,4.2,0,6.2,'#fff',w=.35); s.rect(-.26,4.3,-.14,6.1,'#fff',w=.13); s.line(-.20,4.3,-.20,6.1,w=.09)
    s.rect(10.0,-.15,10.3,-.02,INK,w=0)
    for o,g,r,ax in O:
        i,ff,ww,a,b,z0,z1,k,sw=o; lo,hi=(r[2],r[4]) if ax else (r[1],r[3]); P=(lambda t,q:(t,q)) if ax else (lambda t,q:(q,t)); m=(lo+hi)/2
        if k=='window':
            s.rect(*P(a,lo),*P(b,hi),'#fff',w=.13); s.rect(*P(a,m-.05),*P(b,m+.05),'#fff',w=EDGE); s.rect(*P(a+.06,m-.012),*P(b-.06,m+.012),'#fff',w=.13); s.rect(*P(a,m-.05),*P(a+.06,m+.05),INK,w=0); s.rect(*P(b-.06,m-.05),*P(b,m+.05),INK,w=0)
        if k=='open': [s.line(*P(a,q),*P(b,q),w=HAIR,dash='1.6 .9') for q in(lo,hi)]
        if i=='d_dress':
            c=(a+b)/2; q=hi+.05; s.rect(*P(a,m-.022),*P(c,m+.022),'#fff',w=EDGE); s.rect(*P(c,m-.022),*P(b,m+.022),'#fff',w=EDGE)
            for u,v in((c-.06,-1),(c+.06,1)): s.line(*P(u,q),*P(u+.36*v,q),w=HAIR); [s.line(*P(u+.36*v,q),*P(u+.28*v,q+h),w=HAIR) for h in(.04,-.04)]
        elif k=='slide': s.rect(*P(a,m-.022),*P(b,m+.022),'#fff',w=EDGE); q=hi+.05; s.line(*P(a+.12,q),*P(a+.52,q),w=HAIR); s.line(*P(a+.12,q),*P(a+.20,q+.04),w=HAIR); s.line(*P(a+.12,q),*P(a+.20,q-.04),w=HAIR)
        if k=='lift': c=(a+b)/2; s.rect(*P(a,m-.03),*P(c,m+.0),'#fff',w=EDGE); s.rect(*P(c,m-.03),*P(b,m+.0),'#fff',w=EDGE)
        if k=='door':
            hg=a if sw[0]=='a' else b; d=1 if sw[0]=='a' else -1; q=hi if sw[1]=='+' else lo; e=1 if sw[1]=='+' else -1; L=b-a; [s.line(*P(a,z),*P(b,z),w=HAIR) for z in(lo,hi)]
            s.rect(*P(hg,q),*P(hg+d*.05,q+e*L),'#fff',w=EDGE); s.poly([P(hg+d*L*math.cos(t/24*math.pi/2),q+e*L*math.sin(t/24*math.pi/2)) for t in range(25)],w=HAIR,close=False)
def glazing(s,f):
    for mm in([S.MULLIONS_LIVING,S.MULLIONS_EAST_LOWER] if f=='lower' else [S.MULLIONS_LIVING,S.MULLIONS_EAST_UPPER]):
        s.rect(mm[0],-.15,mm[-1],0,'#fff',w=EDGE); [s.line(mm[0],y,mm[-1],y,w=.13) for y in(-.095,-.082,-.068,-.055)]
        for x in mm: x=min(max(x,mm[0]+.03),mm[-1]-.03); s.rect(x-.0275,-.15,x+.0275,0,INK,w=0)
def core(s,f):
    s.rect(13.35,10.55,15.05,12.25,w=EDGE); s.line(13.35,10.55,15.05,12.25,w=HAIR); s.line(13.35,12.25,15.05,10.55,w=HAIR)
    H=dict(w=.09,dash='1.6 .9'); lo=f=='lower'
    for k in range(10): x=16.55+k*.28; s.line(x,9.0,x,10.25,**(H if lo and k>6 else {})); s.line(x,11.2,x,12.4)
    s.line(19.07,9.0,19.07,10.25,**(H if lo else {})); s.line(19.07,11.2,19.07,12.4); s.rect(16.55,10.25,19.07,11.2,w=.13)
    def way(y,t,end): s.ell(16.55,y,.04,fill='#fff'); s.line(16.59,y,end,y); s.poly([(end-.15,y+.07),(end,y),(end-.15,y-.07)],w=.13,close=False); s.text(16.33,y,t,2.2,dy=.8)
    if lo: # one flight goes up and is cut at 1.20 m, the other goes down to the rest of the tower
        way(9.62,'up',18.05); way(11.8,'dn',18.95); xc=18.36
        for o in(0,.06): s.poly([(xc-.12+o,9.0),(xc-.02+o,9.5),(xc-.14+o,9.56),(xc+.14+o,9.68),(xc+.02+o,9.74),(xc+.12+o,10.25)],w=.18,close=False)
    else: way(11.8,'dn',18.95)
def stair(s,f):
    cut=7; Y=S.STAIR_Y0
    for i in range(1,S.RISERS):
        y=Y+(i-1)*S.GOING; hid=f=='lower' and i>cut
        s.line(8.8,y,10,y,w=.09 if hid else .18,dash='1.6 .9' if hid else None)
        if not hid: s.line(8.8,y+S.TREAD,10,y+S.TREAD,w=HAIR,dash='.8 .6')
    if f=='lower':
        yc=Y+cut*S.GOING+.1; s.line(8.8,Y,8.8,yc,w=.18); s.line(8.8,yc,8.8,8.8,w=.09,dash='1.6 .9'); a=[(8.6,yc-.16),(9.3,yc-.03),(9.36,yc+.13),(9.46,yc-.15),(9.52,yc+.01),(10.0,yc+.10)]; s.poly(a,w=.18,close=False); s.poly([(x,y+.06) for x,y in a],w=.18,close=False)
        s.ell(9.4,Y,.045,fill='#fff'); s.line(9.4,Y+.045,9.4,yc-.25); s.poly([(9.33,yc-.4),(9.4,yc-.25),(9.47,yc-.4)],w=.13,close=False); s.text(9.4,3.2,'up',2.2); s.text(9.4,2.98,'20 R 0.180 / G 0.280',2.0)
    else: s.line(8.8,Y,8.8,8.8,w=.18); s.ell(9.4,8.8,.045,fill='#fff'); s.line(9.4,8.755,9.4,Y+.1); s.poly([(9.33,Y+.25),(9.4,Y+.1),(9.47,Y+.25)],w=.13,close=False); s.text(9.13,8.62,'dn',2.2); s.text(9.4,2.98,'20 R 0.180 / G 0.280',2.0)
    s.rect(8.77,Y+.05,8.79,(Y+cut*S.GOING-.1) if f=='lower' else 8.8,'#fff',w=.13)
def room(s,x,y,no,name,a,ch,size=3.0):
    w=len(no)*size*.62+2; X,Y=s.p(x,y); no and s.raw(f'<rect x="{X-w/2:.2f}" y="{Y-size*2.15:.2f}" width="{w:.2f}" height="{size*1.35:.2f}" fill="#fff" stroke="#000" stroke-width=".18"/>'); s.text(x,y,no,size*.86,400,dy=-size*1.12,halo=False)
    s.text(x,y,name,size,600,dy=size*.55); s.text(x,y,f'{a:.1f} m²',size*.9,400,dy=size*1.75); ch and s.text(x,y,ch,size*.72,400,dy=size*2.8)
def cutmark(s,x,y,d):
    r=3.6/s.k; X,Y=s.p(x,y); s.line(x,y-d*r,x,y-d*(r+.32),w=.6); s.raw(f'<path d="M{X} {Y-5.1}L{X+5.1} {Y}L{X} {Y+5.1}Z" fill="#000"/>'); s.ell(x,y,r,fill='#fff',w=EDGE); s.text(x,y,'A',3.0,600,dy=-.4,halo=False); s.line(x-r,y,x+r,y,w=HAIR); s.text(x,y,'201',2.0,dy=2.5,halo=False)
def sheet(f):
    s=Sheet(594,420,50,78,318); lo=f=='lower'
    finishes(s,f); (lower if lo else upper)(s); core(s,f); stair(s,f); walls(s,f); glazing(s,f)
    if lo: s.rect(0,0,.05,4.2,'#fff',w=EDGE); s.rect(0,6.2,.05,8.8,'#fff',w=EDGE)
    else: s.rect(0,0,.05,8.8,'#fff',w=EDGE)
    A={i:S.area(p) for i,n,p,_ in S.ROOMS[f]}; R=lambda x,y,no,i,n,ch='',z=3.0: room(s,x,y,no,n,A[i],ch,z)
    if lo:
        R(7.35,5.3,'01','living','Living room','CH 7.00 / 3.20 under gallery',3.8); s.line(15.2,0,15.2,5.8,w=.09,dash='5 1 .8 1'); R(14.78,5.2,'02','dining','Dining','CH 3.20'); R(19.0,3.1,'03','kitchen','Kitchen','CH 3.20'); R(11.7,10.4,'04','hall','Entrance hall','CH 3.20'); R(14.35,7.1,'05','wc','Guest toilet','',2.3); R(17.3,7.75,'06','pantry','Pantry','CH 3.20'); R(14.45,9.6,'07','vest1','Lobby','',2.1); R(14.2,11.4,'08','lift1','Lift','',2.1); R(17.8,10.72,'09','esc1','Escape stair','',2.1)
        for t,x,y in[('fireplace',.98,4.55),('grand piano',7.0,.6),('library',5.9,11.72)]: s.text(x,y,t,2.0)
    else:
        room(s,6.3,7.35,'','Void over living room',88.0,'not counted as floor',3.0); R(5.45,9.75,'11','study','Study','CH 3.40'); R(7.6,10.15,'12','gallery','Gallery','CH 3.40'); R(11.68,10.7,'13','landing','Landing','CH 3.40'); R(14.6,5.68,'14','bedroom','Main bedroom','CH 3.40',3.4); R(18.0,4.0,'15','bath','Bathroom','CH 3.40'); R(16.3,7.78,'16','dressing','Dressing room','CH 3.40',2.7); R(14.45,9.6,'17','vest2','Lobby','',2.1); R(14.2,11.4,'18','lift2','Lift','',2.1); R(17.8,10.72,'19','esc2','Escape stair','',2.1)
    # openings, clear sizes, axes, overall
    for x,n in((-.25,'A'),(10.15,'B'),(20.75,'C')): s.axis(x,n,True,-2.05,13.85)
    for y,n in((-.075,'1'),(6.475,'2'),(12.65,'3')): s.axis(y,n,False,22.2,-2.05)
    b=-S.GL; mx=sorted(set(S.MULLIONS_LIVING+(S.MULLIONS_EAST_LOWER if lo else S.MULLIONS_EAST_UPPER))); s.chain(mx,-.62,ext=b,size=2.2,side=1)
    s.chain([-.5,0,10,10.3]+([] if lo else [16.4,16.55])+[20.5,21.0],-1.04,ext=b); s.chain([-.25,10.15,20.75],-1.46,ext=b); s.chain([-.5,21.0],-1.88,ext=b)
    s.chain([-.5,0,10,10.3]+([] if lo else [11.6,11.75])*0+[13.05,13.2,15.2,15.35,20.5,21.0],13.42,ext=12.9)
    s.chain([-.15,0,9.5,11.7,12.4,12.9],-.95,False,ext=-.5); s.chain([-.075,6.475,12.65],-1.37,False,ext=-.5); s.chain([-.15,12.9],-1.79,False,ext=-.5)
    e=[0,.8,5.4,6.4,6.55,8.85,9.0,12.4,12.9] if lo else [0,.8,2.8,6.4,6.55,7.2,8.2,8.85,9.0,12.4,12.9]; s.chain(e,21.45,False,ext=21.0,side=-1); s.chain([0,6.4,6.55,8.85,9.0,12.4],21.95,False,ext=21.0,side=-1)
    cutmark(s,CUT_X,-2.55,-1); cutmark(s,CUT_X,14.05,1)
    s.line(CUT_X,-.55,CUT_X,-.2,w=.35,dash='4 1 .8 1') if 0 else None
    n='Lower floor plan' if lo else 'Upper floor plan'; lv='±0.00' if lo else '+3.60'
    X,Y=s.p(8.2 if lo else 7.6,8.05 if lo else 11.72); s.raw(f'<path d="M{X-6} {Y}h12M{X-6} {Y}l1.9 -2.6h-3.8Z" fill="#fff" stroke="#000" stroke-width=".18"/>'); s.text(X-2.6,Y-.9,lv,2.5,500,'start',mm=True)
    tot=sum(A.values()); c=sum(v for k,v in A.items() if k[:4] in('vest','lift','esc1','esc2'))
    s.frame('A-101' if lo else 'A-102',n,'A2',[f'{n}. Cut 1.20 m above the finished floor, level {lv}.',f'Net area of the home: {tot-c:.1f} m². Lobby, lift and escape stair: {c:.1f} m². Areas to the inside faces of the walls.','Finishes: '+('honed limestone 1.20 × 1.20.' if lo else 'walnut boards 0.24, limestone 1.20 × 1.20 in the bathroom.')+' CH = clear height.','Hatched: reinforced concrete. Zigzag: insulation. Open: light partitions. Wall build-ups are assumptions.'],True)
    open(f'{OUT}/plan-{f}.svg','w').write(s.svg(f'Penthouse, {n.lower()}, 1:50',f'{n} with room names and areas in square meters'))
for f in('lower','upper'): sheet(f)
