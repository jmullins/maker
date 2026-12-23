"""Run in factory Blender. Stage a new library and proof in build/gothic-02."""
from math import sin, cos, tau, sqrt
from pathlib import Path
import bpy
import bmesh
from mathutils import Vector

root = Path(__file__).resolve().parents[2]
out = root / 'build/gothic-02'
out.mkdir(parents=True, exist_ok=True)
dest = out / 'gothic-revival.blend'
if dest.exists():
    raise FileExistsError(dest)
catalog = next(line.split(':')[0] for line in
               (root/'blender/libraries/blender_assets.cats.txt').read_text().splitlines()
               if ':Ornamentation:' in line)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = 'METRIC'
scene.unit_settings.scale_length = .001
scene.unit_settings.length_unit = 'MILLIMETERS'


def flower(x, y, radius, depth=0, count=64):
    points = []
    for i in range(count):
        a = tau*i/count
        r = radius-depth*(1-cos(4*a))
        points.append((x+r*cos(a), y+r*sin(a)))
    return points


def lancet(x, y, width, height):
    # Two circular arcs meet at the apex.
    w = width/2
    spring = y+height-sqrt(3)*w
    arc = [(w*(2*cos(i*tau/96)-1), spring+2*w*sin(i*tau/96)) for i in range(17)]
    return ([(x-w,y), (x+w,y)] + [(x+u,v) for u,v in arc] +
            [(x-u,v) for u,v in arc[-2::-1]])


def solid(name, loops, low, high):
    verts, faces = [], []
    for loop in loops:
        start, n = len(verts), len(loop)
        verts.extend((x,y,z) for z in (low,high) for x,y in loop)
        faces.extend([tuple(reversed(range(start,start+n))), tuple(range(start+n,start+2*n))])
        for i in range(n):
            a, b = start+i, start+(i+1)%n
            faces.append((a,b,b+n,a+n))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(obj)
    return obj


def ornament(name, outline, holes, pos, size):
    obj = solid('Gothic • '+name, [outline], 0, 1.6)
    cutter = solid('Piercing', holes, -1, 3)
    mod = obj.modifiers.new('Piercing', 'BOOLEAN')
    mod.operation = 'DIFFERENCE'
    mod.object = cutter
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(cutter, do_unlink=True)
    bevel = obj.modifiers.new('Soft arris', 'BEVEL')
    bevel.width = .18
    bevel.segments = 3
    bevel.limit_method = 'ANGLE'
    obj.location = (*pos,0)
    obj.color = (.72,.39,.105,1)
    bm = bmesh.new()
    bm.from_object(obj, bpy.context.evaluated_depsgraph_get())
    assert all(e.is_manifold and e.is_contiguous for e in bm.edges), name
    assert bm.calc_volume(signed=True)>0
    assert len(bm.verts)-len(bm.edges)+len(bm.faces)==2-2*len(holes), name
    bm.free()
    assert all(abs(a-b)<.1 for a,b in zip(obj.dimensions, (*size,1.6))), obj.dimensions
    obj.asset_mark()
    obj.asset_data.catalog_id = catalog
    obj.asset_data.description = f'{size[0]} × {size[1]} × 1.6 mm pierced ornament. Flat back, no mounts.'
    print(name, tuple(obj.dimensions), len(holes), 'openings')


rail = [(0,0),(84,0),(84,14),(0,14)]
holes = [flower(10.8+10.4*i,7,4.5,1.05) for i in range(7)]
holes += [flower(16+10.4*i,y,1.35,0,4) for i in range(6) for y in (3,11)]
ornament('Quatrefoil frieze',rail,holes,(0,0),(84,14))
holes = []
for i in range(7):
    x = 10.8+10.4*i
    holes.extend([lancet(x+d,1.6,3.55,7.6) for d in (-2.35,2.35)])
    holes.append(flower(x,10.6,1.95,.4))
ornament('Cloister arcade',rail,holes,(0,17),(84,14))

holes = [flower(0,0,3.9,.87)]
for i in range(12):
    a = tau*i/12
    petal = [(r*cos(a+t),r*sin(a+t)) for t,r in
             [(0,4.95),(.152,6.6),(.205,12),(.15,13.5),(0,15.65),
              (-.15,13.5),(-.205,12),(-.152,6.6)]]
    holes.append(petal[::-1])
    b = a+tau/24
    holes.append(flower(14.7*cos(b),14.7*sin(b),1.05,0,24))
ornament('West rose',flower(0,0,17,0,144),holes,(17,52),(34,34))
holes = [lancet(5+7*i,2,5,17-7*i if i < 2 else 4.9) for i in range(3)]
holes += [flower(5+7*i,21.5-7*i,1.55,.32) for i in range(2)]
ornament('Stepped gable',[(0,0),(30,0),(0,30)],holes,(36,36),(30,30))
holes = [lancet(x,2,6.4,19) for x in (-3.95,3.95)]
holes.append(flower(0,25,5.1,1.16))
ornament('Chapter window',lancet(0,0,18,35),holes,(77,35),(18,35))

back = solid('Paper sample • display only', [[(-30,-30),(120,-30),(120,110),(-30,110)]],-2,-.1)
back.color = (.012,.064,.065,1)
bpy.ops.object.camera_add(location=(42,-12,175))
cam = scene.camera = bpy.context.object
cam.rotation_euler = (Vector((42,35,0))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type = 'ORTHO'
cam.data.ortho_scale = 96
scene.render.engine = 'BLENDER_WORKBENCH'
shade = scene.display.shading
shade.color_type = 'OBJECT'
shade.studio_light = 'paint.sl'
shade.show_cavity = True
shade.cavity_type = 'BOTH'
shade.show_shadows = True
scene.render.resolution_x = 1440
scene.render.resolution_y = 1200
scene.render.resolution_percentage = 100
scene.render.filepath = str(dest.with_suffix('.png'))
for area in bpy.context.screen.areas:
    if area.type == 'VIEW_3D':
        area.spaces.active.shading.color_type = 'OBJECT'
        area.spaces.active.region_3d.view_perspective = 'CAMERA'
        area.spaces.active.overlay.show_overlays = False
bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
