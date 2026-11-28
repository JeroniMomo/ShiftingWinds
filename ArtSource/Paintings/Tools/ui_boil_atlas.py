import bpy, numpy as np, glob
D="C:/Jerónimo/02_Videojuegos/Unreal/ShiftingWinds/ArtSource/Paintings/Reference/UI/"
O="C:/Jerónimo/02_Videojuegos/Unreal/ShiftingWinds/ArtSource/Export/UI/"
S="C:/Users/jeron/AppData/Local/Temp/claude/87a3e7bbc01c79dc/2eb15e1f-1cec-455a-948c-6e10511e18fb/scratchpad/"
def load(n):
    im=bpy.data.images.load(n); w,h=im.size
    a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a)
    return a.reshape(h,w,4)[::-1].copy()
def save_img(arr,path):
    h,w,_=arr.shape
    out=bpy.data.images.new("o",w,h,alpha=True)
    out.pixels.foreach_set(np.clip(arr,0,1)[::-1].ravel().astype(np.float32))
    out.filepath_raw=path; out.file_format='PNG'; out.save()
# boil atlas 2x2, over black, half res
fr=[]
for i in (1,2,3,4):
    p=load(D+"UI_BoilBG_F%d.png"%i)
    fr.append(np.dstack([p[...,:3]*p[...,3:4],np.ones(p.shape[:2],np.float32)]))
atlas=np.concatenate([np.concatenate(fr[:2],1),np.concatenate(fr[2:],1)],0)
im=bpy.data.images.new("b",atlas.shape[1],atlas.shape[0],alpha=True,float_buffer=True)
im.pixels.foreach_set(atlas[::-1].ravel()); w,h=atlas.shape[1]//2,atlas.shape[0]//2; im.scale(w,h)
p=np.empty(w*h*4,np.float32); im.pixels.foreach_get(p)
save_img(p.reshape(h,w,4)[::-1],O+"T_UI_BoilBG.png"); print("OUT BoilBG",w,h)
# montage of first frames over a checker
tiles=[]
for f in sorted(glob.glob(O+"T_UI_*.png")):
    if "BoilBG" in f: continue
    a=load(f); h,w=a.shape[:2]; fw=w//3; a=a[:,:fw]
    k=200/max(h,fw)
    yy=(np.arange(int(h*k))/k).astype(int); xx=(np.arange(int(fw*k))/k).astype(int)
    a=a[yy][:,xx]
    t=np.zeros((210,210,4),np.float32); t[...,:3]=0.25; t[::20,:,:3]=0.45; t[:,::20,:3]=0.45; t[...,3]=1
    hh,ww=a.shape[:2]; t[5:5+hh,5:5+ww,:3]=a[...,:3]*a[...,3:4]+t[5:5+hh,5:5+ww,:3]*(1-a[...,3:4])
    tiles.append(t)
cols=6; rows=(len(tiles)+cols-1)//cols
M=np.zeros((rows*210,cols*210,4),np.float32); M[...,3]=1
for i,t in enumerate(tiles):
    r,c=divmod(i,cols); M[r*210:(r+1)*210,c*210:(c+1)*210]=t
save_img(M,S+"montage.png"); print("MONT",len(tiles))
