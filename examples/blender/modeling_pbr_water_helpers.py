"""Blender 5.x Helpers — Stylized Quad Modeling, Layered PBR Fabric, Wet Puddles & Water Splash.

Designed for the primary flagship pipeline: Blender Cycles + Google Colab Pro GPU
(fast at 16-32 samples + adaptive sampling + OPENIMAGEDENOISE, zero Mantaflow bake).
"""

import math
import random
import bpy
import bmesh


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


def finalize_stylized_mesh(obj, subsurf_levels=2, bevel_w=0.0, weighted_normals=True):
    """Cleans topology via bmesh and applies non-destructive smooth stylized modifiers."""
    if not obj or obj.type != "MESH":
        return obj

    mesh = obj.data
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0001)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()

    for poly in mesh.polygons:
        poly.use_smooth = True

    if bevel_w > 0.0 and not any(m.type == "BEVEL" for m in obj.modifiers):
        bv = obj.modifiers.new("Stylized_Bevel", "BEVEL")
        bv.width = bevel_w
        bv.segments = 3
        bv.use_clamp_overlap = True

    if subsurf_levels > 0 and not any(m.type == "SUBSURF" for m in obj.modifiers):
        sub = obj.modifiers.new("Stylized_Subsurf", "SUBSURF")
        sub.levels = subsurf_levels
        sub.render_levels = subsurf_levels
        sub.quality = 3

    if weighted_normals and not any(m.type == "WEIGHTED_NORMAL" for m in obj.modifiers):
        wn = obj.modifiers.new("Stylized_WN", "WEIGHTED_NORMAL")
        wn.keep_sharp = True

    return obj


def make_stylized_fabric_mat(
    name,
    hex_color,
    roughness=0.78,
    sheen=0.55,
    sss=0.06,
    ao_strength=0.45,
    weave_scale=120.0,
    bump_strength=0.08,
):
    """Principled BSDF fabric shader with Cavity AO, Sheen halo, SSS, and micro-weave bump."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]

    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")

    base_col = hex_to_linear(hex_color)
    # AO cavity shading multiplied into Base Color
    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 8
    ao.inputs["Distance"].default_value = 0.35
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.15
    ramp.color_ramp.elements[0].color = (0.38, 0.32, 0.30, 1.0)
    ramp.color_ramp.elements[1].position = 0.85
    ramp.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.blend_type = "MULTIPLY"
    mix.inputs["Factor"].default_value = ao_strength
    mix.inputs["A"].default_value = base_col

    nt.links.new(ao.outputs["AO"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], mix.inputs["B"])
    nt.links.new(mix.outputs["Result"], bsdf.inputs["Base Color"])

    bsdf.inputs["Roughness"].default_value = roughness
    if "Sheen Weight" in bsdf.inputs:
        bsdf.inputs["Sheen Weight"].default_value = sheen
    if sss > 0 and "Subsurface Weight" in bsdf.inputs:
        bsdf.inputs["Subsurface Weight"].default_value = sss
        if "Subsurface Radius" in bsdf.inputs:
            bsdf.inputs["Subsurface Radius"].default_value = (1.0, 0.4, 0.2)

    # Procedural micro-weave bump
    tc = nt.nodes.new("ShaderNodeTexCoord")
    wave = nt.nodes.new("ShaderNodeTexWave")
    wave.wave_type = "BANDS"
    wave.inputs["Scale"].default_value = weave_scale
    wave.inputs["Distortion"].default_value = 2.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = bump_strength
    bump.inputs["Distance"].default_value = 0.008
    nt.links.new(tc.outputs["Object"], wave.inputs["Vector"])
    nt.links.new(wave.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def make_wet_puddle_asphalt_mat(name="Wet_Puddle_Asphalt", dry_hex="#262a33", puddle_coverage=0.48):
    """Procedural wet asphalt with reflective puddles, absorption darkening & grain bump."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]

    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")

    tc = nt.nodes.new("ShaderNodeTexCoord")
    # Large puddle mask
    p_noise = nt.nodes.new("ShaderNodeTexNoise")
    p_noise.inputs["Scale"].default_value = 1.6
    p_noise.inputs["Detail"].default_value = 5.0
    p_noise.inputs["Roughness"].default_value = 0.58

    p_ramp = nt.nodes.new("ShaderNodeValToRGB")
    edge = max(0.05, min(0.90, 1.0 - puddle_coverage))
    p_ramp.color_ramp.elements[0].position = max(0.0, edge - 0.08)
    p_ramp.color_ramp.elements[0].color = (0.0, 0.0, 0.0, 1.0)
    p_ramp.color_ramp.elements[1].position = min(1.0, edge + 0.08)
    p_ramp.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)

    nt.links.new(tc.outputs["Object"], p_noise.inputs["Vector"])
    nt.links.new(p_noise.outputs["Fac"], p_ramp.inputs["Fac"])

    # Darken base color where wet (absorption)
    dry_col = hex_to_linear(dry_hex)
    wet_col = (dry_col[0] * 0.42, dry_col[1] * 0.44, dry_col[2] * 0.48, 1.0)
    col_mix = nt.nodes.new("ShaderNodeMix")
    col_mix.data_type = "RGBA"
    col_mix.inputs["A"].default_value = dry_col
    col_mix.inputs["B"].default_value = wet_col
    nt.links.new(p_ramp.outputs["Color"], col_mix.inputs["Factor"])
    nt.links.new(col_mix.outputs["Result"], bsdf.inputs["Base Color"])

    # Roughness: dry 0.65 vs mirror-like puddle 0.04
    r_mix = nt.nodes.new("ShaderNodeMix")
    r_mix.data_type = "FLOAT"
    r_mix.inputs["A"].default_value = 0.65
    r_mix.inputs["B"].default_value = 0.04
    nt.links.new(p_ramp.outputs["Color"], r_mix.inputs["Factor"])
    nt.links.new(r_mix.outputs["Result"], bsdf.inputs["Roughness"])

    # Asphalt grain bump flattened inside puddles
    g_noise = nt.nodes.new("ShaderNodeTexNoise")
    g_noise.inputs["Scale"].default_value = 65.0
    g_noise.inputs["Detail"].default_value = 6.0
    inv = nt.nodes.new("ShaderNodeMath")
    inv.operation = "SUBTRACT"
    inv.inputs[0].default_value = 1.0
    b_str = nt.nodes.new("ShaderNodeMath")
    b_str.operation = "MULTIPLY"
    b_str.inputs[1].default_value = 0.14
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = 0.01

    nt.links.new(tc.outputs["Object"], g_noise.inputs["Vector"])
    nt.links.new(p_ramp.outputs["Color"], inv.inputs[1])
    nt.links.new(inv.outputs["Value"], b_str.inputs[0])
    nt.links.new(b_str.outputs["Value"], bump.inputs["Strength"])
    nt.links.new(g_noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    if "Coat Weight" in bsdf.inputs:
        nt.links.new(p_ramp.outputs["Color"], bsdf.inputs["Coat Weight"])
        bsdf.inputs["Coat Roughness"].default_value = 0.03
    return mat


def make_water_splash_mat(name="Water_Splash_Mat"):
    """Glossy translucent droplet/splash shader optimized for Cycles + OIDN."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]

    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.86, 0.94, 1.0, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.04
    bsdf.inputs["IOR"].default_value = 1.333
    if "Transmission Weight" in bsdf.inputs:
        bsdf.inputs["Transmission Weight"].default_value = 0.72
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 1.0
    if "Alpha" in bsdf.inputs:
        bsdf.inputs["Alpha"].default_value = 0.78
    return mat


def spawn_procedural_rain_and_splashes(
    scene,
    area_x=8.0,
    area_y=8.0,
    height=7.0,
    rain_count=120,
    splash_count=24,
    seed=42,
):
    """Creates shared-mesh rain streaks and ground splash rings (zero Mantaflow bake)."""
    rng = random.Random(seed)
    water_mat = make_water_splash_mat()

    col = bpy.data.collections.new("Procedural_Rain_FX")
    scene.collection.children.link(col)

    # Shared rain streak mesh
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.006, depth=0.38, location=(0, 0, -50))
    streak_proto = bpy.context.active_object
    streak_proto.data.materials.append(water_mat)
    streak_mesh = streak_proto.data
    bpy.data.objects.remove(streak_proto, do_unlink=True)

    f_start, f_end = scene.frame_start, max(scene.frame_start + 12, scene.frame_end)
    for i in range(rain_count):
        obj = bpy.data.objects.new(f"RainStreak_{i:03d}", streak_mesh)
        col.objects.link(obj)
        rx = rng.uniform(-area_x / 2, area_x / 2)
        ry = rng.uniform(-area_y / 2, area_y / 2)
        obj.rotation_euler = (0.0, math.radians(6), 0.0)
        z0 = rng.uniform(0.3, height)
        speed = rng.uniform(0.28, 0.42)
        for f in range(f_start, f_end + 1, 2):
            z = (z0 - (f - f_start) * speed) % height
            obj.location = (rx, ry, z)
            obj.keyframe_insert("location", frame=f)

    # Shared ground splash ring mesh
    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.08, minor_radius=0.008, major_segments=16, minor_segments=6, location=(0, 0, -50)
    )
    ring_proto = bpy.context.active_object
    ring_proto.data.materials.append(water_mat)
    ring_mesh = ring_proto.data
    bpy.data.objects.remove(ring_proto, do_unlink=True)

    for i in range(splash_count):
        obj = bpy.data.objects.new(f"WaterSplash_{i:02d}", ring_mesh)
        col.objects.link(obj)
        sx = rng.uniform(-area_x / 2, area_x / 2)
        sy = rng.uniform(-area_y / 2, area_y / 2)
        obj.location = (sx, sy, 0.015)
        period = rng.randint(10, 18)
        offset = rng.randint(0, period - 1)
        for f in range(f_start, f_end + 1, 2):
            phase = ((f - f_start + offset) % period) / float(period)
            if phase < 0.45:
                u = phase / 0.45
                sc = 0.25 + u * 2.2
                obj.scale = (sc, sc, 0.65 * (1.0 - 0.5 * u))
            else:
                obj.scale = (0.001, 0.001, 0.001)
            obj.keyframe_insert("scale", frame=f)

    return col
