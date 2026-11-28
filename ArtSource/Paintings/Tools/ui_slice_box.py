import bpy, numpy as np
D="C:/Jerónimo/02_Videojuegos/Unreal/ShiftingWinds/ArtSource/Paintings/Reference/UI/"
O="C:/Jerónimo/02_Videojuegos/Unreal/ShiftingWinds/ArtSource/Export/UI/"
G=np.array([0.4039216,0.37647063,0.37647063],np.float32)
def load(n):
    im=bpy.data.images.load(D+n); w,h=im.size
    a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a)
    return a.reshape(h,w,4)[::-1].copy()
def c2a(p):
    rgb=p[:,:,:3]
    lo=np.where(rgb<G,(G-rgb)/G,0); hi=np.where(rgb>G,(rgb-G)/(1-G),0)
    a=np.clip(np.maximum(lo,hi).max(axis=2),0,1)
    a=np.clip((a-0.04)/0.96,0,1)
    c=(rgb-(1-a[...,None])*G)/np.maximum(a[...,None],1e-4)
    return np.clip(c,0,1),a
lines=[c2a(load("UI_Icons_Line_F%d.png"%i)) for i in (1,2,3)]
fill=c2a(load("UI_Icons_Fill.png"))
H,W=lines[0][1].shape; s=W/2000.0
al=np.maximum.reduce([l[1] for l in lines]+[fill[1]])
f=8; HH,WW=H//f,W//f
g=al[:HH*f,:WW*f].reshape(HH,f,WW,f).max(axis=(1,3))>0.15
d=g.copy()
for dy in range(-2,3):
    for dx in range(-2,3):
        d|=np.roll(np.roll(g,dy,0),dx,1)
lab=np.zeros((HH,WW),np.int32); cur=0; cen={}
for y in range(HH):
    for x in range(WW):
        if d[y,x] and not lab[y,x]:
            cur+=1; st=[(y,x)]; lab[y,x]=cur; pts=[]
            while st:
                cy,cx=st.pop(); pts.append((cy,cx))
                for ny,nx in ((cy+1,cx),(cy-1,cx),(cy,cx+1),(cy,cx-1)):
                    if 0<=ny<HH and 0<=nx<WW and d[ny,nx] and not lab[ny,nx]:
                        lab[ny,nx]=cur; st.append((ny,nx))
            ys=[p[0] for p in pts]; xs=[p[1] for p in pts]
            cen[cur]=((min(xs)+max(xs)+1)/2*f/s,(min(ys)+max(ys)+1)/2*f/s)
labf=np.zeros((H,W),np.int32); labf[:HH*f,:WW*f]=np.repeat(np.repeat(lab,f,0),f,1)

P0={ # name: (x0,y0,x1,y1) preview coords, target max px per frame
 "Key_Shift":(64,103,287,233,256),"Pad_Button":(373,93,496,214,256),"Play":(592,88,714,231,256),
 "Gear":(788,54,957,233,256),"Door":(994,52,1124,268,256),"Box":(1230,49,1466,273,256),
 "PU_Time":(1534,52,1728,255,256),"PU_ShiftWind":(1773,15,1964,282,256),
 "Replay":(118,295,263,449,256),"Back":(363,295,508,427,256),"Speaker":(577,273,764,439,256),
 "Home":(876,319,1117,538,256),"PU_Push":(1309,304,1515,516,256),"PU_Freeze":(1527,282,1721,503,256),
 "PU_Light":(1714,312,1969,489,256),"Music":(108,479,263,658,256),"SFX":(319,452,528,670,256),
 "Slider_Knob":(577,447,710,670,256),"Plus":(1348,538,1453,658,128),
 "Iris":(1463,540,1998,1075,1024),
 "Slider_Empty":(80,625,902,818,1024),"Slider_Full":(80,818,902,1011,1024)}
def comp(i,x0,y0,x1,y1,keep):
    lc,la=lines[i]; fc,fa=fill
    sl=(slice(y0,y1),slice(x0,x1))
    la=la[sl];lc=lc[sl];fa=fa[sl];fc=fc[sl]
    m=np.isin(labf[sl],keep).astype(np.float32); la=la*m; fa=fa*m
    oa=la+fa*(1-la)
    oc=(lc*la[...,None]+fc*(fa*(1-la))[...,None])/np.maximum(oa[...,None],1e-4)
    return np.dstack([oc*oa[...,None],oa])  # premultiplied
def save(arr,name,tw,th):
    h,w,_=arr.shape
    im=bpy.data.images.new(name,w,h,alpha=True,float_buffer=True)
    im.pixels.foreach_set(arr[::-1].ravel())
    im.scale(tw,th)
    p=np.empty(tw*th*4,np.float32); im.pixels.foreach_get(p); p=p.reshape(th,tw,4)
    a=p[...,3:4]; p[...,:3]=np.where(a>1e-4,p[...,:3]/np.maximum(a,1e-4),0)
    out=bpy.data.images.new(name+"_o",tw,th,alpha=True)
    out.pixels.foreach_set(np.clip(p,0,1).ravel())
    out.filepath_raw=O+name+".png"; out.file_format='PNG'; out.save()
P={"Box":P0["Box"]}
pad=10
for n,(x0,y0,x1,y1,mx) in P.items():
    X0=int((x0-pad)*s);Y0=int((y0-pad)*s);X1=int((x1+pad)*s);Y1=int((y1+pad)*s)
    if n.startswith("Slider_E") or n.startswith("Slider_F"):
        Y0=int(y0*s);Y1=int(y1*s)
    X0=max(X0,0);Y0=max(Y0,0);X1=min(X1,W);Y1=min(Y1,H)
    keep=[k for k,(cx,cy) in cen.items() if x0<=cx<=x1 and y0<=cy<=y1]
    sl=(slice(Y0,Y1),slice(X0,X1)); m=np.isin(labf[sl],keep).astype(np.float32)
    h,w=Y1-Y0,X1-X0; k=mx/max(h,w); fw,fh=max(1,round(w*k)),max(1,round(h*k))
    fr=[]
    for i in range(3):
        lc,la=lines[i]; a=la[sl]*m; fr.append(np.dstack([lc[sl]*a[...,None],a]))
    save(np.concatenate(fr,axis=1),"T_UI_Box_Line",fw*3,fh)
    fc,fa=fill; a=fa[sl]*m
    save(np.dstack([fc[sl]*a[...,None],a]),"T_UI_Box_Fill",fw,fh)
    print("OUT",n,fw,fh)
