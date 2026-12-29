"""Pre-render camera raycast sweep audit for Blender CUT TO: cameras.

Usage:
    blender --background scene.blend --python examples/blender/camera_raycast_audit.py

Checks every timeline_markers camera every STEP frames for mesh obstructions
closer than MIN_DIST meters. Obstructions can appear invisible in EEVEE due
to backface culling yet render solid black in Cycles.
"""

import sys
import bpy
from mathutils import Vector

MIN_DIST = 2.0
STEP = 5


def main():
    scene = bpy.context.scene
    markers = sorted((m.frame, m.name) for m in scene.timeline_markers if m.camera)
    if not markers:
        print("[AUDIT] No camera timeline_markers found; checking active camera only.")
        markers = [(scene.frame_start, scene.camera.name if scene.camera else "SceneCamera")]

    total_issues = 0
    for idx, (f_start, name) in enumerate(markers):
        f_end = markers[idx + 1][0] - 1 if idx + 1 < len(markers) else scene.frame_end
        blocked = []
        for f in range(f_start, f_end + 1, STEP):
            scene.frame_set(f)
            if not scene.camera:
                continue
            depsgraph = bpy.context.evaluated_depsgraph_get()
            origin = scene.camera.matrix_world.translation
            forward = scene.camera.matrix_world.to_quaternion() @ Vector((0.0, 0.0, -1.0))
            hit, loc, _norm, _face_idx, obj, _mat = scene.ray_cast(depsgraph, origin, forward)
            dist = (loc - origin).length if hit else 999.0
            if hit and dist < MIN_DIST:
                blocked.append((f, obj.name, round(dist, 2), tuple(round(x, 2) for x in origin)))

        status = "OK" if not blocked else "BLOCKED"
        print(f"[{status}] {name} (f={f_start}..{f_end}): {len(blocked)} hit(s) < {MIN_DIST}m")
        for sample in blocked[:5]:
            print("   ->", sample)
        total_issues += len(blocked)

    if total_issues > 0:
        print(f"[AUDIT FAILED] Found {total_issues} obstructed camera sample(s).")
        sys.exit(1)
    print("[AUDIT PASSED] All cameras clear.")


if __name__ == "__main__":
    main()
