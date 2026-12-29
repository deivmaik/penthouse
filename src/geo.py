"""Just enough plane geometry for walls drawn with straight, square edges: a region is a point test plus the coordinates where it may change."""
import math
from functools import reduce
class Region:
    def __init__(s,xs,ys,f): s.xs,s.ys,s.f=sorted(set(xs)),sorted(set(ys)),f
    def union(a,b): return Region(a.xs+b.xs,a.ys+b.ys,lambda x,y:a.f(x,y) or b.f(x,y))
    def difference(a,b): return Region(a.xs+b.xs,a.ys+b.ys,lambda x,y:a.f(x,y) and not b.f(x,y))
    def cells(s):
        for y0,y1 in zip(s.ys,s.ys[1:]):
            if y1-y0<1e-7: continue
            run=None
            for x0,x1 in zip(s.xs,s.xs[1:]):
                if x1-x0<1e-7: continue
                if s.f((x0+x1)/2,(y0+y1)/2): run=(run[0] if run else x0,x1)
                elif run: yield run[0],y0,run[1],y1; run=None
            if run: yield run[0],y0,run[1],y1
    @property
    def bounds(s): c=list(s.cells()); return min(q[0] for q in c),min(q[1] for q in c),max(q[2] for q in c),max(q[3] for q in c)
    def outline(s):
        e=1e-5; out=[]
        for A,B,g in((s.xs,s.ys,lambda a,b:s.f(a,b)),(s.ys,s.xs,lambda a,b:s.f(b,a))):
            for a in A:
                run=None
                for b0,b1 in zip(B,B[1:]):
                    if b1-b0<1e-7: continue
                    m=(b0+b1)/2; edge=g(a-e,m)!=g(a+e,m)
                    if edge: run=(run[0] if run else b0,b1)
                    elif run: out.append((a,run)); run=None
                if run: out.append((a,run))
            if A is s.xs: v=[[(a,r[0]),(a,r[1])] for a,r in out]; out=[]
        return v+[[(r[0],a),(r[1],a)] for a,r in out]
def rect(x0,y0,x1,y1): return Region([x0,x1],[y0,y1],lambda x,y:x0<x<x1 and y0<y<y1)
def union(l): return reduce(lambda a,b:a.union(b),l)
def polygon(p):
    def f(x,y):
        c=False
        for (a,b),(d,e) in zip(p,p[1:]+p[:1]):
            if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
        return c
    return Region([q[0] for q in p],[q[1] for q in p],f)
def clip(lines,r,inside=True):
    out=[]
    for l in lines:
        for (x0,y0),(x1,y1) in zip(l,l[1:]):
            dx,dy=x1-x0,y1-y0; t={0.,1.}
            if abs(dx)>1e-9: t|={(x-x0)/dx for x in r.xs}
            if abs(dy)>1e-9: t|={(y-y0)/dy for y in r.ys}
            t=sorted(q for q in t if 0<=q<=1); run=None
            for a,b in zip(t,t[1:]):
                if b-a<1e-9: continue
                m=(a+b)/2
                if r.f(x0+dx*m,y0+dy*m)==inside: run=(run[0] if run else a,b)
                elif run: out.append(run+(x0,y0,dx,dy)); run=None
            if run: out.append(run+(x0,y0,dx,dy))
    return [[(x+dx*a,y+dy*a),(x+dx*b,y+dy*b)] for a,b,x,y,dx,dy in out]
