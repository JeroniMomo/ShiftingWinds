# Junta T_UI_Digit_0..9 (208x256) en una tira de 10 casillas: T_UI_DigitAtlas (2080x256)
import bpy, numpy as np
O="C:/Jerónimo/02_Videojuegos/Unreal/ShiftingWinds/ArtSource/Export/UI/"
cells=[]
for d in range(10):
    im=bpy.data.images.load(O+"T_UI_Digit_%d.png"%d); w,h=im.size
    a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); cells.append(a.reshape(h,w,4))
A=np.concatenate(cells,axis=1); h,w,_=A.shape
o=bpy.data.images.new("atlas",w,h,alpha=True); o.pixels.foreach_set(A.ravel())
o.filepath_raw=O+"T_UI_DigitAtlas.png"; o.file_format='PNG'; o.save(); print("ATLAS",w,h)
