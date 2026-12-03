# H27: recorta teclas (espacio, botón, ratón), cruz de «vacío», bandera de la meta y cifras a mano.
# Hojas en Reference/UI (PNG con alfa, 6517x3508). Salida en ArtSource/Export/UI.
import bpy, numpy as np
D="C:/Jerónimo/02_Videojuegos/Unreal/ShiftingWinds/ArtSource/Paintings/Reference/UI/"
O="C:/Jerónimo/02_Videojuegos/Unreal/ShiftingWinds/ArtSource/Export/UI/"
def load(n):
    im=bpy.data.images.load(D+n+".png"); w,h=im.size
    p=np.empty(w*h*4,np.float32); im.pixels.foreach_get(p)
    return p.reshape(h,w,4)[::-1].copy()
def bbox(a,x0,x1,y0,y1,th=0.05):
    m=a[y0:y1,x0:x1]>th
    ys=np.where(m.any(axis=1))[0]; xs=np.where(m.any(axis=0))[0]
    return x0+xs.min(),y0+ys.min(),x0+xs.max()+1,y0+ys.max()+1
def over(top,bot):  # straight alpha, top over bottom
    ta=top[...,3:4]; ba=bot[...,3:4]; oa=ta+ba*(1-ta)
    oc=(top[...,:3]*ta+bot[...,:3]*ba*(1-ta))/np.maximum(oa,1e-4)
    return np.dstack([oc,oa])
def save(arr,name,tw,th):
    h,w,_=arr.shape
    pm=arr.copy(); pm[...,:3]*=pm[...,3:4]   # premultiplied para escalar sin halo
    im=bpy.data.images.new(name,w,h,alpha=True,float_buffer=True)
    im.pixels.foreach_set(pm[::-1].ravel()); im.scale(tw,th)
    p=np.empty(tw*th*4,np.float32); im.pixels.foreach_get(p); p=p.reshape(th,tw,4)
    a=p[...,3:4]; p[...,:3]=np.where(a>1e-4,p[...,:3]/np.maximum(a,1e-4),0)
    out=bpy.data.images.new(name+"_o",tw,th,alpha=True)
    out.pixels.foreach_set(np.clip(p,0,1).ravel())
    out.filepath_raw=O+name+".png"; out.file_format='PNG'; out.save()
    print("OUT",name,tw,th)
def strip(frames,name,mx,pad=12):
    H,W,_=frames[0].shape
    bs=[]
    for f in frames: bs.append(f)
    x0=y0=10**9; x1=y1=0
    for f in frames:
        a,b,c,d=f_b=f_box[id(f)]
        x0=min(x0,a);y0=min(y0,b);x1=max(x1,c);y1=max(y1,d)
    x0-=pad;y0-=pad;x1+=pad;y1+=pad
    cut=[f[y0:y1,x0:x1] for f in frames]
    w,h=x1-x0,y1-y0; k=mx/max(w,h); fw,fh=round(w*k),round(h*k)
    save(np.concatenate(cut,axis=1),name,fw*len(frames),fh)
    return fw,fh

f_box={}
L=[load("UI_Keys_Line_F%d"%i) for i in (1,2,3)]
F=load("UI_Keys_Fill")
F[1150:]=0  # manchas sueltas de la hoja de relleno
for name,(xa,xb) in {"Key_Space":(60,1150),"Key_Pad":(1480,2220),"Key_Mouse":(2560,3200)}.items():
    fr=[]
    for l in L:
        reg=np.zeros_like(l); reg[100:1150,xa:xb]=l[100:1150,xa:xb]
        fil=np.zeros_like(F); fil[100:1150,xa:xb]=F[100:1150,xa:xb]
        c=over(reg,fil); f_box[id(c)]=bbox(c[...,3],xa,xb,100,1150); fr.append(c)
    print("SIZE",name,strip(fr,"T_UI_"+name,256))
x=L[0].copy(); x[:, :3500]=0; f_box[id(x)]=bbox(x[...,3],3500,4500,100,1150)
print("SIZE EmptyX",strip([x],"T_UI_EmptyX",256))
G=[load("UI_GoalFlag_F%d"%i) for i in (1,2,3)]
for g in G: f_box[id(g)]=bbox(g[...,3],400,2200,1100,2600)
print("SIZE Flag",strip(G,"T_UI_GoalFlag",256))

# Cifras a mano: banda de las cifras y la «m» aparte
Dg=load("UI_DigitsHand"); a=Dg[...,3]
band=a[1650:2260,2900:6300]>0.05
cols=band.any(axis=0); xs=np.where(cols)[0]
runs=[]; s=xs[0]; pr=xs[0]
for xx in xs[1:]:
    if xx-pr>12: runs.append((s,pr+1)); s=xx
    pr=xx
runs.append((s,pr+1))
runs=[(r0+2900,r1+2900) for r0,r1 in runs if r1-r0>20]
print("DIGIT RUNS",len(runs),runs)
assert len(runs)==9, runs
gy0,gy1=1650,2260
ys=np.where((a[gy0:gy1,2900:6300]>0.05).any(axis=1))[0]; gy0,gy1=gy0+ys.min()-10,gy0+ys.max()+11
cw=max(r1-r0 for r0,r1 in runs)+24; ch=gy1-gy0
TH=192; k=TH/ch; CW=round(cw*k)
def cell(r0,r1,yy0,yy1):
    c=np.zeros((ch,cw,4),np.float32)
    g=Dg[yy0:yy1,r0:r1]; hh,ww=g.shape[:2]
    ox=(cw-ww)//2; oy=ch-hh if yy1-yy0<ch else 0
    c[oy:oy+hh,ox:ox+ww]=g[:ch-oy]
    return c
for i,(r0,r1) in enumerate(runs):
    save(cell(r0,r1,gy0,gy1),"T_UI_HandDigit_%d"%(i+1),CW,TH)
mb=bbox(a,4400,5200,2260,2900)
print("M box",mb)
mx0,my0,mx1,my1=mb
g=Dg[my0:my1,mx0:mx1]; hh,ww=g.shape[:2]; hh=min(hh,ch-10)
c=np.zeros((ch,ww+24,4),np.float32)
c[ch-10-hh:ch-10,12:12+ww]=g[hh*0:hh]   # apoyada en la línea de base
save(c,"T_UI_HandDigit_M",round((ww+24)*k),TH)
# 0 provisional: anillo blanco con borde gris, del alto del 9
yy,xx=np.mgrid[0:ch,0:cw].astype(np.float32)
r9=runs[8]; ys9=np.where((a[gy0:gy1,r9[0]:r9[1]]>0.05).any(axis=1))[0]
cy=(ys9.min()+ys9.max())/2; ry=(ys9.max()-ys9.min())/2; rx=ry*0.62
d=np.sqrt(((xx-cw/2)/rx)**2+((yy-cy)/ry)**2)
t=0.17
ring=np.clip(1-np.abs(d-(1-t/2))/(t/2),0,1); edge=np.clip(1-np.abs(np.abs(d-(1-t/2))-t/2)/0.03,0,1)
z=np.zeros((ch,cw,4),np.float32); al=np.clip(ring*4,0,1)
z[...,:3]=1-0.55*edge[...,None]; z[...,3]=al
save(z,"T_UI_HandDigit_0",CW,TH)
print("CELL",CW,TH)
