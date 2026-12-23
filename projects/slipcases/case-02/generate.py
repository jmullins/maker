"""Blender 4.5 -b --factory-startup -P generate.py -- build/case-02-fit"""
import sys
from pathlib import Path
from itertools import product
import bpy
import bmesh
from mathutils import Vector

sys.path.insert(0,str(Path(__file__).resolve().parent))
from magnetic import plate, pockets

out = Path(sys.argv[sys.argv.index('--')+1]).resolve()
out.mkdir(parents=True, exist_ok=False)
parts = out/'stl'
parts.mkdir()
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = 'METRIC'
scene.unit_settings.scale_length = .001
scene.unit_settings.length_unit = 'MILLIMETERS'
brass, green, cream = (.69,.36,.1), (.025,.17,.115), (.73,.58,.38)
core, backing = 2.032, 1.524
length, setback = 40, 5.8
variants = [(1.7,2.15),(1.9,2.15),(2.1,2.15),(1.9,2.35),(1.9,2.55)]


def swap(box):
    x,y,z,u,v,w = box
    return y,x,z,v,u,w


def rail(lip, slot, length=length):
    # The four strips around the square socket form a continuous spine.
    bars = [(0,0,0,6,1.5,length),(0,1.5,0,1.5,4.5,length),
            (0,4.5,0,6,6,length),(4.5,1.5,0,6,4.5,length)]
    arms = [(6,0,0,11,lip,length),(6,lip+slot,0,11,6,length)]
    assert lip > backing and slot > core and 6-lip-slot >= 1.3
    assert setback > 5
    return bars + arms + list(map(swap,arms))


def boundary(boxes):
    """Union orthogonal solids on their shared coordinate grid."""
    axes = [sorted({v for box in boxes for v in (box[i],box[i+3])}) for i in range(3)]
    cells = set()
    for box in boxes:
        cells.update(product(*(range(ax.index(box[i]),ax.index(box[i+3]))
                               for i,ax in enumerate(axes))))
    verts, faces = {}, []
    for cell in sorted(cells):
        for i,sign in product(range(3),(-1,1)):
            neighbor = list(cell)
            neighbor[i] += sign
            if tuple(neighbor) in cells:
                continue
            face = []
            for u,v in ((0,0),(1,0),(1,1),(0,1)):
                corner = list(cell)
                corner[i] += int(sign>0)
                corner[(i+1)%3] += u
                corner[(i+2)%3] += v
                xyz = tuple(ax[k] for ax,k in zip(axes,corner))
                face.append(verts.setdefault(xyz,len(verts)))
            faces.append(face if sign>0 else face[::-1])
    return list(verts),faces


def make(name, boxes, color, loc=(0,0,0), export=False):
    mesh = bpy.data.meshes.new(name)
    verts,faces = boundary(boxes)
    mesh.from_pydata(verts,[],faces)
    mesh.update()
    obj = bpy.data.objects.new(name,mesh)
    scene.collection.objects.link(obj)
    obj.color = (*color,1)
    if name.startswith(('connector-', 'cap-')):
        pockets(obj)
        mesh = obj.data
    bm = bmesh.new()
    bm.from_mesh(mesh)
    assert all(e.is_manifold and e.is_contiguous for e in bm.edges)
    assert bm.calc_volume(signed=True)>0
    bm.free()
    if export:
        bpy.ops.object.select_all(action='DESELECT')
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        bpy.ops.wm.stl_export(filepath=str(parts/(name+'.stl')),export_selected_objects=True,
                              use_scene_unit=False)
        print(name,tuple(obj.dimensions))
    obj.location = loc
    return obj


for i,(lip,slot) in enumerate(variants):
    loc = [(57,0,0),(0,0,0),(75,0,0),(57,19,0),(75,19,0)][i]
    make(f'rail-lip-{lip:.2f}-slot-{slot:.2f}',rail(lip,slot),brass,loc,True)
for i,pin in enumerate((2.9,2.75)):
    obj = make(f'connector-{pin:.2f}',plate(pin),brass,(0,0,58) if not i else (91,19,0),True)
    if not i:
        obj.rotation_euler.x = 3.14159265
        # Reflect the stop across its diagonal to keep both arms over the slots.
        obj.rotation_euler.z = 1.57079633
        obj.location.y = 0

for side in (False,True):
    for name,start,low,high,color in (
        ('Davey 080',6,1.9,1.9+core,cream),
        ('Davey 060',6+setback,1.9-backing,1.9,green),
        ('Finish allowance',6+setback,0,1.9-backing,(.015,.095,.065))):
        box = (start,low,0,46,high,length)
        make(name+(' left' if side else ' right'),[swap(box) if side else box],color)

bpy.ops.object.camera_add(location=(-61,-139,151))
cam = scene.camera = bpy.context.object
cam.rotation_euler = (Vector((35,17,21))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type = 'ORTHO'
cam.data.ortho_scale = 130
scene.render.engine = 'BLENDER_WORKBENCH'
shade = scene.display.shading
shade.color_type = 'OBJECT'
shade.studio_light = 'paint.sl'
shade.show_cavity = True
shade.cavity_type = 'BOTH'
shade.show_shadows = True
scene.render.resolution_x = 1440
scene.render.resolution_y = 1120
scene.render.resolution_percentage = 100
scene.render.filepath = str(out/'corner.png')
for area in bpy.context.screen.areas:
    if area.type == 'VIEW_3D':
        area.spaces.active.shading.color_type = 'OBJECT'
        area.spaces.active.region_3d.view_perspective = 'CAMERA'
        area.spaces.active.overlay.show_overlays = False
bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=str(out/'corner.blend'),compress=True)
# Isolate the assembled profile for a straight-on view down the rail.
for obj in scene.objects:
    if obj.name.startswith('connector-') or obj.location.x > 50:
        obj.hide_render = True
cam.location = (22,22,125)
cam.rotation_euler = (0,0,0)
cam.data.ortho_scale = 68
scene.render.filepath = str(out/'section.png')
bpy.ops.render.render(write_still=True)

# Show both sides of the interface alongside the finished ornament.
for obj in scene.objects:
    if obj != cam:
        obj.hide_render = not obj.name.startswith('connector-2.90')
        if not obj.hide_render:
            obj.location = (0,0,11.5)
make('cap-plain',plate(),brass,(15,0,0),True)
face = make('cap-quatrefoil',plate(),brass,(30,0,3.8),True)
face.rotation_euler = (3.14159265,0,1.57079633)
cam.location = (20,-48,105)
cam.rotation_euler = (Vector((20,5,5))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.ortho_scale = 47
scene.render.resolution_y = 680
scene.render.filepath = str(out/'magnetic.png')
bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=str(out/'magnetic.blend'),compress=True)

# Full-depth comparison. Keep the small gauges in their own saved scene.
for obj in list(scene.objects):
    if obj != cam:
        bpy.data.objects.remove(obj, do_unlink=True)
span = 116
half = span / 2
lip, slot = 1.9, 2.35
pin, overlap = 2.75, 12
assert overlap + 8 < half and pin < 3
# The integral tenon needs a solid root across the hollow socket.
a = (6-pin)/2
male = rail(lip,slot,half) + [(1.5,1.5,half-3,4.5,4.5,half),
                             (a,a,half,6-a,6-a,half+overlap)]
make('continuous-116',rail(lip,slot,span),brass,export=True)
make('male-58',male,brass,(20,0,0),True)
make('socket-58',rail(lip,slot,half),brass,(20,0,half+18),True)
# Turn the camera so rail length reads left to right.
from mathutils import Quaternion
cam.location = (125,220,133)
cam.rotation_euler = ((Vector((15,5,65))-cam.location).to_track_quat('-Z','Y')
                      @ Quaternion((0,0,1),1.57079633)).to_euler()
cam.data.ortho_scale = 158
scene.render.resolution_y = 620
scene.render.filepath = str(out/'rails.png')
bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=str(out/'rails.blend'),compress=True)
