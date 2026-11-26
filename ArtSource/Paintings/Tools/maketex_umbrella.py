# Cara del paraguas (dibujo del usuario, 2026-11-26) -> textura RGBA cuadrada.
# Umbrella_Face.png ya trae transparencia y el blanco de ojos y dientes pintado. Es el mismo lienzo que
# el concept (1414 x 2000) a 2480 x 3508: se recorta el mismo cuadrado, centrado en la estrella, escalado.
# (Umbrella_Face_v1.webp es la versión anterior, sin transparencia.)
# Uso: uv run --with pillow python -I maketex_umbrella.py <raíz ArtSource>
import sys, os
from PIL import Image
root = sys.argv[1]
CX, CY, HALF, SIZE = 742, 798, 520, 1024        # en píxeles del concept (1414 de ancho)
src = Image.open(os.path.join(root, 'Reference/Umbrella/Umbrella_Face.png')).convert('RGBA')
s = src.size[0] / 1414
box = tuple(round(v * s) for v in (CX - HALF, CY - HALF, CX + HALF, CY + HALF))
# Girada 180°: en el juego salía al revés (playtest del usuario, 2026-11-26)
out = src.crop(box).resize((SIZE, SIZE), Image.LANCZOS).rotate(180)
out.save(os.path.join(root, 'Paintings/Textures/T_Umbrella_Face.png'))
bg = Image.new('RGBA', out.size, (230, 170, 20, 255)); bg.alpha_composite(out)
bg.convert('RGB').save(os.path.join(root, 'Paintings/Textures/T_Umbrella_Face_preview.jpg'), quality=85)
print('ok', out.size, box)
