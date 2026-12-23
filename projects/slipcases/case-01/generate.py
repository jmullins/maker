"""Case 01. Dry-fit sleeve, removable ornamental shoes and slot samples."""
from pathlib import Path
from itertools import product
from math import pi
import csv
import json
import sys
import bpy
import bmesh
from mathutils import Vector, Matrix

cfg=Path(__file__).with_name('case.json')
p=json.loads(cfg.read_text())
out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
out.mkdir(parents=True,exist_ok=False)
for folder in ['fit','case']:
    (out/folder).mkdir()
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.unit_settings.system='METRIC'
scene.unit_settings.scale_length=.001
scene.unit_settings.length_unit='MILLIMETERS'
w,h,d=p['payload_width_height_depth']
skin=p['outer_wrap_with_glue']
stock=p['board']+skin
slot=stock+p['slot_allowance']
lip=p['outer_lip']
edge=lip+slot+p['inner_lip']
gap=p['side_clearance']+p['lining']
W,H,D=w+2*(gap+edge),h+2*(gap+edge),d+p['rear_clearance']
assert edge<9 and min(w,h)>45 and D>50 and lip>=2.3
brass=(.65,.36,.10,1)
bronze=(.14,.063,.023,1)
oxblood=(.21,.026,.018,1)
paper=(.52,.36,.18,1)
def cube(name,pos,size,color=bronze):
    bpy.ops.mesh.primitive_cube_add(size=1,location=Vector(pos)+Vector(size)/2)
    obj=bpy.context.object
    obj.name=name
    obj.dimensions=size
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    obj.color=color
    return obj

def carve(o,tool,op='DIFFERENCE'):
    mod=o.modifiers.new('Cut','BOOLEAN')
    mod.operation=op
    mod.solver='EXACT'
    mod.object=tool
    bpy.context.view_layer.objects.active=o
    bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(tool,do_unlink=True)

def bore(o,axis,center,radius,depth,op='DIFFERENCE'):
    bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=radius,depth=depth,
        location=center,rotation=(0,pi/2 if axis==0 else 0,0))
    carve(o,bpy.context.object,op)

def rail(length,width):
    # X and Z increase inward from a lower-left exterior corner. Y is depth.
    e=lip+width+p['inner_lip']
    o=cube('Right-angle rail',(0,0,0),(18,length,18))
    carve(o,cube('inside',(e,-1,e),(20,length+2,20)))
    carve(o,cube('horizontal',(e,-1,lip),(20,length+2,width)))
    carve(o,cube('vertical',(lip,-1,e),(width,length+2,20)))
    for y in ([11,length-11] if length>45 else [11]):
        for axis in (0,2):
            c=[11.5,y,11.5]
            c[axis]=.1
            bore(o,axis,c,2.75,2.1)
    return o

def cap(style):
    # A small gap on each inner face allows fitting over painted rails.
    o=cube(style,(-3.5,0,-3.5),(22,22,22),brass)
    carve(o,cube('inside',(-.2,-1,-.2),(23,24,23)))
    for axis in (0,2):
        c=[11.5,11,11.5]
        c[axis]=-.8
        bore(o,axis,c,2.75,3.2)
        # Relief sits proud of both legs. Keep pocket floors intact.
        c[axis]=-3.85
        bore(o,axis,c,5.8,1,'UNION')
        c[axis]=-4.4
        bore(o,axis,c,4.8,.8)
        # Two abstract linear emblems sharing the same underside.
        for n in range(3):
            pos=[8.2,8.6+n*2.0,8.2]
            size=[6.6,.8,6.6]
            if style=='Steps':
                size[2-axis]-=n*1.4
            elif n==1:
                size[2-axis]=3.3
            pos[axis]=-4.6
            size[axis]=1.0
            carve(o,cube('relief',pos,size),'UNION')
    return o

def export(o,path):
    bm=bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.triangulate(bm,faces=list(bm.faces),ngon_method='BEAUTY')
    assert all(e.is_manifold and e.is_contiguous for e in bm.edges) and bm.calc_volume(signed=True)>0
    bm.to_mesh(o.data)
    bm.free()
    bpy.ops.object.select_all(action='DESELECT')
    bpy.context.view_layer.objects.active=o
    o.select_set(True)
    original=o.location.copy()
    o.location=Vector([-min(v.co[i] for v in o.data.vertices) for i in range(3)])
    bpy.context.view_layer.update()
    bpy.ops.wm.stl_export(filepath=str(out/path),export_selected_objects=True,apply_modifiers=True)
    o.location=original

def place(src,x,z,rear=False):
    o=src.copy()
    o.data=src.data
    scene.collection.objects.link(o)
    # Rotate, never reflect. The two legs are symmetric.
    angle={(0,0):0,(1,0):-pi/2,(1,1):pi,(0,1):pi/2}[x,z]
    rot=Matrix.Rotation(angle,4,'Y')
    o.matrix_world=Matrix.Translation((W*x,D-22 if rear else 0,H*z))@rot@Matrix.Translation(src.location)
    return o

samples=[]
for i in (-1,0,1):
    width=slot+i*.2
    o=rail(28,width)
    o.name=f'Fit {width:.1f}'
    export(o,f'fit/qty-1_slot-{width:.1f}.stl')
    samples.append(o)
long=rail(D,slot)
export(long,'case/qty-4_rail.stl')
styles=[cap('Steps'),cap('Broken bars')]
for i,o in enumerate(styles):
    export(o,f'fit/qty-1_cap-{i+1}.stl')
    export(o,f'case/qty-4_cap-{i+1}.stl')
for x,z in product(range(2),repeat=2):
    place(long,x,z)
    for back in (False,True):
        place(styles[(x+z+back)%2],x,z,back)
for o in [long,*styles,*samples]:
    bpy.data.objects.remove(o,do_unlink=True)
boards=[]
for axis,span,name in [(0,H,'Side'),(2,W,'Top or bottom')]:
    for side in range(2):
        pos=[edge+.2,0,edge+.2]
        size=[W-2*edge-.4,D,H-2*edge-.4]
        pos[axis]=lip+.2 if not side else (H if axis==2 else W)-lip-.2-stock
        size[axis]=stock
        boards.append(cube(name,pos,size,oxblood))
cube('Applied back',(0,D,0),(W,p['board'],H),oxblood)
with (out/'board-cuts.csv').open('w') as f:
    writer=csv.writer(f)
    writer.writerow(['Board','Quantity','Width mm','Length mm','Thickness mm'])
    for name,count,a,b in [('Side',2,H-2*edge-.4,D),('Top and bottom',2,W-2*edge-.4,D),('Back',1,W,H)]:
        writer.writerow([name,count,round(a,2),round(b,2),p['board']])
print('Mouth',W-2*edge,H-2*edge,'Outer',W,H,D)
scene.render.engine='BLENDER_WORKBENCH'
scene.display.shading.color_type='OBJECT'
scene.display.shading.studio_light='paint.sl'
scene.display.shading.show_cavity=True
scene.display.shading.cavity_type='BOTH'
scene.view_settings.view_transform='Standard'
scene.render.film_transparent=True
scene.render.resolution_x=scene.render.resolution_y=960
scene.render.resolution_percentage=100
bpy.ops.object.camera_add()
cam=scene.camera=bpy.context.object
cam.data.type='ORTHO'
cam.data.clip_end=4000
def render(name,center,span,angle):
    cam.location=Vector(center)+Vector(angle)*350
    cam.rotation_euler=(Vector(center)-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.ortho_scale=span
    scene.render.filepath=str(out/(name+'.png'))
    bpy.ops.render.render(write_still=True)
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        area.spaces.active.shading.color_type='OBJECT'
        area.spaces.active.region_3d.view_perspective='CAMERA'
        area.spaces.active.overlay.show_overlays=False
render('case',(W/2,D/2,H/2),273,(.75,-1,.52))
bpy.ops.wm.save_as_mainfile(filepath=str(out/'case.blend'))
for o in list(scene.objects):
    if o!=cam:
        bpy.data.objects.remove(o,do_unlink=True)
rail(28,slot)
o=cap('Steps')
o.location+=Vector((-7,0,-7))
cube('Top board',(20,0,lip+.2),(22,28,stock),paper)
cube('Side board',(lip+.2,0,20),(stock,28,22),paper)
render('joint',(12,14,12),84,(-.61,-1,-.45))
