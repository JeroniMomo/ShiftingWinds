import sys,os
from PIL import Image
import pillow_heif
pillow_heif.register_heif_opener()
src,dst=sys.argv[1],sys.argv[2]
for f in sorted(os.listdir(src)):
    if not f.upper().endswith('.HEIC'): continue
    im=Image.open(os.path.join(src,f)); im=im.convert('RGB')
    im.save(os.path.join(dst,f[:-5]+'.jpg'),quality=92)
    t=im.copy(); t.thumbnail((900,900)); t.save(os.path.join(dst,'thumb_'+f[:-5]+'.jpg'),quality=85)
    print(f,im.size)
