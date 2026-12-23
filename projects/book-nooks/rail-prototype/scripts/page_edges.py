"""Printable page-edge relief in mm. No Blender dependency for mesh generation."""
from math import cos, pi
from random import Random

TRIALS = ((.20,.10), (.30,.15), (.45,.20), (.60,.30), (.80,.40))


def profile(width, pitch, relief, *, variation=0, signature=0, curve=0, seed=1):
    """Flat-topped pages with V grooves. Keep pitch exact for calibration."""
    if not (width >= pitch > 0 and relief > 0 and 0 <= variation < .5 and curve >= 0):
        raise ValueError('Invalid page profile')
    count = round(width/pitch)
    rng = Random(seed)
    widths = [1+rng.uniform(-variation,variation) for _ in range(count)]
    scale = width/sum(widths)
    def surface(x):
        return curve*(cos(2*pi*x/width)-1)/2
    x = 0
    for i,w in enumerate(widths,1):
        step = w*scale
        for fraction in (.28,.72):
            at = x+step*fraction
            yield at,surface(at)
        x += step
        depth = relief*(1+rng.uniform(-variation,variation))
        if signature and i % signature == 0:
            depth *= 1.25
        yield x,surface(x)-depth


def strip(zones, length=22, thickness=2, start=4, end=1, gap=1, **options):
    """Extrude a continuous surface with a flat underside and closed end walls."""
    if min(length,thickness,start,end,gap) <= 0:
        raise ValueError('Dimensions must be positive')
    line = [(0,thickness)]
    x = start
    for width,pitch,relief in zones:
        line.append((x,thickness))
        for offset,z in profile(width,pitch,relief,**options):
            line.append((x+offset,thickness+z))
        x += width
        # Return to the flat separator before the next group.
        line.append((x+min(pitch*.28,gap*.3,end*.3),thickness))
        x += gap
    line.append((x-gap+end,thickness))
    if min(z for _,z in line) <= 0:
        raise ValueError('Relief breaks through the backing')
    vertices, faces = [], []
    for x,z in line:
        i = len(vertices)
        vertices.extend([(x,0,0),(x,length,0),(x,length,z),(x,0,z)])
        if i:
            for j in range(4):
                k=(j+1)%4
                faces.append((i-4+j,i-4+k,i+k,i+j))
    faces.extend([(3,2,1,0),(i,i+1,i+2,i+3)])
    return vertices,faces


def coupon(g):
    import bpy
    vertices,faces=strip([(14.4,p,d) for p,d in TRIALS])
    mesh=bpy.data.meshes.new('Gilding trials A–E')
    mesh.from_pydata(vertices,[],faces)
    mesh.update()
    g.group('07  Gilding trial')
    o=g.finish(bpy.data.objects.new('Page edges',mesh),'Page edges','brass')
    o.location=(0,-40,0)
    g.trial(o,'page-edges',1,'Wide margin first, A through E. See LIGHT.md')
    return o
