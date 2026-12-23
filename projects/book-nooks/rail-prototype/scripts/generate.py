"""Generate a full-scale layout and separate fit trials in Blender 4.5."""
import csv
import json
import math
from pathlib import Path
import struct
import sys

import bpy
import bmesh
from mathutils import Vector

wrap = '--wrap' in sys.argv
light = wrap or '--light' in sys.argv
mini = light or '--mini' in sys.argv
R = 12 if light else 14
config = Path(__file__).resolve().parents[1] / ('mini.json' if mini else 'parameters.json')
if wrap: config=config.with_name('wrap.json')
p = json.loads(config.read_text())
width, height, depth = p['finished_mm']
N = p['volumes']
B, S, P, F = (p[k] for k in ('board_mm','strip_width_mm','pixel_pitch_mm','fiber_mm'))
M, T = p['magnet_mm']
T += 0.2  # allowance for adhesive
# Cover and spine envelopes include their finishes.
W, H, D = width-2*B-2, height-3, depth-17.4
gaps = p['clearances_per_side_mm']
if mini:
    W,H,D=width-2*(B+2),height-6,depth-15.4
    if light:
        H=height-9
        p['rail_mm']=R
    assert (width,height,depth,N,B,M,T,S,P)==(101.6,152.4,127,2,2.5,5,2.2,10,16.67)
if not ((mini or (W >= 100 and H >= 180 and D >= 140)) and 1 <= N <= 4 and W/N >= 40
        and 1 <= B <= 4 and 5 <= S <= 16 and 10 <= P <= 24 and 0.5 <= F <= 2
        and 3 <= M <= 8 and 1 <= T <= 3 and len(gaps)==3
        and 0 < gaps[0] < gaps[1] < gaps[2] <= 0.5):
    raise ValueError('Outside prototype parameter range')
out = Path(sys.argv[sys.argv.index('--')+1]).resolve()
out.mkdir(parents=True, exist_ok=False)
(out/'parameters.json').write_text(json.dumps(p,indent=2))
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
u = scene.unit_settings
u.system, u.scale_length, u.length_unit = 'METRIC', .001, 'MILLIMETERS'
colors = dict(frame='354654',joint='C67C3C',skin='832E32',board='DABB8A',
              brass='E4B55F',track='167F83',light='F4DE95',pcb='28634F',foam='899598')
groups = {}
def group(name):
    global current
    current = bpy.data.collections.new(name)
    scene.collection.children.link(current)
    groups[name] = current

def finish(o, name, color):
    o.name = name
    o.color = (*[pow(v/255,2.2) for v in bytes.fromhex(colors[color])],1)
    for c in list(o.users_collection):
        c.objects.unlink(o)
    current.objects.link(o)
    return o

def box(name, xyz, size, color='frame'):
    bpy.ops.mesh.primitive_cube_add(size=1,location=Vector(xyz)+Vector(size)/2)
    o = bpy.context.object
    o.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return finish(o,name,color)

def hole(o, center, radius, length, axis=2):
    angles = [(0,math.pi/2,0),(math.pi/2,0,0),(0,0,0)]
    bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=radius,depth=length,
                                       location=center,rotation=angles[axis])
    return boolean(o,bpy.context.object)

def boolean(o, tool, op='DIFFERENCE'):
    m = o.modifiers.new('Joinery','BOOLEAN')
    m.operation, m.object, m.solver = op, tool, 'EXACT'
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.modifier_apply(modifier=m.name)
    bpy.data.objects.remove(tool,do_unlink=True)
    return o

def cut(o,pos,size):
    return boolean(o,box('tool',pos,size))

def add(o,pos,size):
    return boolean(o,box('tool',pos,size),'UNION')

def along(axis,length,width):
    dims=[width]*3
    dims[axis]=length
    return Vector(dims)

# Corner block with three 8 mm square tenons. Rails are open-ended tubes.
def corner(pos,signs,all_faces=False):
    base=Vector(pos)
    o=box('Three-way corner',base,(R,)*3,'joint')
    for axis,sign in enumerate(signs):
        offset=Vector(((R-8)/2,)*3)
        offset[axis]=R-1 if sign>0 else -10
        add(o,base+offset,along(axis,11,8))
    # Front facing socket is opposite the depth tenon.
    if all_faces:
        for axis,sign in enumerate(signs):
            point=Vector((R/2,)*3)
            point[axis]=(T-1)/2 if sign>0 else R-(T-1)/2
            hole(o,base+point,M/2+gaps[1],T+1,axis)
    elif signs[1] > 0:
        hole(o,base+Vector((7,(T-1)/2,7)),M/2+gaps[1],T+1,1)
    return o

def rail(pos,axis,length,gap):
    o=box('Rail',pos,along(axis,length,R))
    inset=Vector(((R-8)/2-gap,)*3)
    inset[axis]=-1
    return cut(o,Vector(pos)+inset,along(axis,length+2,8+2*gap))

def upright(pos,length,slotted):
    x,y,z=pos
    o=box('Side slots' if slotted else 'Round holes',pos,(3,12,length),'track')
    for h in range(8,int(length)-4,10):
        hole(o,(x+1.5,y+6,z+h),2,5,0)
        if slotted:
            cut(o,(x-1,y+6,z+h-1.3),(5,7,2.6))
    return o

def channel(pos,length,width,wall=2):
    x,y,z=pos
    o=box('Channel',pos,(length,width+2*wall,8),'track')
    return cut(o,(x-1,y+wall,z+wall),(length+2,width,8))

def bank(pos):
    x,y,z=pos
    o=box('Fiber bank',pos,(4*P,S+4,11),'frame')
    for i in range(4):
        cx=x+(i+.5)*P
        cut(o,(cx-P/2+1,y+1.5,z-1),(P-2,S+1,9))
        hole(o,(cx,y+S/2+2,z+9.5),2.65,5)
    return o

def carrier(pos,width,height):
    x,y,z=pos
    o=box('Board carrier',pos,(B+2,width,height),'skin')
    cut(o,(x-1,y+7,z+7),(B+4,width-14,height-14))
    return cut(o,(x+2,y+3,z+3),(B+1,width-6,height-6))

def spine(x,y,z,width,height,flat=False):
    # Sweep a rounded band profile over a bowed front surface.
    levels=[(0,0)]
    for c in [min(20,height*.14),height-min(20,height*.14)]:
        levels.extend((c+d,r) for d,r in [(-4,0),(-2,1.4),(2,1.4),(4,0)])
    levels.append((height,0))
    verts=[]
    faces=[]
    for h,r in levels:
        for j in range(25):
            t=j/24
            a=4*t*(1-t)
            verts.extend([(x+t*width,y-3-8*a-r,z+h),(x+t*width,y-(0 if flat else 8*a),z+h)])
    for k in range(len(levels)-1):
        for j in range(24):
            i=k*50+j*2
            faces.extend([(i,i+2,i+52,i+50),(i+1,i+51,i+53,i+3)])
        i=k*50
        faces.extend([(i,i+50,i+51,i+1),(i+48,i+49,i+99,i+98)])
    for j in range(24):
        i=j*2
        a=i+50*(len(levels)-1)
        faces.extend([(i,i+1,i+3,i+2),(a,a+2,a+3,a+1)])
    mesh=bpy.data.meshes.new('Banded shell')
    mesh.from_pydata(verts,[],faces)
    mesh.update()
    return finish(bpy.data.objects.new('Spine',mesh),'Banded spine','skin')

def full_layout():
    group('01  Frame')
    dims=(W,D,H)
    for x in (0,W-14):
        for y in (0,D-14):
            for z in (0,H-14):
                pos=(x,y,z)
                corner(pos,[1 if a==0 else -1 for a in pos])
                for i,a in enumerate(pos):
                    if a==0:
                        start=list(pos)
                        start[i]=14
                        rail(start,i,dims[i]-28,gaps[1])
    group('02  Binding')
    for i in range(N):
        x=i*W/N
        o=spine(x,-2,0,W/N-.35,H)
        cut(o,(16,-20,26),(W-32,25,H-52))
        box('Rear page panel',(x,D,0),(W/N-.35,3,H),'brass')
    box('Left cover',(-B,0,0),(B,D,H),'skin')
    box('Floor',(14,14,12),(W-28,D-28,2),'board')
    group('03  Lift off to inspect')
    carrier((W,0,0),D,H)
    box('Board insert',(W+2,3.25,3.25),(B,D-6.5,H-6.5),'board')
    box('Top pages',(0,0,H),(W,D,3),'brass')
    group('04  Scenery supports')
    for y,slot in [(44,False),(D-80,True)]:
        upright((W-17,y,0),H,slot)
    box('Foam wall envelope',(W-27,22,15),(10,D-88,H-40),'foam')
    group('05  Lighting')
    # Downward-facing light channel.
    o=box('Strip holder',(14,17,H-14),(W-28,S+5,8),'track')
    cut(o,(13,19,H-15),(W-26,S+1,7))
    box('LED strip',(14,19.5,H-9),(W-28,S,1),'light')
    for i in range(int((W-28)/P)):
        box('Pixel',(14+(i+.5)*P-2.5,19.5+S/2-2.5,H-11),(5,5,2),'brass')
    bank((16,D-64,22))
    group('06  Electronics envelopes')
    box('Tray backing',(15,D-18,16),(W-30,3,H-32),'frame')
    box('Controller allowance',(19,D-44,28),(min(86,W-38),26,58),'pcb')
    box('Perfboard allowance',(19,D-38,95),(min(80,W-38),20,52),'joint')

group('07  Test parts • one of each')
parts=[]
def trial(o,key,count,check):
    o.name=key
    parts.append((o,key,count,check))

trial(corner((0,0,0),(1,1,1)),'corner',4,'Dry fit a square with third pins upward')
for i,g in enumerate(gaps):
    x=i*78
    tag=f'{g:.2f}'
    trial(rail((x,32,0),0,65,g),'rail-'+tag,4 if i==1 else 1,'8 mm tenon, gap per side')
    trial(channel((x,54,0),32,B+2*g),'board-'+tag,1,'Board edge fit per side')
    o=box('Pocket',(x+40,54,0),(16,16,T+2),'joint')
    hole(o,(x+48,62,2+T/2+.5),M/2+g,T+1)
    trial(o,'magnet-'+tag,1,'Pocket radial clearance, 0.2 mm glue allowance')
    # Cylindrical shank and wider finger grip.
    bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=2.5,depth=9,location=(x+64,60,4.5))
    o=finish(bpy.context.object,'Ferrule','track')
    add(o,(x+60.5,56.5,7),(7,7,4))
    hole(o,(x+64,60,5.5),F/2+g,13)
    trial(o,'ferrule-'+tag,2 if i==1 else 1,'Fiber radial clearance, 5 mm shank')
trial(upright((0,80,0),75,False),'round-upright',1,'Mounting holes')
trial(upright((13,80,0),75,True),'slotted-upright',1,'Side entry, check for snagging')
trial(carrier((28,80,0),50,44),'board-carrier',1,'Fit 43.5 x 37.5 mm board')
trial(spine(45,100,0,60,60),'spine-wrap',1,'Leather bridging and corner folds')
trial(channel((120,85,0),70,S+1),'strip-channel',1,'Strip fit and adhesive')
trial(bank((120,112,0)),'optical-bank',1,'Four isolated wells, test with strip below')
trial(channel((120,145,0),65,7),'wire-channel',1,'Lay in terminated cable')
trial(channel((120,164,0),65,11+2*gaps[1]),'wire-cap',1,'Invert over channel, check clearance')
# Rear-loaded test. Counterbores for low-profile M2 heads.
body=box('Captive body',(44,0,0),(30,16,T+1),'joint')
hole(body,(59,8,(T+1)/2+1),M/2+gaps[1],T+1)
lid=box('Retainer',(85,0,0),(30,16,2),'frame')
for x in (4,26):
    hole(body,(44+x,8,1),1.25,12)
    hole(body,(44+x,8,0.25),2.5,2.5)
    hole(lid,(85+x,8,1),1.25,6)
trial(body,'captive-body',1,'Rear load disc against 1 mm face')
trial(lid,'captive-lid',1,'Secure lid with two M2 through bolts and nuts')
if mini:
    sys.path.insert(0,str(Path(__file__).resolve().parent))
    from mini_layout import build
    build(sys.modules[__name__])
    if light:
        from page_edges import coupon
        sample=coupon(sys.modules[__name__])
else:
    full_layout()
    group('08  Layout references')
    # Continuous front rim aligns all the separate spine sections.
    rim=box('Facade carrier',(0,-2,0),(W,2,H),'joint')
    cut(rim,(14,-3,14),(W-28,4,H-28))

def validate(o):
    bm=bmesh.new()
    bm.from_mesh(o.data)
    if not bm.faces or any(not e.is_manifold or not e.is_contiguous for e in bm.edges):
        raise ValueError('Invalid surface '+o.name)
    if bm.calc_volume(signed=True)<=0:
        raise ValueError('Inverted '+o.name)
    bm.free()

def stl(o,key):
    mesh=o.data
    bm=bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.triangulate(bm,faces=list(bm.faces),ngon_method='BEAUTY')
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    mesh.calc_loop_triangles()
    verts=[o.matrix_world@v.co for v in mesh.vertices]
    low=Vector([min(v[k] for v in verts) for k in range(3)])
    with (out/(key+'.stl')).open('wb') as f:
        f.write(struct.pack('<80sI',b'Maker mm',len(mesh.loop_triangles)))
        for t in mesh.loop_triangles:
            a,b,c=[verts[i]-low for i in t.vertices]
            normal=(b-a).cross(c-a).normalized()
            if not normal.length:
                raise ValueError(f'Degenerate {key} {a} {b} {c}')
            f.write(struct.pack('<12fH',*normal,*a,*b,*c,0))

bpy.context.view_layer.update()
for o in scene.objects:
    validate(o)
bounds = [o.matrix_world @ Vector(v) for o in scene.objects
          if not o.users_collection[0].name.startswith('07') for v in o.bound_box]
targets=(width,depth,height)
if wrap:
    from binding import envelope
    targets=envelope(sys.modules[__name__])
for i,expected in enumerate(targets):
    actual=max(v[i] for v in bounds)-min(v[i] for v in bounds)
    assert abs(actual-expected)<0.01,(i,actual,expected)
with (out/'kit.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['part','quantity','x_mm','y_mm','z_mm','trial','result'])
    for o,key,count,check in parts:
        stl(o,key)
        w.writerow([key,count,*[round(x,3) for x in o.dimensions],check,''])
if wrap:
    stl(alternate[0],'alternate-chassis')
    (out/'alternate').mkdir()
    (out/'alternate-chassis.stl').rename(out/'alternate/qty-1_one-piece.stl')
print('Validated',len(scene.objects),'meshes;',len(parts),'trial files')
for c in groups.values():
    if c.name.startswith(('03','07')):
        c.hide_render=c.hide_viewport=True
bpy.ops.object.select_all(action='DESELECT')
scene.render.engine='BLENDER_WORKBENCH'
scene.display.shading.color_type='OBJECT'
scene.display.shading.light='STUDIO'
scene.display.shading.studio_light='paint.sl'
scene.display.shading.show_cavity=True
scene.display.shading.cavity_type='BOTH'
scene.display.shading.show_object_outline=True
scene.view_settings.view_transform='Standard'
scene.render.film_transparent=True
scene.render.resolution_x=960
scene.render.resolution_y=960
scene.render.resolution_percentage=100
def view(center,span,angle,file):
    cam.location=Vector(center)+Vector(angle)*500
    cam.rotation_euler=(Vector(center)-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.ortho_scale=span
    scene.render.filepath=str(out/file)
    bpy.ops.render.render(write_still=True)
bpy.ops.object.camera_add()
cam=scene.camera=bpy.context.object
cam.data.type='ORTHO'
cam.data.clip_end=4000
for a in bpy.context.screen.areas:
    if a.type=='VIEW_3D':
        a.spaces.active.shading.color_type='OBJECT'
        a.spaces.active.region_3d.view_perspective='CAMERA'
        a.spaces.active.overlay.show_overlays=False
# Exploded view is a render-only offset. Restore all positions before saving.
if mini:
    from mini_layout import render
    render(sys.modules[__name__])
    if light:
        for c in groups.values():
            c.hide_render=c.hide_viewport=c!=sample.users_collection[0]
        scene.render.resolution_y=440
        view((40.5,-29,1),88,(.05,-.66,1),'page-edges.png')
else:
    positions={o:o.location.copy() for o in scene.objects if o.type=='MESH'}
    for c in groups.values():
        if c.name.startswith('03'):
            c.hide_render=c.hide_viewport=False
    for o in positions:
        if o.name.startswith(('Banded spine','Facade carrier')) and not o.users_collection[0].name.startswith('07'):
            o.location.y-=60
        if o.name.startswith(('Board carrier','Board insert')) and o.users_collection[0].name.startswith('03'):
            o.location.x+=85
        if o.name.startswith('Top pages'):
            o.location.z+=42
    view((W/2+30,D/2-20,H/2+16),max(W,D,H)*1.98,(.88,-1,.62),'exploded.png')
    for o,loc in positions.items():
        o.location=loc
    for c in groups.values():
        if c.name.startswith('03'):
            c.hide_render=c.hide_viewport=True
    view((W/2,D/2,H/2),max(W,D,H)*1.57,(.88,-1,.6),'assembly.png')
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'nook.blend'))
    for c in groups.values():
        c.hide_render=c.hide_viewport=not c.name.startswith('07')
    # Lay the thin coupons face-up for the catalogue view only.
    for o,key,_,_ in parts:
        if key in ('round-upright','slotted-upright','board-carrier'):
            o.rotation_euler.y=-math.pi/2
            o.rotation_euler.z=-math.pi/2
            x,y={'round-upright':(5,78),'slotted-upright':(24,78),'board-carrier':(65,149)}[key]
            o.location=(x,y+o.dimensions.z/2,3)
        if key=='spine-wrap':
            o.rotation_euler.x=-math.pi/2
            o.location=(0,0,0)
            for v in o.data.vertices:
                v.co.x-=6
                v.co.y-=100
                v.co.z+=80
    view((110,86,5),296,(.06,-.45,1.5),'kit.png')
