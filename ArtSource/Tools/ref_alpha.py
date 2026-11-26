# Concepts de personajes -> PNG con fondo transparente y recortados a lo pintado
import sys,os,numpy as np
from PIL import Image
d=sys.argv[1]
for f in sorted(os.listdir(d)):
    if not f.endswith('.webp'): continue
    im=Image.open(os.path.join(d,f)).convert('RGB'); a=np.asarray(im).astype(np.float32)/255
    wht=a.min(2)                         # 1 en blanco puro
    alpha=np.clip((1-wht)/0.12,0,1)      # todo lo que no es casi blanco
    ys,xs=np.nonzero(alpha>0.05); box=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    rgba=np.dstack([a,alpha]); out=Image.fromarray((rgba*255).astype(np.uint8),'RGBA')
    out.save(os.path.join(d,f[:-5]+'.png'))
    print(f, im.size, 'pintado', box)
