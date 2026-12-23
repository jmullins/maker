"""Local end fittings. Connector mating face at Z=0, cap mating face at Z=2.6."""
from math import cos, sin, tau
import bpy

keys = [(8.6,3),(3,8.6)]


def cut(obj, x, y, radius, z0, z1, flower=False):
    points = []
    for i in range(96):
        a = tau*i/96
        r = radius if not flower else 1.8+.55*cos(4*a)
        points.append((x+r*cos(a),y+r*sin(a)))
    mesh = bpy.data.meshes.new('Pocket tool')
    faces = [tuple(reversed(range(96))),tuple(range(96,192))]
    for i in range(96):
        j = (i+1)%96
        faces.append((i,j,j+96,i+96))
    mesh.from_pydata([(u,v,z) for z in (z0,z1) for u,v in points],[],faces)
    mesh.update()
    tool = bpy.data.objects.new('Tool',mesh)
    bpy.context.scene.collection.objects.link(tool)
    mod = obj.modifiers.new('Pocket','BOOLEAN')
    mod.operation = 'DIFFERENCE'
    mod.object = tool
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(tool,do_unlink=True)


def plate(pin=None):
    h = 3.5 if pin else 2.6
    boxes = [(0,0,0,11,6,h),(0,6,0,6,11,h)]
    if pin:
        a = 3-pin/2
        boxes.append((a,a,h,6-a,6-a,h+8))
    else:
        for x,y in keys:
            boxes.append((x-.7,y-.7,h,x+.7,y+.7,h+1.2))
    return boxes


def pockets(obj):
    if obj.name.startswith('connector'):
        cut(obj,3.5,3.5,2.65,-1,2.2)
        for x,y in keys:
            cut(obj,x,y,1.25,-1,1.55)
    else:
        cut(obj,3.5,3.5,2.65,1.45,4)
        if obj.name == 'cap-quatrefoil':
            cut(obj,3.5,3.5,0,-1,.45,True)
