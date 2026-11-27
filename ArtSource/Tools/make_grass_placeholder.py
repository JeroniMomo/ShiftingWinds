# Mata de hierba provisional (D90) mientras el usuario modela las suyas: 9 hojas de 3 tramos,
# en abanico con giros variados, origen en la base. Unidades: cm. Sale como OBJ (Z arriba).
import math, random, sys
random.seed(7)
V=[]; F=[]
def blade(yaw, lean, h, w):
    base=len(V)
    c, s = math.cos(yaw), math.sin(yaw)
    rows=[(0.0,1.0),(0.38,0.8),(0.72,0.5)]
    for t,wf in rows:
        z=h*t; off=lean*h*t*t
        cx, cy = c*off, s*off
        hw=w*wf*0.5
        # ancho perpendicular a la dirección de inclinación
        V.append((cx - s*hw, cy + c*hw, z)); V.append((cx + s*hw, cy - c*hw, z))
    off=lean*h
    V.append((c*off, s*off, h))
    b=base+1
    for r in range(2):
        a0, a1, b0, b1 = b+2*r, b+2*r+1, b+2*r+2, b+2*r+3
        F.append((a0, a1, b1)); F.append((a0, b1, b0))
    F.append((b+4, b+5, b+6))
for i in range(9):
    yaw = i*2*math.pi/9 + random.uniform(-0.3,0.3)
    blade(yaw, random.uniform(0.15,0.45), random.uniform(30,55), random.uniform(3.5,5.5))
out=sys.argv[1]
with open(out,'w') as f:
    f.write('# SM_GrassClump_Temp\no SM_GrassClump_Temp\n')
    for x,y,z in V: f.write(f'v {x:.3f} {-y:.3f} {z:.3f}\n')   # Unreal importa el OBJ como (x, -y, z): Z arriba
    for a,b,c in F: f.write(f'f {a} {b} {c}\n')
print(len(V),'vertices',len(F),'triangulos')
