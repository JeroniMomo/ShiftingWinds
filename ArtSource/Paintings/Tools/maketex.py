import sys,os
import numpy as np
from PIL import Image,ImageFilter
d,out=sys.argv[1],sys.argv[2]
os.makedirs(out,exist_ok=True)
def seamless(a):
    h,w=a.shape[:2]
    def ramp(n):
        t=1-np.abs(np.linspace(-1,1,n)); t=np.clip(t*1.6,0,1); return t*t*(3-2*t)
    mx=ramp(w)[None,:]; my=ramp(h)[:,None]
    if a.ndim==3: mx=mx[...,None]; my=my[...,None]
    a=a*mx+np.roll(a,w//2,1)*(1-mx)
    a=a*my+np.roll(a,h//2,0)*(1-my)
    return a
def blur(a,s):
    im=Image.fromarray(np.clip(a*255,0,255).astype(np.uint8)); return np.asarray(im.filter(ImageFilter.GaussianBlur(s))).astype(np.float32)/255
def normal(h,strength):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*0.5; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*0.5
    n=np.dstack([-dx*strength,-dy*strength,np.ones_like(h)])  # DirectX (UE)
    n/=np.linalg.norm(n,axis=2,keepdims=True)
    return (n*0.5+0.5)
def go(name,src,box,size,strength,rot=0,gray=False):
    im=Image.open(os.path.join(d,src)).crop(box)
    if rot: im=im.rotate(rot,expand=True)
    im=im.resize((size,size),Image.LANCZOS)
    a=np.asarray(im).astype(np.float32)/255
    a=seamless(a)
    lum=a@np.array([0.299,0.587,0.114],np.float32)
    hp=lum-blur(lum,size/40)+0.5          # quitar luz de baja frecuencia
    hp=blur(hp,1.0)
    if gray:
        g=(hp-hp.min())/(hp.max()-hp.min())
        Image.fromarray((g*255).astype(np.uint8)).save(os.path.join(out,name+'_Mask.png'))
    else:
        # quitar degradado de iluminacion de la foto en el color
        low=np.dstack([blur(a[...,c],size/6) for c in range(3)]); mean=a.reshape(-1,3).mean(0)
        col=np.clip(a-low+mean,0,1)
        Image.fromarray((col*255).astype(np.uint8)).save(os.path.join(out,name+'_BC.png'))
    Image.fromarray((normal(hp,strength)*255).astype(np.uint8)).save(os.path.join(out,name+'_N.png'))
    print(name,'ok')
go('T_Paint_Wall','IMG_0724.jpg',(600,1200,2600,3200),2048,60.0)
go('T_Paint_Ground','IMG_0725.jpg',(1100,500,2650,2050),1024,35.0)
go('T_Paint_Stroke','IMG_0729.jpg',(1850,2000,2850,2900),1024,35.0,rot=90,gray=True)
