# Tapa de alcantarilla: recorta el disco de la cara de Reference/Manhole_2.jpg
import os,numpy as np
from PIL import Image,ImageFilter
CX,CY,R=507,722,410; HALF=430; SIZE=1024
im=Image.open('Reference/Manhole_2.jpg').convert('RGB').crop((CX-HALF,CY-HALF,CX+HALF,CY+HALF)).resize((SIZE,SIZE),Image.LANCZOS)
a=np.asarray(im).astype(np.float32)/255
def blur(x,s): return np.asarray(Image.fromarray(np.clip(x*255,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(s))).astype(np.float32)/255
lum=a@np.array([0.299,0.587,0.114],np.float32)
hp=blur(lum-blur(lum,SIZE/40)+0.5,1.0)
dx=(np.roll(hp,-1,1)-np.roll(hp,1,1))*0.5; dy=(np.roll(hp,-1,0)-np.roll(hp,1,0))*0.5
n=np.dstack([-dx*40,-dy*40,np.ones_like(hp)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
yy,xx=np.mgrid[0:SIZE,0:SIZE]; r=np.hypot(xx-SIZE/2+.5,yy-SIZE/2+.5)/(SIZE/2)*HALF
alpha=np.clip((R-r)/6+0.5,0,1)
out='Textures'
Image.fromarray((np.dstack([a,alpha])*255).astype(np.uint8),'RGBA').save(os.path.join(out,'T_Paint_Manhole_BC.png'))
Image.fromarray(((n*0.5+0.5)*255).astype(np.uint8)).save(os.path.join(out,'T_Paint_Manhole_N.png'))
print('ok')
