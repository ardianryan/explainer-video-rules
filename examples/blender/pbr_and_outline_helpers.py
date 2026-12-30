"""Reusable Blender 5.x helpers for stylized PBR materials, Cycles-safe Solidify outlines,
Golden Hour HDRI lighting, and TRACK_TO CUT TO: cameras.
"""

import math
import bpy
from mathutils import Vector


def _srgb_to_linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def hex_to_linear(hex_color, alpha=1.0):
    h = hex_color.lstrip("#")
    return (
        _srgb_to_linear(int(h[0:2], 16) / 255.0),
        _srgb_to_linear(int(h[2:4], 16) / 255.0),
        _srgb_to_linear(int(h[4:6], 16) / 255.0),
        alpha,
    )


def make_cycles_outline_mat(name="Outline_Ink", hex_color="#231a15"):
    """Cycles-safe Solidify outline material.

    Uses LightPath.Is Camera Ray * (1 - Geometry.Backfacing) -> MixShader(Transparent, Emission)
    so inverted hulls never darken characters or block shadow/GI rays in Cycles.
    """
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    mat.use_backface_culling = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    trans = nt.nodes.new("ShaderNodeBsdfTransparent")
    emit = nt.nodes.new("ShaderNodeEmission")
    emit.inputs["Color"].default_value = hex_to_linear(hex_color)
    emit.inputs["Strength"].default_value = 1.0

    lp = nt.nodes.new("ShaderNodeLightPath")
    geom = nt.nodes.new("ShaderNodeNewGeometry")
    inv_bf = nt.nodes.new("ShaderNodeMath")
    inv_bf.operation = "SUBTRACT"
    inv_bf.inputs[0].default_value = 1.0
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"

    nt.links.new(geom.outputs["Backfacing"], inv_bf.inputs[1])
    nt.links.new(lp.outputs["Is Camera Ray"], mul.inputs[0])
    nt.links.new(inv_bf.outputs["Value"], mul.inputs[1])
    nt.links.new(mul.outputs["Value"], mix.inputs["Fac"])
    nt.links.new(trans.outputs["BSDF"], mix.inputs[1])
    nt.links.new(emit.outputs["Emission"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    return mat


def make_pbr_clay_mat(name, hex_color, roughness=0.58, sss=0.0, bump_strength=0.10):
    """Stylized PBR material with subtle procedural bump and optional warm SSS."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = hex_to_linear(hex_color)
    bsdf.inputs["Roughness"].default_value = roughness
    if sss > 0 and "Subsurface Weight" in bsdf.inputs:
        bsdf.inputs["Subsurface Weight"].default_value = sss
        if "Subsurface Radius" in bsdf.inputs:
            bsdf.inputs["Subsurface Radius"].default_value = (1.0, 0.35, 0.18)

    if bump_strength > 0:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        noise = nt.nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value = 34.0
        noise.inputs["Detail"].default_value = 5.0
        bump = nt.nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = bump_strength
        bump.inputs["Distance"].default_value = 0.02
        nt.links.new(tc.outputs["Object"], noise.inputs["Vector"])
        nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
        nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def setup_golden_hour_world(scene, hdri_path=None, strength=1.25):
    """Sets up AgX Punchy + Golden Hour HDRI (or Blender 5.x MULTIPLE_SCATTERING sky fallback)."""
    world = bpy.data.worlds.new("GoldenHour_World")
    scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Strength"].default_value = strength

    if hdri_path:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        mapping = nt.nodes.new("ShaderNodeMapping")
        env = nt.nodes.new("ShaderNodeTexEnvironment")
        env.image = bpy.data.images.load(hdri_path, check_existing=True)
        nt.links.new(tc.outputs["Generated"], mapping.inputs["Vector"])
        nt.links.new(mapping.outputs["Vector"], env.inputs["Vector"])
        nt.links.new(env.outputs["Color"], bg.inputs["Color"])
    else:
        sky = nt.nodes.new("ShaderNodeTexSky")
        sky.sky_type = "MULTIPLE_SCATTERING"  # Blender 5.x replacement for NISHITA
        sky.sun_elevation = math.radians(22.0)
        sky.sun_rotation = math.radians(38.0)
        nt.links.new(sky.outputs["Color"], bg.inputs["Color"])

    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])

    # Blender 5.x safety: avoid empty compositing_node_group rendering black
    if hasattr(scene, "compositing_node_group"):
        scene.compositing_node_group = None
    scene.cycles.transparent_max_bounces = 12
    try:
        scene.view_settings.view_transform = "AgX"
        scene.view_settings.look = "AgX - Punchy"
    except Exception:
        pass
    return world


def create_cut_camera(scene, name, f_start, f_end, pos_a, pos_b, tgt_a, tgt_b, lens=42.0, fstop=2.8):
    """Creates a dedicated physical Camera + TRACK_TO target bound to a timeline marker."""
    cam_data = bpy.data.cameras.new(name)
    cam = bpy.data.objects.new(name, cam_data)
    bpy.context.collection.objects.link(cam)

    tgt = bpy.data.objects.new(f"{name}_Target", None)
    bpy.context.collection.objects.link(tgt)

    trk = cam.constraints.new(type="TRACK_TO")
    trk.target = tgt
    trk.track_axis = "TRACK_NEGATIVE_Z"
    trk.up_axis = "UP_Y"

    cam.data.lens = lens
    cam.data.dof.use_dof = True
    cam.data.dof.aperture_fstop = fstop

    for f, p, tg in ((f_start, pos_a, tgt_a), (f_end, pos_b, tgt_b)):
        cam.location = Vector(p)
        tgt.location = Vector(tg)
        cam.data.dof.focus_distance = max(1.0, (Vector(tg) - Vector(p)).length)
        cam.keyframe_insert("location", frame=f)
        tgt.keyframe_insert("location", frame=f)
        cam.data.dof.keyframe_insert("focus_distance", frame=f)

    marker = scene.timeline_markers.new(name, frame=f_start)
    marker.camera = cam
    if f_start == 1:
        scene.camera = cam
    return cam


def apply_bezier_easing(obj):
    """Sets all animation keyframes on an object (Blender 4.x & 5.x layered actions) to smooth BEZIER."""
    ad = getattr(obj, "animation_data", None)
    if not ad or not ad.action:
        return
    act = ad.action
    fcurves = []
    if hasattr(act, "fcurves"):
        fcurves.extend(act.fcurves)
    if hasattr(act, "layers"):
        for layer in act.layers:
            for strip in getattr(layer, "strips", []):
                for cb in getattr(strip, "channelbags", []):
                    fcurves.extend(getattr(cb, "fcurves", []))
    for fc in fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"
            kp.handle_left_type = "AUTO_CLAMPED"
            kp.handle_right_type = "AUTO_CLAMPED"

