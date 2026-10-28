# Lista los huesos de las manos con su posición en la pose actual.
import bpy
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
for pb in arm.pose.bones:
    n = pb.name.lower()
    if any(k in n for k in ("hand", "palm", "f_", "thumb", "forearm")):
        h = arm.matrix_world @ pb.head; t = arm.matrix_world @ pb.tail
        print(f"HUESO {pb.name:18s} cabeza={tuple(round(x,3) for x in h)} punta={tuple(round(x,3) for x in t)}")
