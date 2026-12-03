# Sondea las hojas de H27: alfa y cajas de los trazos por columnas
import bpy, numpy as np
D="C:/Jerónimo/02_Videojuegos/Unreal/ShiftingWinds/ArtSource/Paintings/Reference/UI/"
for n in ["UI_Keys_Line_F1","UI_Keys_Line_F2","UI_Keys_Line_F3","UI_Keys_Fill","UI_DigitsHand","UI_GoalFlag_F1","UI_GoalFlag_F2","UI_GoalFlag_F3"]:
    im=bpy.data.images.load(D+n+".png"); w,h=im.size
    p=np.empty(w*h*4,np.float32); im.pixels.foreach_get(p); p=p.reshape(h,w,4)[::-1]
    a=p[...,3]; m=a>0.1
    print("IMG",n,w,h,"alpha min/max",a.min(),a.max(),"frac",m.mean(),"rgb mean on",p[...,:3][m].mean(axis=0) if m.any() else None)
    cols=m.any(axis=0); xs=np.where(cols)[0]
    # runs of columns with gap > 40
    runs=[]; s=xs[0]; pr=xs[0]
    for x in xs[1:]:
        if x-pr>40: runs.append((s,pr)); s=x
        pr=x
    runs.append((s,pr))
    for x0,x1 in runs:
        ys=np.where(m[:,x0:x1+1].any(axis=1))[0]
        if (x1-x0)>15: print("  run",x0,x1,ys.min(),ys.max())
