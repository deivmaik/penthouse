# Tileable material pictures, made from noise. Sizes in metres are in model.py (UV scale).
import numpy as np, sys, os
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
T=sys.argv[1]
def noise(h,w,sy,sx,seed,beta=0):
    """periodic gaussian noise, correlation length sy,sx pixels, normalised"""
    r=np.random.default_rng(seed); f=np.fft.rfft2(r.standard_normal((h,w)).astype(np.float32))
    ky=np.fft.fftfreq(h)[:,None]; kx=np.fft.rfftfreq(w)[None,:]
    k2=(ky*sy)**2+(kx*sx)**2
    a=np.exp(-k2*19.7/2) if beta==0 else 1/(1e-3+k2*40)**(beta/2)
    n=np.fft.irfft2(f*a,s=(h,w)); n-=n.mean(); return (n/n.std()).astype(np.float32)
def save(n,a,q=92): Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f'{T}/{n}.jpg',quality=q,subsampling=0)
def lerp(a,b,t): return a+(b-a)*t[...,None]
C=lambda *h:[np.array([int(x[i:i+2],16)/255 for i in (0,2,4)],np.float32) for x in h]
def walnut(name,seed,cols,panels,w=2048,h=2048):
    # grain runs along the picture's height; each board is cut from its own place in the log
    pw=w//panels; out=np.zeros((h,w,3),np.float32); a,b,c=C(*cols); rng=np.random.default_rng(seed)
    for p in range(panels):
        x=(np.arange(pw)/pw-.5)[None,:]*np.ones((h,1)); wob=noise(h,pw,900,300,seed+p)*.10+noise(h,pw,260,70,seed+50+p)*.018
        off=rng.uniform(-.25,.25); depth=rng.uniform(.10,.35)+noise(h,pw,1500,4000,seed+90+p)*.09
        r=np.sqrt((x+off+wob)**2+depth**2)
        ring=(r*rng.uniform(15,21))%1; line=np.exp(-((ring-.86)/.10)**2)+.35*ring
        fine=noise(h,pw,220,1.4,seed+20+p); pore=np.clip(noise(h,pw,46,1.1,seed+30+p)-1.35,0,None)
        t=np.clip(.36+.40*line+.075*fine+.06*noise(h,pw,700,60,seed+40+p),0,1.1)
        col=np.where((t<.5)[...,None],lerp(a,b,np.clip(t*2,0,1)),lerp(b,c,np.clip(t*2-1,0,1)))
        col*= (1-.16*np.clip(pore,0,2))[...,None]*rng.uniform(.93,1.07)
        col[:,:2]*=.42; out[:,p*pw:p*pw+pw]=col
    save(name,out)
def marble():
    # one wall, 8.8 x 7.0 m, four bookmatched leaves 2.2 m wide
    h,w=2800,880; A,B,G,D=C('ece7de','d9d2c6','a58a5f','5f5c5b')
    x=np.arange(w)[None,:]*np.ones((h,1)); y=np.arange(h)[:,None]*np.ones((1,w))
    big=noise(h*1,w*2,520,300,3)[:,:w]; mid=noise(h,w*2,150,90,4)[:,:w]; sm=noise(h,w*2,34,22,5)[:,:w]; tiny=noise(h,w*2,7,6,6)[:,:w]
    base=lerp(A,B,np.clip(.35+.22*big+.12*mid,0,1)); img=base
    def veins(img,ang,per,warp,width,col,seed,op):
        u=(x*np.cos(ang)+y*np.sin(ang))/per+warp*big+.42*warp*mid+.12*sm*warp
        d=np.abs((u%1)-.5)*per; mod=np.clip(.55+.5*noise(h,w*2,260,160,seed)[:,:w],0,1.2)
        wd=width*(.35+mod*1.2); core=np.exp(-(d/wd)**1.3)*op*np.clip(mod+.1,0,1); halo=np.exp(-(d/(wd*7))**2)*.26*op*mod
        img=lerp(img,col*.55+A*.45,np.clip(halo,0,1)); return lerp(img,col,np.clip(core,0,1))
    img=veins(img,.62,520,.42,5.5,D,11,.85); img=veins(img,.95,300,.55,2.0,D,12,.55); img=veins(img,.50,640,.50,3.6,G,13,.80); img=veins(img,2.25,560,.6,1.3,G,14,.45)
    img*= (1+.012*tiny+.012*sm)[...,None]
    full=np.concatenate([img,img[:,::-1],img,img[:,::-1]],1)
    for i in (880,1760,2640): full[:,i-1:i+1]*=.72
    save('marble',full,93)
def stone(name,seed,cols,vein,w=2048,h=2048,joint=0):
    a,b=C(*cols[:2]); n=.5+.17*noise(h,w,300,420,seed)+.11*noise(h,w,40,120,seed+1)+.06*noise(h,w,6,9,seed+2)
    img=lerp(a,b,np.clip(n,0,1)); f=np.clip(noise(h,w,5,7,seed+3)-1.7,0,1); img*=(1-.22*f)[...,None]
    if vein is not None:
        v=C(vein)[0]; u=np.abs(noise(h,w,240,300,seed+4)+.28*noise(h,w,40,46,seed+5)); img=lerp(img,v,np.exp(-(u/.035)**1.2)*np.clip(.35+.4*noise(h,w,200,200,seed+6),0,.8))
    if joint:
        k=w//joint; rng=np.random.default_rng(seed)
        for i in range(joint):
            for j in range(joint): img[i*k:(i+1)*k,j*k:(j+1)*k]*=rng.uniform(.965,1.03)
        for i in range(joint): img[i*k:i*k+3]*=.62; img[:,i*k:i*k+3]*=.62
    save(name,img)
def cloth(name,seed,cols,kind,w=1024,h=1024):
    a,b=C(*cols); y,x=np.mgrid[0:h,0:w]
    if kind=='boucle': n=.5+.20*noise(h,w,5.5,5.5,seed)+.13*noise(h,w,14,14,seed+1)+.05*noise(h,w,90,90,seed+2)
    elif kind=='linen': n=.5+.13*noise(h,w,40,1.3,seed)+.13*noise(h,w,1.3,40,seed+1)+.05*np.sin(x*np.pi/2)*np.sin(y*np.pi/2)
    else: n=.5+.17*noise(h,w,2.6,2.6,seed)+.10*noise(h,w,60,60,seed+1)+.05*noise(h,w,2,150,seed+2)
    save(name,lerp(a,b,np.clip(n,0,1)))
jobs=[(walnut,('walnut',7,('2c1a11','4a2d1d','73492e'),4)),(walnut,('walnut_floor',21,('4a3222','6b4a32','8d6748'),8)),(marble,()),
 (stone,('limestone',31,('b9ae9d','cfc6b7'),None,2048,2048,2)),(stone,('tread',35,('a99f90','c9c0b2'),'e3dccf')),(stone,('blackstone',41,('17171a','28272a'),'8d8478')),(stone,('tubstone',51,('c9bfae','ded6c8'),'a89a84')),
 (cloth,('boucle',61,('b9aea0','efe8dc'),'boucle')),(cloth,('linen',71,('9f9384','cfc5b6'),'linen')),(cloth,('rug',81,('9b8f80','cdc3b4'),'rug')),(cloth,('wool',91,('5d5347','8b7f70'),'boucle'))]
def run(j): j[0](*j[1]); return j[1][0] if j[1] else 'marble'
if __name__=='__main__':
    with ProcessPoolExecutor(5) as ex: print(list(ex.map(run,jobs)))
    ims=[Image.open(f'{T}/{n}.jpg').resize((480,480)) for n in ('walnut','walnut_floor','marble','limestone','tread','blackstone','tubstone','boucle','linen','rug')]
    s=Image.new('RGB',(2400,960)); [s.paste(im,(i%5*480,i//5*480)) for i,im in enumerate(ims)]; s.save(f'{T}/_sheet.png')
