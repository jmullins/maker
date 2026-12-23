"""Miniature engineering build. All dimensions are in millimeters."""
from itertools import combinations
import bmesh
from math import pi
import bpy
from mathutils import Vector

def build(g):
    W,H,D=g.W,g.H,g.D
    R=g.R
    mid=R/2
    # Reuse existing optical and fit trials. Drop redundant loose samples.
    keep=('board-0.', 'magnet-', 'ferrule-', 'captive-', 'wire-', 'rail-0.')
    retained=[]
    for o,key,n,note in g.parts:
        if key.startswith(keep):
            retained.append((o,key,1 if key.startswith('rail-') else n,note))
        else:
            bpy.data.objects.remove(o,do_unlink=True)
    g.parts[:]=retained
    g.moves={}
    items={}
    def part(o,key,note,move=(0,0,0)):
        o.name=key
        g.moves[o]=Vector(move)
        if key not in items:
            items[key]=[o,key,0,note]
        items[key][2]+=1
        return o

    def seat(o,point,axis,inward):
        # Steel discs 5 x 1 plus 0.15 adhesive. Tool extends beyond surface.
        center=Vector(point)
        center[axis]+=inward*.325
        g.hole(o,center,2.75,1.65,axis)

    g.group('01  Chassis')
    for x in (0,W-R):
        for y in (0,D-R):
            for z in (0,H-R):
                pos=x,y,z
                part(g.corner(pos,[1 if a==0 else -1 for a in pos],True),
                     'corner','Three 5 x 2 disc pockets facing outward')
                for axis,length in enumerate((W,D,H)):
                    if pos[axis]==0:
                        start=list(pos)
                        start[axis]=R
                        part(g.rail(start,axis,length-2*R,g.gaps[1]),
                             ['beam-width','beam-depth','post-height'][axis],
                             f'{R} mm square tube, seat fully at both shoulders')

    if g.wrap:
        from binding import binding
        binding(g,part,seat)
    else:
        g.group('02  Two spines')
        for i in range(2):
            x=i*(W/2+.2)
            o=g.spine(x,0,0,W/2-.2,H,flat=True)
            g.cut(o,(15,-16,25),(W-30,18,H-50))
            for z in (mid,H-mid):
                seat(o,(W-mid if i else mid,0,z),1,-1)
            part(o,'spine-'+('right' if i else 'left'),'Flat back faces corner discs',(0,-44,0))

        for right in [False,True]:
            g.group('03  Right panel' if right else '04  Left panel')
            # Both side carriers are the same part, flipped around Z.
            o=g.box('Carrier',(W if right else -4.5,0,0),(4.5,D,H),'skin')
            g.cut(o,(W+2 if right else -5,10,10),(3,D-20,H-20))
            if g.light:
                g.cut(o,(W-1 if right else -5.5,14,14),(7,D-28,H-28))
            for y in (mid,D-mid):
                for z in (mid,H-mid):
                    seat(o,(W if right else 0,y,z),0,1 if right else -1)
            move=(52 if right else -32,0,0)
            part(o,'side-carrier','Fit 2.5 mm board in outside recess',move)
            # Sheet stock remains visible in Blender for the lightweight build.
            o=g.box('Infill',(W+2 if right else -4.5,10.3,10.3),(2.5,D-20.6,H-20.6),'board')
            if g.light:
                o.name='Side bookboard'
                g.moves[o]=Vector((76 if right else -32,0,0))
                continue
            part(o,'side-infill','Optional printable substitute for 2.5 mm bookboard',
                 (76 if right else -32,0,0))

    for top in [False,True]:
        g.group('03  Roof' if top else '05  Floor')
        thick=4.5 if g.light else 3
        o=g.box('Plate',(0,0,H if top else -thick),(W,D,thick),'brass')
        if g.light:
            # Inward-facing rebate keeps both lighting surfaces flush.
            g.cut(o,(10,10,H-.5 if top else -2.5),(W-20,D-20,3))
            g.cut(o,(14,14,H-1 if top else -5),(W-28,D-28,6))
            board=g.box('End bookboard',(10.3,10.3,H if top else -2.5),
                        (W-20.6,D-20.6,2.5),'board')
            g.moves[board]=Vector((0,0,36 if top else -26))
        for x in (mid,W-mid):
            for y in (mid,D-mid):
                seat(o,(x,y,H if top else 0),2,1 if top else -1)
        part(o,'end-plate','Use one for roof and one for floor',(0,0,36 if top else -26))

    g.group('06  Rear access')
    o=g.box('Rear',(0,D,0),(W,3,H),'frame')
    for x in (mid,W-mid):
        for z in (mid,H-mid):
            seat(o,(x,D,z),1,1)
    for x in (25,65):
        for z in (55,98):
            g.cut(o,(x,D-1,z),(3,5,6))
    if g.light:
        for low,high in [(10,51),(65,94),(108,H-10)]:
            g.cut(o,(10,D-1,low),(W-20,5,high-low))
    else:
        g.cut(o,(W/2-10,D-1,20),(20,5,12))
    part(o,'electronics-back','Cable access and four tie slots',(0,40,0))

    g.group('08  Interior fittings')
    # Flat pads touch both side rails; temporarily tape in place before bonding.
    for y,slot in [(38,False),(72,True)]:
        o=g.upright((W-R-3,y,3),H-6,slot)
        part(o,'scenery-'+('slot' if slot else 'round'),'Bond ends to inner rail faces')
    for y in (19,55):
        o=g.box('Holder',(16,y,H-8),(60,15,8),'track')
        g.cut(o,(15,y+2,H-9),(62,11,7))
        part(o,'led-holder','Glue flat back to underside of roof',(0,0,36))
    # Strip can be longer than the bank. Mount the bank above a separate base.
    o=g.box('Base',(19,18,0),(18,75,2),'track')
    part(o,'fiber-base','Stick the four-pixel strip down the center')
    o=g.bank((0,0,0))
    # Relieve the underside of the baffles for the continuous strip PCB.
    g.cut(o,(-1,1.5,-1),(4*g.P+2,g.S+1,2.5))
    o.rotation_euler.z=pi/2
    # bank() creates a mesh with its origin at the box center.
    o.location=(28,55.5,7.5)
    bpy.context.view_layer.objects.active=o
    bpy.ops.object.select_all(action='DESELECT')
    o.select_set(True)
    bpy.ops.object.transform_apply(location=False,rotation=True,scale=False)
    part(o,'fiber-bank','Center wells above strip on base')
    g.parts.extend(items.values())
    # Make trial pieces unmistakable next to the similar width beams.
    for o,key,_,_ in retained:
        if key.startswith('rail-'):
            g.cut(o,(o.location.x-2,-1,-1),(38,60,20))
    bpy.context.view_layer.update()
    check_fit(g)

    assert sum(row[2] for row in items.values())==(33 if g.light else 35),items.keys()

def check_fit(g):
    """Intersect solids wherever their bounding boxes overlap in three axes."""
    def bounds(o):
        points=[o.matrix_world@Vector(v) for v in o.bound_box]
        return [(min(p[i] for p in points),max(p[i] for p in points)) for i in range(3)]
    boxes={o:bounds(o) for o in g.moves}
    checked=0
    for a,b in combinations(boxes,2):
        if any(min(u[1],v[1])-max(u[0],v[0])<0.001 for u,v in zip(boxes[a],boxes[b])):
            continue
        def clone(o):
            copy=o.copy()
            copy.data=o.data.copy()
            bpy.context.scene.collection.objects.link(copy)
            return copy
        overlap=g.boolean(clone(a),clone(b),'INTERSECT')
        if len(overlap.data.polygons):
            # Coincident shoulder faces can yield float-sized boundary slivers.
            mesh=bmesh.new()
            mesh.from_mesh(overlap.data)
            volume=mesh.calc_volume()
            mesh.free()
            if volume>0.005:
                raise ValueError(f'Check overlap: {a.name}, {b.name}, {volume} mm3')
        bpy.data.objects.remove(overlap,do_unlink=True)
        checked+=1
    print('Checked',len(boxes),'assembly pieces;',checked,'solid intersections tested')

def render(g):
    W,D,H=g.W,g.D,g.H
    center=(W/2,D/2,H/2)
    def show(closed):
        for c in g.groups.values():
            if c.name.startswith('03'):
                c.hide_render=c.hide_viewport=not closed
    def shot(name,span,angle=(.84,-1,.65)):
        g.view(center,span,angle,name+'.png')
    show(True)
    shot('closed',253)
    for o,move in g.moves.items():
        o.location+=move
    shot('exploded',363)
    for o,move in g.moves.items():
        o.location-=move
    show(False)
    shot('assembly',253)
    bpy.ops.wm.save_as_mainfile(filepath=str(g.out/'mini.blend'))
