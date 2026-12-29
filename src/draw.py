"""Architect's drawing kit. Black on white. Outside: millimetres on paper. Inside: metres.
Pens: cut 0.50, edge 0.25, furniture 0.13, hatch and dimensions 0.09."""
import math
from geo import rect as SB, union as unary_union, polygon as Polygon, clip
INK='#000'; GREY='#777'; PAPER='#fff'
FONT="'Helvetica Neue',Helvetica,Arial,sans-serif"
CUT,EDGE,FINE,HAIR=.5,.25,.13,.09
class Sheet:
    def __init__(s,w,h,scale,ox,oy): s.w,s.h,s.k,s.ox,s.oy,s.scale=w,h,1000/scale,ox,oy,scale; s.e=[]
    def p(s,x,y): return s.ox+x*s.k, s.oy-y*s.k
    def raw(s,t): s.e.append(t)
    def st(s,fill,stroke,w,dash): return f'fill="{fill}" stroke="{stroke}" stroke-width="{w}"'+(f' stroke-dasharray="{dash}"' if dash else '')+' stroke-linejoin="round"'
    def poly(s,pts,fill='none',stroke=INK,w=FINE,dash=None,close=True): s.raw('<path d="M'+'L'.join('%.3f %.3f'%s.p(*q) for q in pts)+('Z' if close else '')+f'" {s.st(fill,stroke,w,dash)}/>')
    def rect(s,x0,y0,x1,y1,fill='none',stroke=INK,w=FINE,dash=None,r=0):
        a,b=s.p(min(x0,x1),max(y0,y1)); s.raw(f'<rect x="{a:.3f}" y="{b:.3f}" width="{abs(x1-x0)*s.k:.3f}" height="{abs(y1-y0)*s.k:.3f}" rx="{r*s.k:.2f}" {s.st(fill,stroke,w,dash)}/>')
    def line(s,x0,y0,x1,y1,w=FINE,dash=None,stroke=INK): s.poly([(x0,y0),(x1,y1)],stroke=stroke,w=w,dash=dash,close=False)
    def ell(s,x,y,rx,ry=None,fill='none',w=FINE,dash=None,stroke=INK): a,b=s.p(x,y); s.raw(f'<ellipse cx="{a:.3f}" cy="{b:.3f}" rx="{rx*s.k:.3f}" ry="{(ry or rx)*s.k:.3f}" {s.st(fill,stroke,w,dash)}/>')
    def shape(s,g,fill='none',w=CUT,stroke=INK):
        if fill!='none': [s.rect(*c,fill,fill,.05) for c in g.cells()]
        if w: s.lines(g.outline(),w,stroke,'square')
    def lines(s,L,w=HAIR,stroke=INK,cap='butt'):
        d=''.join('M'+'L'.join('%.3f %.3f'%s.p(*c) for c in q) for q in L); d and s.raw(f'<path d="{d}" {s.st("none",stroke,w,None)} stroke-linecap="{cap}"/>')
    def hatch(s,g,step=1.3,w=HAIR):
        """45 degree lines: reinforced concrete"""
        x0,y0,x1,y1=g.bounds; t=step/s.k*math.sqrt(2); H=y1-y0; o=math.floor((x0-H)/t)*t; L=[]
        while o<x1: L.append([(o,y0),(o+H,y1)]); o+=t
        s.lines(clip(L,g),w)
    def insul(s,x0,y0,x1,y1,gap=None,w=HAIR):
        """zigzag across the thickness: insulation. gap = shape to leave out"""
        hz=(x1-x0)>(y1-y0); T=(y1-y0) if hz else (x1-x0); L=(x1-x0) if hz else (y1-y0); n=max(2,round(L/(T*.55))); P=[]
        for i in range(n+1): u=L*i/n; v=T if i%2 else 0; P.append((x0+u,y0+v) if hz else (x0+v,y0+u))
        s.lines(clip([P],gap,False) if gap is not None else [P],w)
    def text(s,x,y,t,size=2.5,weight=400,anchor='middle',rot=0,mm=False,dy=0,halo=True,fill=INK):
        a,b=(x,y) if mm else s.p(x,y); b+=dy; h=f' stroke="{PAPER}" stroke-width="{size*.5:.2f}" paint-order="stroke" stroke-linejoin="round"' if halo else ''
        s.raw(f'<text x="{a:.3f}" y="{b:.3f}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{h}'+(f' transform="rotate({rot} {a:.3f} {b:.3f})"' if rot else '')+f'>{t}</text>')
    def chain(s,vals,at,horiz=True,ext=None,size=2.3,side=1):
        """a dimension chain through vals; at = where the line sits; ext = where the witness lines begin. Short ones step aside"""
        P=(lambda t,q:(t,q)) if horiz else (lambda t,q:(q,t)); g=.95/s.k; o=1.6/s.k; s.line(*P(vals[0]-o,at),*P(vals[-1]+o,at),w=HAIR)
        for t in vals:
            x,y=P(t,at); s.line(x-g,y-g,x+g,y+g,w=.3)
            if ext is not None: d=math.copysign(1,at-ext); s.line(*P(t,ext+d*1.5/s.k),*P(t,at+d*1.5/s.k),w=HAIR)
        for i,(a,b) in enumerate(zip(vals,vals[1:])):
            tx=f'{b-a:.2f}'; short=(b-a)*s.k<len(tx)*size*.56+.8; z=size*.82 if short else size; m=(a+b)/2 if len(vals)>2 else a+(b-a)*.46; up=3.0 if short and (b-a)*s.k<len(tx)*z*.56 else 0
            if horiz: s.text(m,at,tx,z,dy=(-1.0-up*0) if side>0 else z+.7+up)if not up else s.text(m,at,tx,z,dy=z+.9 if side>0 else -1.0)
            else:
                x,y=s.p(at,m); s.text((x-1.0) if (side>0)!=bool(up) else x+z+.5,y,tx,z,rot=-90,mm=True)
    def axis(s,t,name,horiz,a,b,both=False):
        """grid axis: dash-dot line and a bubble. horiz: a vertical line at x = t"""
        p,q=((t,a),(t,b)) if horiz else ((a,t),(b,t)); s.line(*p,*q,w=HAIR,dash='7 1.2 .6 1.2'); r=3.6/s.k; x,y=(t,b+math.copysign(r,b-a)) if horiz else (b+math.copysign(r,b-a),t); s.ell(x,y,r,fill=PAPER,w=EDGE); s.text(x,y,name,3.2,500,dy=1.15,halo=False)
    def svg(s,title,desc): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}mm" height="{s.h}mm" viewBox="0 0 {s.w} {s.h}" role="img"><title>{title}</title><desc>{desc}</desc><rect width="{s.w}" height="{s.h}" fill="#fff"/>{"".join(s.e)}</svg>'
    def frame(s,no,name,fmt,notes,north=False):
        """border, title block, scale bar, view title"""
        W,H=s.w,s.h; s.raw(f'<rect x="10" y="10" width="{W-20}" height="{H-20}" fill="none" stroke="#000" stroke-width=".5"/>'); w=180; h=30; x,y=W-10-w,H-10-h
        s.raw(f'<path d="M{x} {H-10}V{y}H{W-10}M{x+84} {y}V{H-10}M{x+138} {y}V{H-10}M{x+84} {y+15}H{W-10}" fill="none" stroke="#000" stroke-width=".35"/>')
        def cell(a,b,l,v,z=3.6,wt=400): s.text(a,b,l,1.9,400,'start',mm=True,halo=False,fill='#444'); s.text(a,b+5.6 if z<6 else b+8.5,v,z,wt,'start',mm=True,halo=False)
        cell(x+3,y+4,'Project','Penthouse',7,500); s.text(x+3,y+17.6,'Duplex, top two floors of a tower',2.4,400,'start',mm=True,halo=False); s.text(x+3,y+22,'Concept design. Not for construction.',2.4,400,'start',mm=True,halo=False); s.text(x+3,y+26.4,'All sizes in meters, levels from the lower finished floor.',2.4,400,'start',mm=True,halo=False)
        cell(x+87,y+4,'Drawing',name,3.6,500); cell(x+87,y+19,'Scale',f'1:{s.scale} on {fmt}',3.6); cell(x+141,y+4,'Date','December 2026',3.6); cell(x+141,y+19,'Drawing no.',no,5,500)
        for i,n in enumerate(notes): s.text(16,H-14-(len(notes)-1-i)*3.7,n,2.3,400,'start',mm=True,halo=False)
        bx,by=(W*.36 if W>500 else x-112),H-22
        for i in range(5): s.raw(f'<rect x="{bx+i*s.k}" y="{by}" width="{s.k}" height="1.3" fill="{"#000" if i%2==0 else "#fff"}" stroke="#000" stroke-width=".13"/>')
        for i in range(6): s.text(bx+i*s.k,by+4.4,f'{i}'+(' m' if i==5 else ''),2.2,mm=True,halo=False)
        if north: nx,ny=x-16,H-24; s.raw(f'<circle cx="{nx}" cy="{ny}" r="6" fill="none" stroke="#000" stroke-width=".25"/><path d="M{nx} {ny-6}L{nx-3} {ny+5.2}L{nx} {ny+3}Z" fill="#000"/><path d="M{nx} {ny-6}L{nx+3} {ny+5.2}L{nx} {ny+3}Z" fill="#fff" stroke="#000" stroke-width=".2"/>'); s.text(nx,ny-7.2,'N',3,500,mm=True,halo=False)
