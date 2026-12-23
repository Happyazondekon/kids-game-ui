"""
Bubble studio: procedural Blender materials, shapes, lights and cameras. HeyHappy Studio, MIT.

No external textures or models, so any sprite can be re-rendered or restyled.
Works with Blender 4.2+ / 5.x (blender -b -P script.py -- args) or the bpy module.
"""
import math
import os

import bpy
import bmesh
from mathutils import Vector

# ─────────────────────────────────────────────────────────────────────────────
# Palette (same tones as css/bubble.css)
# ─────────────────────────────────────────────────────────────────────────────
def hex_rgba(h, a=1.0):
    h = h.lstrip('#')
    r, g, b = (int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))

    def lin(c):  # sRGB to linear
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return (lin(r), lin(g), lin(b), a)


PALETTE = {
    # name     : (colour,    socle)
    'primary':   ('#0A84FF', '#055FB8'),
    'accent':    ('#FF8C14', '#B85E00'),
    'success':   ('#22C55E', '#178040'),
    'danger':    ('#EF4444', '#A63030'),
    'gold':      ('#FBBF24', '#B38A00'),
    'purple':    ('#8B5CF6', '#5B3BBD'),
    'secondary': ('#FFFFFF', '#BBCCDD'),
    'disabled':  ('#CFCFD4', '#A4A4AC'),
}

PASTELS = {
    'white':  '#FFFFFF',
    'blue':   '#EAF4FF',
    'purple': '#F2ECFF',
    'green':  '#E8F9EE',
    'orange': '#FFF1E2',
    'yellow': '#FFF8DC',
}


# ─────────────────────────────────────────────────────────────────────────────
# Scene
# ─────────────────────────────────────────────────────────────────────────────
def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'CYCLES'
    s.cycles.device = 'CPU'
    s.cycles.samples = 48
    s.cycles.use_denoising = True
    s.cycles.max_bounces = 6
    s.cycles.transparent_max_bounces = 8
    s.render.film_transparent = True
    s.cycles.film_transparent_glass = True
    s.render.image_settings.file_format = 'PNG'
    s.render.image_settings.color_mode = 'RGBA'
    # Keep vivid colours exact (AgX washes them out)
    s.view_settings.view_transform = 'Standard'
    s.view_settings.look = 'None'
    s.view_settings.exposure = 0.0
    world = bpy.data.worlds.new('World')
    s.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes['Background']
    bg.inputs['Color'].default_value = hex_rgba('#DCE8FF')
    bg.inputs['Strength'].default_value = 0.35
    return s


def area_light(name, loc, target, size, energy, color='#FFFFFF'):
    data = bpy.data.lights.new(name, 'AREA')
    data.size = size
    data.energy = energy
    data.color = hex_rgba(color)[:3]
    obj = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(obj)
    obj.location = loc
    look_at(obj, target)
    return obj


def look_at(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()


def studio_lights(scale=1.0, top_down=False):
    """House lighting: warm key top left, cool rim, soft fill. Never change it per asset."""
    s = scale
    if top_down:
        # Top-down camera: light comes from the top of the
        # image (+Y) so the upper edge catches it.
        area_light('Key', (-0.4 * s, 1.1 * s, 1.6 * s), (0, 0, 0), 1.6 * s, 2.2e2 * s * s, '#FFF4E0')
        area_light('Fill', (0.8 * s, -0.6 * s, 1.8 * s), (0, 0, 0), 2.5 * s, 0.7e2 * s * s, '#E6F0FF')
    else:
        area_light('Key', (-2.2 * s, -2.4 * s, 3.2 * s), (0, 0, 0.3 * s), 2.2 * s, 190 * s * s, '#FFF2DE')
        area_light('Rim', (2.6 * s, 2.4 * s, 2.2 * s), (0, 0, 0.4 * s), 1.6 * s, 170 * s * s, '#BFD8FF')
        area_light('Fill', (2.8 * s, -2.6 * s, 0.8 * s), (0, 0, 0.3 * s), 3.0 * s, 45 * s * s, '#FFFFFF')


def ortho_camera(loc, target, ortho_scale):
    cam_data = bpy.data.cameras.new('Cam')
    cam_data.type = 'ORTHO'
    cam_data.ortho_scale = ortho_scale
    cam_data.sensor_fit = 'HORIZONTAL'
    cam = bpy.data.objects.new('Cam', cam_data)
    bpy.context.scene.collection.objects.link(cam)
    cam.location = loc
    look_at(cam, target)
    bpy.context.scene.camera = cam
    return cam


def frame_objects(objs, elevation_deg=22, azimuth_deg=-28, padding=1.12, aspect=1.0):
    """Orthographic 3/4 camera, framed on the objects automatically."""
    pts = []
    bpy.context.view_layer.update()
    deps = bpy.context.evaluated_depsgraph_get()
    for o in objs:
        eo = o if o.type == 'CURVE' else o.evaluated_get(deps)
        pts += [o.matrix_world @ Vector(c) for c in eo.bound_box]
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    center = (mn + mx) / 2
    el, az = math.radians(elevation_deg), math.radians(azimuth_deg)
    direction = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
    cam = ortho_camera(center + direction * 50, center, 1.0)
    # project corners into camera space to measure the extent
    inv = cam.matrix_world.inverted()
    bpy.context.view_layer.update()
    inv = cam.matrix_world.inverted()
    local = [inv @ p for p in pts]
    w = max(p.x for p in local) - min(p.x for p in local)
    h = max(p.y for p in local) - min(p.y for p in local)
    cx = (max(p.x for p in local) + min(p.x for p in local)) / 2
    cy = (max(p.y for p in local) + min(p.y for p in local)) / 2
    cam.location = cam.matrix_world @ Vector((cx, cy, 0))
    cam.data.ortho_scale = max(w, h * aspect) * padding
    return cam


def render_to(path, width, height, samples=None):
    s = bpy.context.scene
    s.render.resolution_x = int(width)
    s.render.resolution_y = int(height)
    s.render.resolution_percentage = 100
    if samples:
        s.cycles.samples = samples
    s.render.filepath = path
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.render.render(write_still=True)


# ─────────────────────────────────────────────────────────────────────────────
# Procedural materials
# ─────────────────────────────────────────────────────────────────────────────
def _principled(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes['Principled BSDF']
    return m, nt, p


def _set(p, key, val):
    if key in p.inputs:
        p.inputs[key].default_value = val


def _bump(nt, p, scale=180.0, strength=0.04, detail=4.0):
    """Very fine grain: makes plastic look like a real object."""
    tc = nt.nodes.new('ShaderNodeTexCoord')
    noise = nt.nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = scale
    noise.inputs['Detail'].default_value = detail
    bump = nt.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = strength
    nt.links.new(tc.outputs['Object'], noise.inputs['Vector'])
    nt.links.new(noise.outputs['Fac'], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], p.inputs['Normal'])
    return bump


def mat_plastic(name, color, rough=0.38, coat=0.65, grain=0.035, grain_scale=180.0):
    """Bubble plastic: satin base under a glossy coat."""
    m, nt, p = _principled(name)
    _set(p, 'Base Color', hex_rgba(color) if isinstance(color, str) else color)
    _set(p, 'Roughness', rough)
    _set(p, 'Coat Weight', coat)
    _set(p, 'Coat Roughness', 0.06)
    _set(p, 'Specular IOR Level', 0.55)
    _set(p, 'Subsurface Weight', 0.06)
    _set(p, 'Subsurface Radius', (0.4, 0.4, 0.4))
    if grain:
        _bump(nt, p, scale=grain_scale, strength=grain)
    return m


def mat_metal(name, color='#F6C343', rough=0.28):
    m, nt, p = _principled(name)
    _set(p, 'Base Color', hex_rgba(color))
    _set(p, 'Metallic', 1.0)
    _set(p, 'Roughness', rough)
    _set(p, 'Coat Weight', 0.4)
    _set(p, 'Coat Roughness', 0.05)
    _bump(nt, p, scale=60, strength=0.03)
    return m


def mat_gem(name, color):
    """Gemstone: sharp facets, glowing core, strong coat."""
    m, nt, p = _principled(name)
    _set(p, 'Base Color', hex_rgba(color))
    _set(p, 'Roughness', 0.08)
    _set(p, 'Coat Weight', 1.0)
    _set(p, 'Coat Roughness', 0.02)
    _set(p, 'Specular IOR Level', 1.0)
    _set(p, 'Emission Color', hex_rgba(color))
    _set(p, 'Emission Strength', 0.25)
    return m


def mat_glass(name, tint='#BFE3FF'):
    m, nt, p = _principled(name)
    # Real transmission is invisible on a transparent background, so glass is
    # tinted, half-transparent, very glossy plastic.
    _set(p, 'Base Color', hex_rgba(tint))
    _set(p, 'Alpha', 0.42)
    _set(p, 'Transmission Weight', 0.0)
    _set(p, 'Roughness', 0.03)
    _set(p, 'IOR', 1.45)
    _set(p, 'Coat Weight', 1.0)
    _set(p, 'Coat Roughness', 0.02)
    _set(p, 'Emission Color', hex_rgba(tint))
    _set(p, 'Emission Strength', 0.12)
    return m


def mat_wood(name, light='#D9A066', dark='#A86A32'):
    """Varnished wood with procedural grain."""
    m, nt, p = _principled(name)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mapping = nt.nodes.new('ShaderNodeMapping')
    mapping.inputs['Scale'].default_value = (1.0, 6.0, 1.0)
    wave = nt.nodes.new('ShaderNodeTexWave')
    wave.wave_type = 'RINGS'
    wave.inputs['Scale'].default_value = 3.5
    wave.inputs['Distortion'].default_value = 6.0
    wave.inputs['Detail'].default_value = 3.0
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = hex_rgba(dark)
    ramp.color_ramp.elements[1].color = hex_rgba(light)
    nt.links.new(tc.outputs['Object'], mapping.inputs['Vector'])
    nt.links.new(mapping.outputs['Vector'], wave.inputs['Vector'])
    nt.links.new(wave.outputs['Fac'], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], p.inputs['Base Color'])
    _set(p, 'Roughness', 0.45)
    _set(p, 'Coat Weight', 0.5)
    _set(p, 'Coat Roughness', 0.12)
    bump = nt.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.08
    nt.links.new(wave.outputs['Fac'], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], p.inputs['Normal'])
    return m


def mat_weave(name, color='#C98B4A'):
    """Woven wicker."""
    m, nt, p = _principled(name)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    w1 = nt.nodes.new('ShaderNodeTexWave')
    w1.inputs['Scale'].default_value = 9.0
    w1.bands_direction = 'Z'
    w2 = nt.nodes.new('ShaderNodeTexWave')
    w2.inputs['Scale'].default_value = 9.0
    w2.bands_direction = 'X'
    mul = nt.nodes.new('ShaderNodeMath')
    mul.operation = 'MULTIPLY'
    nt.links.new(tc.outputs['Object'], w1.inputs['Vector'])
    nt.links.new(tc.outputs['Object'], w2.inputs['Vector'])
    nt.links.new(w1.outputs['Fac'], mul.inputs[0])
    nt.links.new(w2.outputs['Fac'], mul.inputs[1])
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = hex_rgba('#8A5526')
    ramp.color_ramp.elements[1].color = hex_rgba(color)
    nt.links.new(mul.outputs[0], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], p.inputs['Base Color'])
    bump = nt.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.35
    nt.links.new(mul.outputs[0], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], p.inputs['Normal'])
    _set(p, 'Roughness', 0.6)
    return m


def mat_food(name, color, rough=0.55, grain=0.12, grain_scale=40, sss=0.2):
    """Food: matte, grainy, slightly translucent."""
    m, nt, p = _principled(name)
    _set(p, 'Base Color', hex_rgba(color))
    _set(p, 'Roughness', rough)
    _set(p, 'Subsurface Weight', sss)
    _set(p, 'Subsurface Radius', (1.0, 0.5, 0.3))
    _bump(nt, p, scale=grain_scale, strength=grain, detail=6)
    return m


# ─────────────────────────────────────────────────────────────────────────────
# Shapes
# ─────────────────────────────────────────────────────────────────────────────
def link(obj):
    bpy.context.scene.collection.objects.link(obj)
    return obj


def assign(obj, mat):
    obj.data.materials.clear()
    obj.data.materials.append(mat)
    return obj


def smooth(obj, auto=True):
    for poly in obj.data.polygons:
        poly.use_smooth = True
    return obj


def lathe(name, profile, steps=64, mat=None):
    """Lathe a profile [(radius, height), ...]."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    verts = [bm.verts.new((r, 0, z)) for r, z in profile]
    edges = [bm.edges.new((verts[i], verts[i + 1])) for i in range(len(verts) - 1)]
    bmesh.ops.spin(bm, geom=verts + edges, cent=(0, 0, 0), axis=(0, 0, 1),
                   angle=math.tau, steps=steps, use_duplicate=False)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bm.to_mesh(me)
    bm.free()
    obj = link(bpy.data.objects.new(name, me))
    smooth(obj)
    if mat:
        assign(obj, mat)
    return obj


def puffy_shape(name, pts2d, depth=0.18, bevel=0.14, mat=None, resolution=6):
    """Inflate a 2D outline with smooth corners."""
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '2D'
    cu.fill_mode = 'BOTH'
    cu.extrude = depth
    cu.bevel_depth = bevel
    cu.bevel_resolution = resolution
    cu.resolution_u = 16
    sp = cu.splines.new('BEZIER')
    sp.bezier_points.add(len(pts2d) - 1)
    for bp, (x, y) in zip(sp.bezier_points, pts2d):
        bp.co = (x, y, 0)
        bp.handle_left_type = bp.handle_right_type = 'AUTO'
    sp.use_cyclic_u = True
    obj = link(bpy.data.objects.new(name, cu))
    if mat:
        cu.materials.append(mat)
    obj.rotation_euler = (math.radians(90), 0, 0)  # upright, facing the camera
    return obj


def sharp_poly_shape(name, pts2d, depth=0.18, bevel=0.1, mat=None):
    """Inflate a 2D outline with crisp corners (star, bolt)."""
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '2D'
    cu.fill_mode = 'BOTH'
    cu.extrude = depth
    cu.bevel_depth = bevel
    cu.bevel_resolution = 6
    sp = cu.splines.new('POLY')
    sp.points.add(len(pts2d) - 1)
    for p, (x, y) in zip(sp.points, pts2d):
        p.co = (x, y, 0, 1)
    sp.use_cyclic_u = True
    obj = link(bpy.data.objects.new(name, cu))
    if mat:
        cu.materials.append(mat)
    obj.rotation_euler = (math.radians(90), 0, 0)
    return obj


def rounded_rect_pts(w, h, r, seg=14):
    r = min(r, w / 2, h / 2)
    pts = []
    corners = [(w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90),
               (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)]
    for cx, cy, a0 in corners:
        for i in range(seg + 1):
            a = math.radians(a0 + 90 * i / seg)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def slab(name, w, h, r, thickness, edge_round, mat, z_top=0.0):
    """Flat rounded slab, seen from above."""
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '2D'
    cu.fill_mode = 'BOTH'
    er = min(edge_round, thickness / 2 - 1e-3, r - 1e-3) if r > 0 else edge_round
    inner = rounded_rect_pts(w - 2 * er, h - 2 * er, max(r - er, 0.01))
    cu.extrude = max(thickness / 2 - er, 0.001)
    cu.bevel_depth = er
    cu.bevel_resolution = 8
    sp = cu.splines.new('POLY')
    sp.points.add(len(inner) - 1)
    for p, (x, y) in zip(sp.points, inner):
        p.co = (x, y, 0, 1)
    sp.use_cyclic_u = True
    obj = link(bpy.data.objects.new(name, cu))
    cu.materials.append(mat)
    obj.location.z = z_top - thickness / 2
    return obj


def rounded_box(name, size, bevel, mat, segments=6):
    bpy.ops.mesh.primitive_cube_add(size=1)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(scale=True)
    mod = obj.modifiers.new('Bevel', 'BEVEL')
    mod.width = bevel
    mod.segments = segments
    mod.limit_method = 'NONE'
    smooth(obj)
    assign(obj, mat)
    return obj


def uv_sphere(name, radius, loc=(0, 0, 0), scale=(1, 1, 1), mat=None, seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=loc, segments=seg, ring_count=seg // 2)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    smooth(obj)
    if mat:
        assign(obj, mat)
    return obj


def cylinder(name, radius, depth, loc=(0, 0, 0), mat=None, verts=48, bevel=0.0, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=depth, location=loc, vertices=verts, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    if bevel:
        mod = obj.modifiers.new('Bevel', 'BEVEL')
        mod.width = bevel
        mod.segments = 4
        mod.limit_method = 'ANGLE'
    smooth(obj)
    if mat:
        assign(obj, mat)
    return obj


def torus(name, major, minor, loc=(0, 0, 0), rot=(0, 0, 0), mat=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor, location=loc,
                                     rotation=rot, major_segments=64, minor_segments=24)
    obj = bpy.context.active_object
    obj.name = name
    smooth(obj)
    if mat:
        assign(obj, mat)
    return obj


def tube(name, pts, radius, mat):
    """Round tube through 3D points: smiles, handles, stems, tails. Returns a list."""
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth = radius
    cu.bevel_resolution = 8
    cu.use_fill_caps = True
    sp = cu.splines.new('POLY')
    sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts):
        p.co = (*q, 1)
    cu.materials.append(mat)
    obj = link(bpy.data.objects.new(name, cu))
    return [obj] + [uv_sphere(name + '_end', radius, loc=q, mat=mat, seg=24) for q in (pts[0], pts[-1])]


FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'fonts', 'Baloo2-Variable.ttf')


def letter(char, color='#1C86F0', font=FONT):
    """Puffy 3D letter or short word, same family as the library digits. Returns a list."""
    cu = bpy.data.curves.new('letter', 'FONT')
    cu.body = char
    cu.font = bpy.data.fonts.load(font)
    cu.size, cu.align_x, cu.extrude, cu.offset = 2.6, 'CENTER', .14, .03
    cu.bevel_depth, cu.bevel_resolution = .12, 6
    cu.materials.append(mat_plastic('letter', color, rough=.28, coat=.9, grain=0))
    ob = link(bpy.data.objects.new('letter', cu))
    ob.rotation_euler = (math.radians(90), 0, 0)
    # a text object reports its box without the bevel: mesh it first so the camera frames it all
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    out = link(bpy.data.objects.new('letter_mesh', me))
    out.matrix_world = ob.matrix_world.copy()
    bpy.data.objects.remove(ob)
    # weld and remesh: straight stems (N, M) can otherwise show black faces
    out.modifiers.new('weld', 'WELD').merge_threshold = .0005
    r = out.modifiers.new('remesh', 'REMESH')
    r.mode, r.voxel_size, r.use_smooth_shade = 'VOXEL', .02, True
    out.modifiers.new('soften', 'SMOOTH').iterations = 6
    return [out]
