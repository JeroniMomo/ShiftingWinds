# Rehace SK_Ito en Ito.blend a partir de las piezas de la colección "Ito" (D88, D89).
# Las piezas fuente no se tocan: se copian con los modificadores aplicados, se pesan y se unen.
# Uso en Blender: Scripting > abrir este archivo > Run Script (o exec desde el MCP).
import bpy
from mathutils import Vector as V

RIG = 'HeroRig'
PIECES = {'Body': 'W_Body', 'Legs': 'W_Legs', 'Head': 'W_Head', 'Eyes': 'W_Eyes',
          'Sphere': 'W_Mitts', 'Scarf': 'W_Scarf'}
# Bufanda (D89, 2026-11-26): 'Scarf' = vuelta al cuello + cola horizontal hacia delante (-Y).
# La vuelta va entera con scarf_01 (gira alrededor del cuello); la cola, en rampa por scarf_02..05.
# ('Plane', la bufanda colgante anterior, queda oculta y fuera de la unión.)
RING_RADIUS = 11.5   # vértices a menos de esta distancia del eje del cuello = vuelta al cuello


def build():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    rig = bpy.data.objects[RIG]
    rig.data.pose_position = 'REST'
    col = bpy.data.collections.get('Ito_Export') or bpy.data.collections.new('Ito_Export')
    if col.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(col)
    lc = bpy.context.view_layer.layer_collection.children['Ito']
    if lc.hide_viewport or lc.exclude:
        # Con la colección oculta el depsgraph no evalúa las piezas en esta misma ejecución
        lc.hide_viewport = False
        lc.exclude = False
        raise RuntimeError('La colección Ito estaba oculta: ya está visible, vuelve a ejecutar el script')
    for n in list(PIECES.values()) + ['SK_Ito']:
        o = bpy.data.objects.get(n)
        if o:
            bpy.data.objects.remove(o)
    # Las piezas tienen que estar visibles para que el depsgraph las evalúe (si no, salen vacías)
    for s in PIECES:
        bpy.data.objects[s].hide_set(False)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    for s, n in PIECES.items():
        o = bpy.data.objects[s]
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        me.transform(o.matrix_world)
        assert len(me.vertices) > 0, 'pieza vacía: ' + s
        col.objects.link(bpy.data.objects.new(n, me))
    # Maletín (D89): SM_Briefcase va emparentado al hueso hand_l; se copia en su sitio actual
    bc = bpy.data.objects.get('SM_Briefcase')
    if bc:
        o = bpy.data.objects.get('W_Case')
        if o:
            bpy.data.objects.remove(o)
        me = bc.data.copy()
        me.transform(bc.matrix_world)
        case = bpy.data.materials.get('M_Ito_Case')
        if not case:
            case = bpy.data.materials['M_Hero_Case'].copy()
            case.name = 'M_Ito_Case'
        me.materials.clear()
        me.materials.append(case)
        col.objects.link(bpy.data.objects.new('W_Case', me))
    bpy.context.view_layer.update()

    # Chaleco y piernas: pesos automáticos, sin cabeza ni bufanda
    for o in bpy.context.selected_objects:
        o.select_set(False)
    b, l = bpy.data.objects['W_Body'], bpy.data.objects['W_Legs']
    b.select_set(True); l.select_set(True)
    bpy.context.view_layer.objects.active = b
    bpy.ops.object.join()
    assert 'W_Legs' not in bpy.data.objects, 'no se unieron chaleco y piernas'
    b.name = 'W_Cloth'
    for o in bpy.context.selected_objects:
        o.select_set(False)
    b.select_set(True)
    rig.select_set(True)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.parent_set(type='ARMATURE_AUTO')
    drop = {g.index for g in b.vertex_groups if g.name.startswith('scarf') or g.name == 'head'}
    for v in b.data.vertices:
        ws = [(g.group, g.weight) for g in v.groups if g.group not in drop and g.weight > 0]
        tot = sum(w for _, w in ws)
        for g in list(v.groups):
            if g.group in drop:
                b.vertex_groups[g.group].remove([v.index])
        if tot <= 0:
            continue
        for gi, w in ws:
            b.vertex_groups[gi].add([v.index], w / tot, 'REPLACE')
    for n in [g.name for g in b.vertex_groups if g.name.startswith('scarf') or g.name == 'head']:
        b.vertex_groups.remove(b.vertex_groups[n])
    nk = b.vertex_groups['neck_01']
    nk.add([v.index for v in b.data.vertices if sum(g.weight for g in v.groups) < 1e-4], 1.0, 'REPLACE')

    # Rígidos
    def rigid(n, assign):
        o = bpy.data.objects[n]
        o.vertex_groups.clear()
        for v in o.data.vertices:
            bone = assign(v.co)
            g = o.vertex_groups.get(bone) or o.vertex_groups.new(name=bone)
            g.add([v.index], 1.0, 'REPLACE')
    rigid('W_Head', lambda c: 'head')
    rigid('W_Eyes', lambda c: 'head')
    rigid('W_Mitts', lambda c: 'hand_l' if c.x > 0 else 'hand_r')
    if 'W_Case' in bpy.data.objects:
        rigid('W_Case', lambda c: 'hand_l')

    # Bufanda: vuelta al cuello en scarf_01; cola en rampa a lo largo de la cadena (articulaciones leídas del rig)
    o = bpy.data.objects['W_Scarf']
    o.vertex_groups.clear()
    names = ['scarf_01', 'scarf_02', 'scarf_03', 'scarf_04', 'scarf_05']
    neck = rig.data.bones['scarf_01'].head_local.copy()
    J = [rig.data.bones['scarf_01'].tail_local.copy()] + [rig.data.bones[n].tail_local.copy() for n in names[1:]]
    G = {n: o.vertex_groups.new(name=n) for n in names}

    def param(co):
        # posición a lo largo de la cola: 0 en el nudo, 4 en la punta
        best = (1e9, 0.0)
        for i in range(4):
            a, b = J[i], J[i + 1]
            ab = b - a
            t = max(0.0, min(1.0, (co - a).dot(ab) / ab.length_squared))
            d = (co - (a + ab * t)).length
            if d < best[0]:
                best = (d, i + t)
        return best[1]
    for v in o.data.vertices:
        if V((v.co.x - neck.x, v.co.y - neck.y, 0)).length < RING_RADIUS:
            G['scarf_01'].add([v.index], 1.0, 'REPLACE')
            continue
        u = param(v.co)
        ws = [max(0.0, 1 - abs(u - (k - 0.5))) for k in range(5)]
        t = sum(ws) or 1
        for k, w in enumerate(ws):
            if w > 1e-4:
                G[names[k]].add([v.index], w / t, 'REPLACE')

    # Unir
    for o in bpy.context.selected_objects:
        o.select_set(False)
    c = bpy.data.objects['W_Cloth']
    for n in ('W_Head', 'W_Eyes', 'W_Mitts', 'W_Scarf', 'W_Case'):
        if n in bpy.data.objects:
            bpy.data.objects[n].select_set(True)
    c.select_set(True)
    bpy.context.view_layer.objects.active = c
    bpy.ops.object.join()
    c.name = 'SK_Ito'
    c.data.name = 'SK_Ito'
    c.select_set(False)
    for s in PIECES:  # ocultar las piezas con el ojo, no la colección
        bpy.data.objects[s].hide_set(True)
    bad = [v.index for v in c.data.vertices if abs(sum(g.weight for g in v.groups) - 1) > 0.01]
    print('SK_Ito', len(c.data.vertices), 'vértices,',
          sum(len(p.vertices) - 2 for p in c.data.polygons), 'triángulos; materiales',
          [m.name for m in c.data.materials], '; mal normalizados', len(bad))


build()
