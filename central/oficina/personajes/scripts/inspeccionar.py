# Lista cada pieza del personaje con su material, posición y tamaño.
# Uso: blender -b --factory-startup --disable-autoexec archivo.blend --python inspeccionar.py
import bpy, mathutils

dg = bpy.context.evaluated_depsgraph_get()
for o in sorted(bpy.data.objects, key=lambda o: o.name):
    if o.type not in ("MESH", "CURVE") or not o.visible_get():
        continue
    ev = o.evaluated_get(dg)
    pts = [o.matrix_world @ mathutils.Vector(c) for c in ev.bound_box]
    mn = [min(p[i] for p in pts) for i in range(3)]
    mx = [max(p[i] for p in pts) for i in range(3)]
    mats = [s.material.name for s in o.material_slots if s.material]
    extra = ""
    if o.type == "CURVE":
        extra = f" bevel_obj={o.data.bevel_object.name if o.data.bevel_object else ''} depth={o.data.bevel_depth:.3f}"
    print(f"OBJ {o.type[0]} {o.name:22s} z={mn[2]:.2f}..{mx[2]:.2f} x={mn[0]:.2f}..{mx[0]:.2f} y={mn[1]:.2f}..{mx[1]:.2f} mat={mats}{extra}")
for m in bpy.data.materials:
    if m.users and m.use_nodes:
        bsdf = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
        kinds = sorted({n.type for n in m.node_tree.nodes})
        col = tuple(round(c, 2) for c in bsdf.inputs["Base Color"].default_value[:3]) if bsdf else None
        print(f"MAT {m.name:22s} color={col} nodos={kinds}")
