"""Mini 03. Independent spine and cover substrates with exposed steel pads."""
from itertools import product
import bpy
from mathutils import Vector


def stock(g):
    f=g.p['leather']+g.p['adhesive']
    assert .4<=f<=.7 and 8<=g.p['turn_in']<=10 and 2<=g.p['groove']<=3.5
    return f, g.p['overhang']-f


def envelope(g):
    _,extra=stock(g)
    return (g.width,g.depth+extra,g.height+2*extra)


def duplicate(g,o):
    new=o.copy()
    new.data=o.data.copy()
    g.current.objects.link(new)
    return new


def binding(g,part,seat):
    W,D,H=g.W,g.D,g.H
    f,extra=stock(g)
    relief=f+.2
    inset=f+.4
    w=W/2-2*inset
    def pad(o,point,axis,direction):
        # Restore a circular island on the recessed reverse, then bore the seat.
        center=Vector(point)
        center[axis]+=direction*(relief+.4)/2
        bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=4,depth=relief+.4,
            location=center,rotation=(0,1.5707963267948966 if axis==0 else 0,0)
            if axis==0 else (1.5707963267948966,0,0))
        g.boolean(o,bpy.context.object,'UNION')
        seat(o,point,axis,direction)

    g.group('02  Wrap spines')
    for i in range(2):
        x=i*W/2+inset
        o=g.spine(x,0,0,w,H,flat=True)
        g.cut(o,(15,-16,25),(W-30,18,H-50))
        g.cut(o,(-1,-relief,-1),(W+2,2,H+2))
        for z in (6,H-6):
            pad(o,(W-6 if i else 6,0,z),1,-1)
        part(o,'spine-'+('right' if i else 'left'),'Reverse relief, 2 exposed steel islands',(0,-44,0))
        if not i: spine=o

    z0=-4.5-extra
    y0=1
    end=D+3+extra
    for right in (False,True):
        g.group('03  Right panel' if right else '04  Left panel')
        back=W if right else 0
        sign=1 if right else -1
        def slab(a,b,y,z,dy,dz):
            return (back+min(sign*a,sign*b),y,z),(b-a,dy,dz)
        o=g.box('Cover',*slab(0,4.5,y0,z0,end-y0,H-2*z0),'skin')
        g.cut(o,*slab(2,5,12,10,D-22,H-20))
        g.cut(o,*slab(-1,6,16,14,D-30,H-28))
        # Turn-in strips along all edges with extra depth at the four miters.
        t=max(g.p['turn_in']+.6,17.5)
        for y in (y0-1,end-t):
            g.cut(o,*slab(-1,relief,y,z0-1,t+1,H-2*z0+2))
        for z in (z0-1,H-z0-t):
            g.cut(o,*slab(-1,relief,y0-1,z,end-y0+2,t+1))
        for y,z in product((y0-1,end-5),(z0-1,H-z0-5)):
            g.cut(o,*slab(-1,2*f+.2,y,z,6,6))
        # Rounded tooling groove with 0.65 mm sag.
        r=(g.p['groove']**2/4+.65**2)/1.3
        g.hole(o,(back+sign*(4.5+r-.65),4.5,H/2),r,H-2*z0+2)
        for y,z in product((6,D-6),(6,H-6)):
            pad(o,(back,y,z),0,sign)
        move=(52 if right else -32,0,0)
        part(o,'side-carrier-'+('R' if right else 'L'),'Joint groove faces spine',move)
        board=g.box('Side board',*slab(2,4.5,12.3,10.3,D-22.6,H-20.6),'board')
        g.moves[board]=Vector((76 if right else -32,0,0))
        if not right: cover=o

    g.group('07  Wrap trials')
    # Reuse a production corner and end plate for a dry assembly.
    a=duplicate(g,spine)
    g.cut(a,(-2,-20,33),(W+4,25,H))
    g.trial(a,'wrap-spine',1,'Bottom left spine segment')
    b=duplicate(g,cover)
    g.cut(b,(-7,-2,33),(9,D+20,H))
    g.cut(b,(-7,36,-10),(9,D,60))
    g.trial(b,'wrap-cover',1,'Bottom left cover segment')
    # Negative tool for either band. Slightly tapered clearance at steep flanks.
    die=g.box('Saddle',(inset,-15,13),(w,15,11),'track')
    tool=g.spine(inset,1,0,w,H,flat=True)
    for v in tool.data.vertices:
        if v.co.y<0:
            t=(v.co.x-inset)/w
            v.co.y-=1+(f+.12)*(1+.23*(2*t-1)**2)
    g.boolean(die,tool)
    g.trial(die,'band-die',1,'Align center of recess with band crest')

    # Separate quote alternative. Same corner centers, no internal sockets.
    g.group('07  One-piece alternative')
    dims=(W,D,H)
    frame=g.box('Alternative chassis',(0,0,0),dims)
    for axis in range(3):
        corner=[12]*3
        size=[n-24 for n in dims]
        corner[axis]=-1
        size[axis]=dims[axis]+2
        g.cut(frame,corner,size)
    for pos in product(*[(6,n-6) for n in dims]):
        for axis in range(3):
            center=list(pos)
            center[axis]=.6 if pos[axis]==6 else dims[axis]-.6
            g.hole(frame,center,2.75,3.2,axis)
    g.alternate=[frame]
