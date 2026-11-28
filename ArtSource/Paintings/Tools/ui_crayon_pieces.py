import bpy, numpy as np, json
D="C:/Jerónimo/02_Videojuegos/Unreal/ShiftingWinds/ArtSource/Paintings/Reference/UI/"
O="C:/Jerónimo/02_Videojuegos/Unreal/ShiftingWinds/ArtSource/Export/UI/"
S="C:/Users/jeron/AppData/Local/Temp/claude/87a3e7bbc01c79dc/2eb15e1f-1cec-455a-948c-6e10511e18fb/scratchpad/"
K=1512/1500.0  # display coords (1500x2000) -> rotated image coords

def load(n):
    im=bpy.data.images.load(D+n); w,h=im.size
    a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a)
    a=a.reshape(h,w,4)[::-1,:,:3]
    return np.ascontiguousarray(np.rot90(a,k=-1))  # EXIF orientation 6

def paper_of(p):
    h,w,_=p.shape; b=40; hb,wb=h//b,w//b
    paper=np.zeros((hb,wb,3),np.float32)
    for y in range(hb):
        for x in range(wb):
            blk=p[y*b:(y+1)*b,x*b:(x+1)*b].reshape(-1,3); l=blk.mean(1)
            paper[y,x]=blk[l>=np.percentile(l,90)].mean(0)
    pl=paper.mean(2)
    for it in range(4):
        pad=np.pad(paper,((1,1),(1,1),(0,0)),mode='edge'); ppl=np.pad(pl,1,mode='edge'); best=paper.copy(); bl=pl.copy()
        for dy in (-1,0,1):
            for dx in (-1,0,1):
                c=pad[1+dy:1+dy+hb,1+dx:1+dx+wb]; cl=ppl[1+dy:1+dy+hb,1+dx:1+dx+wb]
                m=cl>bl; best[m]=c[m]; bl[m]=cl[m]
        paper,pl=best,bl
    PP=np.repeat(np.repeat(paper,b,0),b,1)
    return np.pad(PP,((0,h-PP.shape[0]),(0,w-PP.shape[1]),(0,0)),mode='edge')

def label(g):
    H,W=g.shape; lab=np.zeros((H,W),np.int32); cur=0; sizes={}
    for y in range(H):
        for x in range(W):
            if g[y,x] and not lab[y,x]:
                cur+=1; st=[(y,x)]; lab[y,x]=cur; c=0
                while st:
                    cy,cx=st.pop(); c+=1
                    for ny,nx in ((cy+1,cx),(cy-1,cx),(cy,cx+1),(cy,cx-1)):
                        if 0<=ny<H and 0<=nx<W and g[ny,nx] and not lab[ny,nx]:
                            lab[ny,nx]=cur; st.append((ny,nx))
                sizes[cur]=c
    return lab,sizes

def piece_mask(p,PP,box,thr=0.30,allow=None,holes=True):
    x0,y0,x1,y1=[int(v*K) for v in box]
    sub=p[y0:y1,x0:x1]; diff=np.abs(PP[y0:y1,x0:x1]-sub).max(2)
    if allow is not None: diff=diff*allow[y0:y1,x0:x1]
    f=2; H,W=sub.shape[0]//f,sub.shape[1]//f
    ink=diff[:H*f,:W*f].reshape(H,f,W,f).mean(axis=(1,3))>thr
    d=ink.copy()
    for dy in (-1,0,1):
        for dx in (-1,0,1): d|=np.roll(np.roll(ink,dy,0),dx,1)
    # background = non-ink connected to the box border
    bg=np.zeros_like(d); lab,_=label(~d)
    border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    bg=np.isin(lab,list(border))
    fg=~bg
    # paper-coloured holes inside the outline (counters of 0,6,8,9...) -> transparent
    if holes:
        pap=diff[:H*f,:W*f].reshape(H,f,W,f).mean(axis=(1,3))<0.13
        hl,hs=label(pap&fg)
        big=[i for i,c in hs.items() if c>=150]
        fg&=~np.isin(hl,big)
    flab,sizes=label(fg)
    full=np.zeros(sub.shape[:2],np.int32)
    full[:H*f,:W*f]=np.repeat(np.repeat(flab,f,0),f,1)
    # crayon halo: paper-like pixels next to the outside become transparent
    bgf=np.ones(sub.shape[:2],bool); bgf[:H*f,:W*f]=np.repeat(np.repeat(~fg,f,0),f,1)
    near=bgf.copy()
    for r in range(4):
        near=near|np.roll(near,1,0)|np.roll(near,-1,0)|np.roll(near,1,1)|np.roll(near,-1,1)
    full[(diff<0.18)&near]=0
    return (x0,y0,x1,y1),sub,full,sizes

def soft(m):
    m=m.astype(np.float32); out=m.copy()
    for dy in (-1,0,1):
        for dx in (-1,0,1): out+=np.roll(np.roll(m,dy,0),dx,1)
    return out/10

def save(rgba_pm,name,tw,th):
    h,w,_=rgba_pm.shape
    im=bpy.data.images.new(name,w,h,alpha=True,float_buffer=True)
    im.pixels.foreach_set(rgba_pm[::-1].astype(np.float32).ravel()); im.scale(tw,th)
    q=np.empty(tw*th*4,np.float32); im.pixels.foreach_get(q); q=q.reshape(th,tw,4)
    a=q[...,3:4]; q[...,:3]=np.where(a>1e-4,q[...,:3]/np.maximum(a,1e-4),0)
    o=bpy.data.images.new(name+"_o",tw,th,alpha=True); o.pixels.foreach_set(np.clip(q,0,1).ravel())
    o.filepath_raw=O+name+".png"; o.file_format='PNG'; o.save()
    return np.clip(q,0,1)[::-1]

def pm(sub,a):  # premultiplied rgba
    return np.dstack([sub*a[...,None],a])

made=[]
# ---------- digits ----------
p=load("UI_Digits.jpg"); PP=paper_of(p)
DIG={"1":(150,225,420,610),"0":(470,195,745,555),"2":(830,200,1125,505),"3":(200,685,470,1060),
     "4":(500,630,850,1065),"5":(895,640,1315,1050),"6":(220,1110,505,1485),"7":(560,1085,905,1475),
     "8":(955,1055,1305,1485),"9":(385,1495,675,1885),"Colon":(840,1565,965,1835)}
pieces={}
for k,b in DIG.items():
    (x0,y0,x1,y1),sub,full,sizes=piece_mask(p,PP,b)
    keep=[i for i,c in sizes.items() if c>=150]
    m=np.isin(full,keep)
    ys,xs=np.where(m); m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]; sub=sub[ys.min():ys.max()+1,xs.min():xs.max()+1]
    pieces[k]=pm(sub,soft(m))
Hmax=max(v.shape[0] for v in pieces.values()); Wmax=max(v.shape[1] for k,v in pieces.items() if k!="Colon")
sc=256/Hmax
for k,v in pieces.items():
    cw=Wmax if k!="Colon" else v.shape[1]+20
    cell=np.zeros((Hmax,cw,4),np.float32)
    h,w=v.shape[:2]; oy=(Hmax-h)//2; ox=(cw-w)//2
    cell[oy:oy+h,ox:ox+w]=v
    made.append(save(cell,"T_UI_Digit_"+k,max(1,round(cw*sc)),256))
    print("OUT digit",k,round(cw*sc))

# ---------- cursors and clock ----------
p=load("UI_Cursors_GoalClock.jpg"); PP=paper_of(p)
def biggest(box,allow=None,holes=True):
    (x0,y0,x1,y1),sub,full,sizes=piece_mask(p,PP,box,allow=allow,holes=holes)
    big=max(sizes,key=sizes.get)
    return (x0,y0,x1,y1),sub,full,sizes,big

def side_mask(sign):
    ox,oy=int(460*K),int(60*K)
    pts=[(-400,960),(150,690),(300,600),(470,470),(600,440),(1200,300)]
    H,W=p.shape[:2]; yy,xx=np.mgrid[0:H,0:W]; lx=xx-ox; ly=yy-oy
    yl=np.interp(lx,[q[0] for q in pts],[q[1] for q in pts])
    above=ly<yl
    return (above if sign>0 else ~above).astype(np.float32)
# yellow arrow cursor
(x0,y0,x1,y1),sub,full,sizes,big=biggest((465,70,985,705),side_mask(1),holes=False)
m=full==big; made.append(save(pm(sub,soft(m)),"T_UI_Cursor_Arrow",round((x1-x0)*128/(y1-y0)),128))
print("OUT arrow box",x0,y0,x1,y1)
# hand + click lines (same frame so they overlay)
(x0,y0,x1,y1),sub,full,sizes,big=biggest((560,470,1170,1310),side_mask(-1),holes=False)
m=full==big; lines=(full>0)&(full!=big)&np.isin(full,[i for i,c in sizes.items() if c>=60])
tw=round((x1-x0)*128/(y1-y0))
made.append(save(pm(sub,soft(m)),"T_UI_Cursor_Hand",tw,128))
made.append(save(pm(sub,soft(lines)),"T_UI_Cursor_HandClick",tw,128))
print("OUT hand box",x0,y0,x1,y1)
# clock and its orbiting arrow, both centered on the clock center
(bx0,by0,bx1,by1),bsub,bfull,bsz,bbig=biggest((95,1280,1290,1950),holes=False)
M=np.zeros(p.shape[:2],bool); M[by0:by1,bx0:bx1]=bfull>0
ys,xs=np.where(M)
xmin=xs.min(); lefty=ys[xs<xmin+80]
ccy=(ys[xs<xmin+400].min()+ys[xs<xmin+400].max())/2
ccx=xmin+(ys[xs<xmin+400].max()-ys[xs<xmin+400].min())/2
ang=np.arctan2(ys-ccy,xs-ccx); dist=np.hypot(xs-ccx,ys-ccy)
nb=360; bins=((ang+np.pi)/(2*np.pi)*nb).astype(int)%nb
left=xs<ccx; rmax=np.zeros(nb)
np.maximum.at(rmax,bins[left],dist[left])
mir=((np.pi-ang+np.pi)/(2*np.pi)*nb).astype(int)%nb  # mirror across vertical axis
lim=np.where(left,rmax[bins],rmax[mir])+3
inclock=dist<=lim
mm=np.zeros(p.shape[:2],bool); mm[ys[inclock],xs[inclock]]=True
am_all=np.zeros(p.shape[:2],bool); am_all[ys[~inclock],xs[~inclock]]=True
R=rmax[rmax>0].max()+12
def canvas(half):
    return int(ccx-half),int(ccy-half),int(ccx+half),int(ccy+half)
X0,Y0,X1,Y1=canvas(R)
clk=np.zeros((Y1-Y0,X1-X0,4),np.float32)
a=soft(mm[Y0:Y1,X0:X1]); clk=pm(p[Y0:Y1,X0:X1],a)
made.append(save(clk,"T_UI_GoalClock",256,256))
am=am_all
# keep only the biggest blob (drops bits of the clock rim left outside the mirrored radius)
ys3,xs3=np.where(am); y0,x0=ys3.min(),xs3.min()
sub_m=am[y0:ys3.max()+1,x0:xs3.max()+1]
f2=2; Hs,Ws=sub_m.shape[0]//f2,sub_m.shape[1]//f2
small=sub_m[:Hs*f2,:Ws*f2].reshape(Hs,f2,Ws,f2).max(axis=(1,3))
lab2,sz2=label(small)
bigl=max(sz2,key=sz2.get)
keep=np.repeat(np.repeat(lab2==bigl,f2,0),f2,1)
am2=np.zeros_like(am); am2[y0:y0+Hs*f2,x0:x0+Ws*f2]=keep&sub_m[:Hs*f2,:Ws*f2]
am=am2
# drop the clock rim strokes glued to the arrow: keep only what lies right of the clock (arrow drawn pointing +x)
_xx=np.arange(am.shape[1])[None,:]
am&=(_xx>=ccx+338)
ys2,xs2=np.where(am); ax0,ax1,ay0,ay1=xs2.min(),xs2.max(),ys2.min(),ys2.max()
half=max(ax1-ccx,ccx-ax0,ay1-ccy,ccy-ay0)+10
X0,Y0,X1,Y1=canvas(half)
pad=max(0,-X0,-Y0,X1-p.shape[1],Y1-p.shape[0])
P2=np.pad(p,((pad,pad),(pad,pad),(0,0))); A2=np.pad(am,pad)
arr=pm(P2[Y0+pad:Y1+pad,X0+pad:X1+pad],soft(A2[Y0+pad:Y1+pad,X0+pad:X1+pad]))
asize=round(256*(2*half)/(2*R))
made.append(save(arr,"T_UI_GoalArrow",asize,asize))
print("OUT clock R",R,"arrow half",half,"arrow tex",asize, "ratio",half/R)

# montage
tiles=[]
for a in made:
    h,w=a.shape[:2]; k=200/max(h,w)
    yy=(np.arange(int(h*k))/k).astype(int); xx=(np.arange(int(w*k))/k).astype(int); a=a[yy][:,xx]
    t=np.zeros((210,210,4),np.float32); t[...,:3]=0.25; t[::20,:,:3]=0.45; t[:,::20,:3]=0.45; t[...,3]=1
    hh,ww=a.shape[:2]; t[5:5+hh,5:5+ww,:3]=a[...,:3]*a[...,3:4]+t[5:5+hh,5:5+ww,:3]*(1-a[...,3:4]); tiles.append(t)
cols=6; rows=(len(tiles)+cols-1)//cols
M=np.zeros((rows*210,cols*210,4),np.float32); M[...,3]=1
for i,t in enumerate(tiles):
    r,c=divmod(i,cols); M[r*210:(r+1)*210,c*210:(c+1)*210]=t
o=bpy.data.images.new("m",M.shape[1],M.shape[0],alpha=True); o.pixels.foreach_set(M[::-1].ravel())
o.filepath_raw=S+"montage2.png"; o.file_format='PNG'; o.save(); print("MONT")
