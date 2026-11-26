# Monta las piezas pesadas de los Workers (D88) en Worker.blend, en la colección "Worker_Export".
# Las piezas fuente no se tocan: se copian con los modificadores aplicados y se pesan sobre el rig "root".
# Cada variante sale como un objeto propio (cuerpo, corbata, cabeza) para poder sortearlas en Unreal.
# Uso en Blender: Scripting > abrir este archivo > Run Script (o exec desde el MCP).
import bpy

RIG = 'root'
# salida: (piezas fuente, tipo de pesado)
BUILD = {
    'SKW_Body_Wide': (['Body', 'Legs', 'Hands'], 'auto'),
    'SKW_Tie': (['Tie'], 'tie'),
    'SKW_Head_HatMask': (['Head'], 'head'),
}
NO_AUTO = ('head', 'neck_01')  # el cuerpo no se pesa a la cabeza


def copy_eval(dg, names, col, out):
    parts = []
    for s in names:
        o = bpy.data.objects[s]
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        me.transform(o.matrix_world)
        assert len(me.vertices) > 0, 'pieza vacía: ' + s
        ob = bpy.data.objects.new(out + '_' + s, me)
        col.objects.link(ob)
        parts.append(ob)
    for o in bpy.context.selected_objects:
        o.select_set(False)
    for o in parts:
        o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    if len(parts) > 1:
        bpy.ops.object.join()
    o = parts[0]
    o.name = out
    o.data.name = out
    return o


def bind(o, rig):
    o.parent = rig
    m = o.modifiers.new('Armature', 'ARMATURE')
    m.object = rig


def rigid(o, assign):
    o.vertex_groups.clear()
    for v in o.data.vertices:
        bone = assign(v.co)
        g = o.vertex_groups.get(bone) or o.vertex_groups.new(name=bone)
        g.add([v.index], 1.0, 'REPLACE')


def build():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    rig = bpy.data.objects[RIG]
    rig.data.pose_position = 'REST'
    col = bpy.data.collections.get('Worker_Export') or bpy.data.collections.new('Worker_Export')
    if col.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(col)
    # Solo se rehacen las piezas de BUILD. Las demás SKW_* de la colección (cuerpo estrecho y cabezas
    # que el usuario hizo copiando estas piezas ya pesadas, 2026-11-27) se respetan.
    for n in BUILD:
        o = bpy.data.objects.get(n)
        if o:
            bpy.data.objects.remove(o)
    srcs = [s for names, _ in BUILD.values() for s in names]
    for s in srcs:
        bpy.data.objects[s].hide_set(False)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    for out, (names, mode) in BUILD.items():
        o = copy_eval(dg, names, col, out)
        if mode == 'auto':
            for x in bpy.context.selected_objects:
                x.select_set(False)
            o.select_set(True)
            rig.select_set(True)
            bpy.context.view_layer.objects.active = rig
            bpy.ops.object.parent_set(type='ARMATURE_AUTO')
            # Sin cabeza ni cuello: renormaliza lo que quede
            drop = {g.index for g in o.vertex_groups if g.name in NO_AUTO}
            for v in o.data.vertices:
                ws = [(g.group, g.weight) for g in v.groups if g.group not in drop and g.weight > 0]
                tot = sum(w for _, w in ws)
                for g in list(v.groups):
                    if g.group in drop:
                        o.vertex_groups[g.group].remove([v.index])
                for gi, w in ws:
                    o.vertex_groups[gi].add([v.index], w / tot if tot > 0 else 0, 'REPLACE')
            # Manos rígidas a su hueso
            hl = o.vertex_groups['hand_l']
            hr = o.vertex_groups['hand_r']
            hand = bpy.data.objects['Hands']
            hz = max((hand.matrix_world @ v.co).z for v in hand.data.vertices)
            for v in o.data.vertices:
                if v.co.z <= hz + 0.01 and abs(v.co.x) > 30 and v.co.z > 40 and is_hand(v.co, hand):
                    for g in list(v.groups):
                        o.vertex_groups[g.group].remove([v.index])
                    (hl if v.co.x > 0 else hr).add([v.index], 1.0, 'REPLACE')
            orphan = [v.index for v in o.data.vertices if sum(g.weight for g in v.groups) < 1e-4]
            o.vertex_groups.get('spine_02').add(orphan, 1.0, 'REPLACE')
            o.select_set(False)
        else:
            if mode == 'head':
                rigid(o, lambda c: 'head')
            else:  # corbata: de spine_02 arriba a spine_01 abajo, en rampa
                zs = [v.co.z for v in o.data.vertices]
                lo, hi = min(zs), max(zs)
                o.vertex_groups.clear()
                a = o.vertex_groups.new(name='spine_02')
                b = o.vertex_groups.new(name='spine_01')
                for v in o.data.vertices:
                    t = (v.co.z - lo) / (hi - lo)
                    a.add([v.index], t, 'REPLACE')
                    b.add([v.index], 1 - t, 'REPLACE')
            bind(o, rig)
    for s in srcs:
        bpy.data.objects[s].hide_set(True)
    import bmesh
    for o in col.objects:
        bad = [v.index for v in o.data.vertices if abs(sum(g.weight for g in v.groups) - 1) > 0.01]
        # Caras con la normal hacia dentro (en Unreal se ven transparentes): compara con un recálculo
        bm = bmesh.new()
        bm.from_mesh(o.data)
        before = [f.normal.copy() for f in bm.faces]
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        flipped = sum(1 for f, n in zip(bm.faces, before) if f.normal.dot(n) < 0)
        bm.free()
        print(o.name, len(o.data.vertices), 'vértices,', sum(len(p.vertices) - 2 for p in o.data.polygons),
              'triángulos; materiales', [m.name for m in o.data.materials], '; mal normalizados', len(bad),
              '; normales invertidas', flipped)


_hand_pts = None


def is_hand(co, hand):
    # el vértice coincide con uno de las manos fuente (las manos van rígidas)
    global _hand_pts
    if _hand_pts is None:
        from mathutils import kdtree
        dg = bpy.context.evaluated_depsgraph_get()
        e = hand.evaluated_get(dg)
        me = e.to_mesh()
        pts = [hand.matrix_world @ v.co for v in me.vertices]
        e.to_mesh_clear()
        _hand_pts = kdtree.KDTree(len(pts))
        for i, p in enumerate(pts):
            _hand_pts.insert(p, i)
        _hand_pts.balance()
    return _hand_pts.find(co)[2] < 0.01


def export():
    # FBX de cada pieza CON el esqueleto. Ojo: el rig vive en la colección "Human", oculta en la
    # vista; si no se enseña, no se puede seleccionar y el FBX sale sin esqueleto. Importar eso con
    # SKEL_Human en Unreal reescribe el esqueleto compartido (pasó el 2026-11-26).
    import os
    from mathutils import Matrix
    rig = bpy.data.objects[RIG]
    lc = bpy.context.view_layer.layer_collection.children['Human']
    was = lc.hide_viewport
    lc.hide_viewport = False
    lw = bpy.context.view_layer.layer_collection.children['Worker_Export']
    wasw = (lw.hide_viewport, lw.exclude, lw.collection.hide_select)
    lw.hide_viewport = False
    lw.exclude = False
    lw.collection.hide_select = False
    rig_hidden = rig.hide_get()
    rig.hide_set(False)
    for pb in rig.pose.bones:
        pb.matrix_basis = Matrix()
    rig.data.pose_position = 'REST'
    out = os.path.join(os.path.dirname(bpy.data.filepath), 'Export', 'Worker')
    os.makedirs(out, exist_ok=True)
    try:
        col = bpy.data.collections['Worker_Export']
        for n in sorted(o.name for o in col.objects if o.type == 'MESH' and o.name.startswith('SKW_')):
            sk = bpy.data.objects[n]
            sk.hide_set(False)
            for o in bpy.context.selected_objects:
                o.select_set(False)
            rig.select_set(True)
            sk.select_set(True)
            bpy.context.view_layer.objects.active = rig
            assert rig.select_get() and sk.select_get(), 'no se pudo seleccionar el rig o ' + n
            bpy.ops.export_scene.fbx(
                filepath=os.path.join(out, n.replace('SKW_', 'SK_Worker_') + '.fbx'), use_selection=True,
                object_types={'ARMATURE', 'MESH'}, apply_scale_options='FBX_SCALE_UNITS', add_leaf_bones=False,
                bake_anim=False, use_mesh_modifiers=True, mesh_smooth_type='FACE')
    finally:
        for o in bpy.context.selected_objects:
            o.select_set(False)
        lc.hide_viewport = was
        lw.hide_viewport, lw.exclude, lw.collection.hide_select = wasw
        rig.hide_set(rig_hidden)


if __name__ == '__main__':
    build()
    export()
