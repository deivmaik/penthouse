"""Section A-A through the double height, looking east, as an architect's drawing from spec.py. A3, 1:50. Black and white, line weights only."""
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from draw import *; import spec as S
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); s=Sheet(420,297,50,82,196); N=12.4; X=lambda y:N-y   # north on the left, the glass on the right
U=S.LEVEL['upper']; CR=S.ROOF_CEIL; LC=S.LOW_CEIL; RT=CR+S.ROOF_T
def R(y0,z0,y1,z1,fill='none',w=FINE,**k): s.rect(X(y1),z0,X(y0),z1,fill,w=w,**k)
def L(y0,z0,y1,z1,w=FINE,dash=None,stroke=INK): s.line(X(y0),z0,X(y1),z1,w,dash,stroke)
def P(q,fill='none',w=FINE,close=True): s.poly([(X(y),z) for y,z in q],fill,w=w,close=close)
def reg(*b): return unary_union([SB(X(y1),z0,X(y0),z1) for y0,z0,y1,z1 in b])
# ---- beyond the cut: the walnut wall with its joints and openings
for k in range(1,11):
    y=k*1.2
    for z0,z1 in(((0,CR),) if y<8.8 else ((0,LC),(U,CR))): L(y,z0,y,z1,.05,stroke='#888')
for y0,z0,y1,z1 in((.5,0,2.7,2.6),(9.6,0,11.8,2.6),(9.5,U,10.9,U+2.6)): R(y0,z0,y1,z1,'#fff',EDGE); R(y0+.02,z0,y1-.02,z1-.02,w=HAIR)
L(.5,2.6,2.7,0,HAIR,'1.4 1'); L(.5,0,2.7,2.6,HAIR,'1.4 1'); L(9.6,2.6,11.8,0,HAIR,'1.4 1'); L(9.6,0,11.8,2.6,HAIR,'1.4 1'); L(9.5,U+2.6,10.9,U,HAIR,'1.4 1'); L(9.5,U,10.9,U+2.6,HAIR,'1.4 1')
# glazing seen beyond, curtain, ceiling plate
for y in(-.15,0): L(y,0,y,CR,EDGE)
for k in range(5): L(.115+k*.027,.015,.115+k*.027,CR-.02,HAIR)
# ---- stair: treads out of the wall, glass, rail
Y=S.STAIR_Y0; ty=lambda i:Y+(i-1)*S.GOING; zb=lambda y:(y-Y)/S.GOING*S.RISE+S.RISE
for i in range(1,S.RISERS): R(ty(i),i*S.RISE-S.TREAD_T,ty(i)+S.TREAD,i*S.RISE,'#fff',.2)
yb,yt=ty(1)+.05,8.80; P([(yb,zb(yb)-.16),(yt,zb(yt)-.34),(yt,U+S.GUARD_H-.02),(yt-.45,zb(yt-.45)+.88),(yb,zb(yb)+.88)],w=.13)
for o in(.88,.92): P([(yb,zb(yb)+o),(yt-.45,zb(yt-.45)+o),(yt,U+S.GUARD_H-.02+(o-.88))],w=.18,close=False)
# ---- vase, piano, lamp
P([(9.35-.0,0)]) if 0 else None
def lath(y,z,pr,**k): P([(y+a,z+h) for a,h in pr]+[(y-a,z+h) for a,h in pr[::-1]],'#fff',**k)
lath(3.62,0,[(.12,0),(.17,.05),(.20,.22),(.17,.42),(.09,.55),(.075,.60),(.085,.63)])
for a,h in((-.28,1.5),(-.12,1.72),(.05,1.78),(.2,1.6),(.32,1.35)): P([(3.62,.63),(3.62+a*.35,.63+(h-.63)*.5),(3.62+a,h)],w=HAIR,close=False)
for y in(1.37,2.03): R(y-.018,0,y+.018,.39,'#fff')
R(1.30,.38,2.10,.48,'#fff',r=.03)
for y in(1.12,2.28,1.25): R(y-.035,.07,y+.035,.60,'#fff'); s.ell(X(y),.035,.035)
R(1.58,.08,1.82,.14,'#fff'); L(1.66,.14,1.66,.6,HAIR); L(1.74,.14,1.74,.6,HAIR); R(.95,.60,2.45,.955,'#fff',.18)
c,n=math.cos(math.radians(38)),math.sin(math.radians(38)); P([(.95,.957),(.95+1.5*c,.957+1.5*n),(.95+1.5*c-.023*n,.98+1.5*n),(.95-.023*n,.98)],'#fff',.18); L(2.30,.95,.95+1.3*c,.957+1.3*n)
R(1.455,0,1.485,1.30,'#fff'); R(1.32,0,1.62,.025,'#fff'); P([(1.28,1.30),(1.66,1.30),(1.625,1.58),(1.315,1.58)],'#fff')
# ---- sofa seen from the front, tables, chair, side table
R(3.22,.02,7.18,.12,'#fff'); R(3.12,.12,7.28,.29,'#fff',r=.05); R(3.10,.28,7.30,.67,'#fff',.18,r=.08)
for k in range(3): R(3.42+k*1.187,.38,3.42+(k+1)*1.187-.012,.725,'#fff',r=.09); R(3.40+k*1.2,.26,3.40+(k+1)*1.2-.01,.43,'#fff',r=.055)
R(3.10,.20,3.38,.49,'#fff',.18,r=.085); R(7.02,.20,7.30,.49,'#fff',.18,r=.085); R(4.05,.02,5.35,.34,'#fff',.18); R(5.475,.02,6.425,.27,'#fff',.18)
lath(5.02,.34,[(.05,0),(.09,.008),(.17,.05),(.20,.085)]); R(4.28,.34,4.52,.37,'#fff'); R(4.30,.37,4.50,.405,'#fff'); lath(5.95,.27,[(.06,0),(.16,.02),(.20,.045)])
def chair(y,z,d=1): # side view of the round lounge chair, facing +y when d = 1
    q=lambda a:y+a*d; R(y-.24,z,y+.24,z+.02,'#fff'); R(y-.05,z+.02,y+.05,z+.16,'#fff'); P([(q(-.40),z+.18),(q(-.43),z+.42),(q(-.42),z+.64),(q(-.37),z+.70),(q(-.27),z+.70),(q(-.05),z+.66),(q(.14),z+.58),(q(.20),z+.50),(q(.20),z+.24),(q(.12),z+.16),(q(-.34),z+.14)],'#fff',.18); R(min(q(.10),q(.44)),z+.25,max(q(.10),q(.44)),z+.43,'#fff',.18,r=.07)
chair(1.95,.02); R(1.832,.04,1.868,.46,'#fff'); R(1.71,.02,1.99,.04,'#fff'); R(1.65,.46,2.05,.48,'#fff',.18); chair(11.25,0,-1); chair(11.05,U,-1)
# ---- chandelier: the nine discs in true projection
C=S.CHANDELIER; R(C['y']-.42,CR-.03,C['y']+.42,CR,'#fff',.18); D=[]
for k in range(9):
    t=k/8; a=math.radians(k*84+20); r=.28+.52*math.sin(math.pi*(t*.8+.15)); z=C['z0']+.3145+(C['z1']-C['z0']-.569)*t; rad=[.30,.22,.27,.20,.31,.23,.26,.19,.24][k]; f=a+.9+.35*k; D.append((C['x']+r*math.cos(a),C['y']+r*math.sin(a),z,rad,abs(math.sin(f)),C['y']+.30*math.sin(a)))
for x,y,z,q,w,cy in sorted(D,reverse=True): P([(y,z+q),(cy+(y-cy)*.55,z+q+(CR-z-q)*.5),(cy,CR-.03)],w=HAIR,close=False); s.ell(X(y),z,max(q*w,.02),q,'#fff',.2); s.ell(X(y),z,max(q*w-.018,.006),q-.018,w=HAIR)
# ---- cut: desk, shelves with books, rugs
def shelf(z0,z1,rows):
    R(12.38,z0,N,z1,'#fff',EDGE)
    for j in range(1,rows+1): z=z0+(z1-z0)*j/rows; R(12.02,z-.015,12.38,min(z+.015,z1),'#fff',EDGE); 
    for j in range(1,rows):
        z=z0+(z1-z0)*j/rows+.015; h=(.29,.24,.31,.22,.27,.25)[j%6]; b=(.20,.17,.22,.16,.19,.21)[j%6]; R(12.35-b,z,12.35,z+h,'#fff',HAIR)
    R(12.02,z0,12.38,z0+(z1-z0)/rows-.015,'#fff',FINE)
shelf(0,LC,6); shelf(U,CR,7)
R(9.70,U,10.40,U+.70,'#fff',.18); R(9.75,U+.60,10.42,U+.70,'#fff'); R(9.625,U+.70,10.475,U+.74,'#fff',.35); R(9.84,U+.74,10.06,U+.80,'#fff')
R(1.65,0,7.65,.03,'#fff',HAIR); R(10.15,0,11.95,.024,'#fff',HAIR); R(9.05,U,11.65,U+.024,'#fff',HAIR)
# ---- cut: structure. finish, concrete, insulation, cladding
conc=reg((-.02,-.40,12.65,-.08),(N,-.40,12.65,RT-.20),(8.8,3.28,12.65,3.52),(-.02,CR+.0,12.65,CR+.25),(-.15,CR,0,CR+.25),(-.15,-.40,0,-.0))
s.shape(reg((-.15,-.40,12.90,0),(N,-.40,12.90,RT),(8.8,LC,12.5,U),(-.15,CR,12.90,RT)),'#fff',0); s.hatch(conc); s.shape(conc,'none',CUT)
s.insul(X(12.84),-.40,X(12.65),RT-.02); R(12.65,-.40,12.84,RT,w=HAIR); R(12.84,-.40,12.90,RT,'#fff',EDGE)                       # north wall
s.insul(X(12.65),CR+.25,X(.15),CR+.42); R(.15,CR+.25,12.65,CR+.42,w=HAIR); R(.15,CR+.42,12.65,RT,'#fff',EDGE)                  # roof
for y0,y1 in((-.15,.15),(12.65,12.90)): R(y0,CR+.25,y1,RT+.45,'#fff',EDGE); s.insul(X(y1-.05),CR+.28,X(y0+.05),RT+.40); R(y0-.02,RT+.45,y1+.02,RT+.50,'#fff',CUT)
R(0,-.08,N,-.02,'#fff',HAIR); R(0,-.02,N,0,'#fff',EDGE); R(8.8,3.52,N,U-.02,'#fff',HAIR); R(8.8,U-.02,N,U,'#fff',EDGE); R(8.8,LC,N,LC+.025,'#fff',EDGE); L(8.8,LC,8.8,3.28,EDGE); R(8.77,LC,8.80,U+.01,'#fff',EDGE)
for y in(9.4,10.0,10.6,11.2,11.8): L(y,LC+.025,y,3.28,HAIR)
L(0,0,8.8,0,CUT); L(8.8,0,12.02,0,CUT); L(8.8,U,12.02,U,CUT); L(0,CR,12.02,CR,CUT); L(8.8,LC,12.02,LC,CUT)
# glass, guard
R(-.095,.06,-.082,CR-.06,'#fff',.18); R(-.068,.06,-.055,CR-.06,'#fff',.18)
for z0,z1 in((0,.06),(S.TRANSOM_LIVING-.025,S.TRANSOM_LIVING+.025),(CR-.06,CR)): R(-.14,z0,-.01,z1,INK,0)
R(8.80,U,8.865,U+.07,INK,0); R(8.826,U+.07,8.838,U+S.GUARD_H-.02,'#fff',.18); s.ell(X(8.832),U+S.GUARD_H,.019,fill='#000',w=.1)
# building goes on below
for y in(12.90,12.65,N,0,-.15): L(y,-.40,y,-.78,EDGE)
s.poly([(X(13.25),-.78),(X(6.6),-.78),(X(6.5),-.66),(X(6.3),-.90),(X(6.2),-.78),(X(-.5),-.78)],w=.18,close=False)
# ---- grid axes, levels, dimension chains
for y,n in((-.075,'1'),(6.475,'2'),(12.65,'3')): s.axis(X(y),n,True,-.9,8.75)
s.chain([X(q) for q in(12.65,6.475,-.075)],-1.50,ext=-.80); s.chain([X(12.90),X(-.15)],-1.88,ext=-.80); s.chain([X(q) for q in(12.90,N,8.8,0,-.15)],-1.12,ext=-.80)
l=X(12.90)-.38; s.chain([-.40,0,LC,U,CR,RT,RT+.50],l,False,ext=X(12.90)); s.chain([0,U,RT],l-.40,False,ext=X(12.90))
r=X(-.17)+.42; s.chain([0,S.TRANSOM_LIVING,CR],r,False,ext=X(-.17),side=-1); s.chain([0,CR],r+.40,False,ext=X(-.17),side=-1,size=2.6); s.chain([0,RT+.50],r+.80,False,ext=X(-.17),side=-1)
def lev(z,t,n):
    x,y=s.p(X(-.17)+1.75,z); s.raw(f'<path d="M{x-4} {y}h24M{x} {y}l-1.7 -2.6h3.4Z" fill="#fff" stroke="#000" stroke-width=".18"/>'); s.text(x+2.8,y-.9,t,2.6,500,'start',mm=True,halo=False); s.text(x+2.8,y+2.8,n,1.9,400,'start',mm=True,halo=False)
lev(0,'±0.00','lower floor'); lev(U,'+3.60','upper floor'); lev(CR,'+7.00','ceiling'); lev(RT+.50,'+7.95','parapet')
s.chain([X(8.8),X(Y)],1.02,size=2.1); s.text(X(7.75),.72,'20 R 0.180 / G 0.280',2.0); L(8.8,.9,8.8,LC,HAIR,'1.6 .9'); L(Y,.9,Y,1.15,HAIR)
s.chain([U,U+S.GUARD_H],X(9.05),False,size=2.0); s.chain([3.0,5.25,CR],X(3.35),False,size=2.1); L(5.3,3.0,3.3,3.0,HAIR,'1.6 .9'); L(4.6,5.25,3.3,5.25,HAIR,'1.6 .9'); s.text(X(3.95),3.0,'+3.00',2.1,500,dy=2.9); s.chain([0,2.6],X(.30),False,size=2.0) if 0 else None
def room(y,z,no,name,sub,q=2.8):
    w=len(no)*q*.62+2; a,b=s.p(X(y),z); s.raw(f'<rect x="{a-w/2:.2f}" y="{b-q*2.15:.2f}" width="{w:.2f}" height="{q*1.35:.2f}" fill="#fff" stroke="#000" stroke-width=".18"/>'); s.text(X(y),z,no,q*.86,dy=-q*1.12,halo=False); s.text(X(y),z,name,q,600,dy=q*.55); s.text(X(y),z,sub,q*.8,dy=q*1.65)
room(1.75,5.3,'01','Living room','CH 7.00',3.4); room(8.0+2.2,6.55,'11','Study','CH 3.40',2.3) if 0 else room(11.35,6.5,'11','Study','CH 3.40',2.3); room(9.2,2.55,'01','Library','CH 3.20',2.3) 
s.frame('A-201','Section A–A','A3',['Section A–A through the double height, looking east to the stone stair.','Hatched: reinforced concrete. Zigzag: insulation.','Thicknesses are design assumptions, not engineered.'])
open(W+'/out/section.svg','w').write(s.svg('Penthouse, section A-A through the double height, 1:50','Section looking east with sizes in meters'))
