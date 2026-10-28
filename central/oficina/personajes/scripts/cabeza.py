# Datos de la cabeza en postura de reposo: hueso de la cabeza, ojos y límites en coordenadas propias.
# Uso: ... --python cabeza.py -- <cabeza> <pieza1> <pieza2> ...   (sin argumentos: piezas de Daniel)
import bpy, mathutils, sys

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["Man Base Rigg.004", "Sphere.001", "Sphere.002", "Man Base Rigg.005", "Plane.002", "Cube.002"]

arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
print("ARM", arm.name, [b.name for b in arm.data.bones if b.name.startswith(("spine", "head", "neck"))])
for o in bpy.data.objects:
    if o.parent == arm and o.type in ("MESH", "CURVE"):
        print("PARENT", o.name, o.parent_type, o.parent_bone, [v.name for v in getattr(o, "vertex_groups", [])][:4])
arm.data.pose_position = "REST"
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
head = bpy.data.objects[ARGS[0]]
inv = head.matrix_world.inverted()
vs = [v.co for v in head.data.vertices]
print("HEAD local min", [round(min(v[i] for v in vs), 3) for i in range(3)], "max", [round(max(v[i] for v in vs), 3) for i in range(3)])
print("HEAD mods", [(m.type, getattr(m, "use_axis", None) and list(m.use_axis)) for m in head.modifiers])
for n in ARGS[1:]:
    o = bpy.data.objects[n].evaluated_get(dg)
    c = sum((o.matrix_world @ mathutils.Vector(b) for b in o.bound_box), mathutils.Vector()) / 8
    print("REST", n, "world", [round(x, 3) for x in c], "head_local", [round(x, 3) for x in inv @ c])
pb = arm.data.bones.get("spine.006")
if pb:
    print("HEADBONE head", [round(x, 3) for x in arm.matrix_world @ pb.head_local], "tail", [round(x, 3) for x in arm.matrix_world @ pb.tail_local])
