"""What a camera and a careful retoucher add: white balance, a soft glow round the lamps, a gentle curve, a little lens falloff, fine grain. No shape is touched."""
import sys,numpy as np; from PIL import Image; from scipy.ndimage import gaussian_filter
def run(a,b,seed):
    im=Image.open(a).convert('RGB'); assert im.size==(2400,1500),im.size; x=(np.asarray(im,'f4')/255)**2.2; lum=x@np.array([.2126,.7152,.0722],'f4')
    x*=np.array([.965,1.0,1.10],'f4'); hi=x*np.clip((lum-.62)/.38,0,1)[...,None]; g=sum(w*np.stack([gaussian_filter(hi[...,c],s) for c in range(3)],-1) for s,w in((6,.05),(28,.045),(90,.035))); x=x+g
    h,w=lum.shape; Y,X=np.mgrid[0:h,0:w]; r2=((X-w/2)/(w/2))**2+((Y-h/2)/(h/2))**2; x*=(1-.075*r2)[...,None]; y=np.clip(x,0,1)**(1/2.2); y=y+.11*(y-.5)*y*(1-y)*4*.9+.0; y=np.clip(y,0,1); m=y.mean(-1,keepdims=True); y=m+(y-m)*1.03
    n=gaussian_filter(np.random.default_rng(seed).normal(0,1,(h,w)),.7).astype('f4'); n/=n.std(); y+=(n*.0075*(1-.6*m[...,0]))[...,None]; Image.fromarray((np.clip(y,0,1)*255+.5).astype('u1')).save(b,optimize=True)
W=sys.argv[1]
for i,n in enumerate(('living-room','from-the-gallery','main-bedroom')): run(f'{W}/renders/final{i}.png',f'{W}/out/render-{i+1}-{n}.png',i)
