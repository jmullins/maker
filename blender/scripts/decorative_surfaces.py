"""Reusable trim reliefs. X runs along the trim, Y across it, in millimeters."""
from math import cos, sin, pi, hypot, exp
from random import Random


def relief(style, length=84, width=14, land=5, height=.55, seed=21):
    """Return a height function. Keep both end lands and mating edges clear."""
    if not (length > 2*land+12 and width>=10 and land>=0 and height>0):
        raise ValueError('Invalid trim dimensions')
    rng=Random(seed)
    span=length-2*land
    pitch=span/max(1,round(span/7))
    dents=[(rng.uniform(0,length),rng.uniform(0,width),rng.uniform(.7,1.9))
           for _ in range(round(span*width/4))]
    if style not in STYLES:
        raise ValueError(style)

    def sample(x,y):
        d=min(y,width-y)
        mask=max(0,min(1,x-land,length-land-x,(d-.3)*2))
        if not mask or style=='Smooth':
            return 0
        border=max(0,1-abs(d-1.1)/.5)
        center=max(0,min(1,(d-1.8)*2))
        u=(x-land)/pitch
        if style=='Hammered':
            field=min(1,min((hypot(x-a,y-b)/r)**2 for a,b,r in dents))
        elif style=='Stitched leather':
            dash=max(0,min(1,1.3+cos(4*pi*u)))
            stitch=exp(-((d-2.6)/.36)**2)*dash
            grain=.17+.05*sin(x*5+sin(y*4))+.05*cos(y*8+sin(x*4))
            field=grain+.65*stitch
        elif style=='Art Deco':
            diagonal=abs((u%1)-.5)*2+abs(y-width/2)/(width/2-2)
            field=max(0,1-abs(diagonal-.94)*6,1-abs(diagonal-.52)*7)
        else:
            wave=sin(2*pi*u)
            field=max(0,1-abs(abs(y-width/2)-abs(wave)*(width/2-3))/.65)
        return mask*height*max(border,center*field)
    return sample


STYLES=('Smooth','Stitched leather','Hammered','Art Deco','Interlace')


def swatch(style,length=84,width=14,base=1.6,**options):
    sample=relief(style,length,width,**options)
    nx,ny=round(length*5),round(width*5)
    verts=[]
    faces=[]
    for i in range(nx+1):
        for j in range(ny+1):
            x,y=length*i/nx,width*j/ny
            verts.append((x,y,base+sample(x,y)))
            if i and j:
                k=len(verts)-1
                faces.append((k-ny-2,k-1,k,k-ny-1))
    ring=([i*(ny+1) for i in range(nx)]+[nx*(ny+1)+j for j in range(ny)]
          +[i*(ny+1)+ny for i in range(nx,0,-1)]+list(range(ny,0,-1)))
    bottom=len(verts)
    verts.extend([(*verts[k][:2],0) for k in ring])
    mid=len(verts)
    verts.append((length/2,width/2,0))
    for i,k in enumerate(ring):
        j=(i+1)%len(ring)
        faces.extend([(k,bottom+i,bottom+j,ring[j]),(mid,bottom+j,bottom+i)])
    return verts,faces


if __name__=='__main__':
    from pathlib import Path
    import bpy
    import bmesh
    from mathutils import Vector
    root=Path(__file__).resolve().parents[1]/'libraries'
    dest=root/'ornamentation'/'decorative-surfaces.blend'
    if dest.exists():
        raise FileExistsError(dest)
    catalog=next(s.split(':')[0] for s in (root/'blender_assets.cats.txt').read_text().splitlines()
                 if ':Ornamentation:' in s)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene
    sc.unit_settings.system='METRIC'
    sc.unit_settings.scale_length=.001
    sc.unit_settings.length_unit='MILLIMETERS'
    colors=[(.12,.042,.02),(.25,.06,.03),(.48,.24,.08),(.79,.49,.17),(.26,.37,.41)]
    for i,style in enumerate(STYLES):
        mesh=bpy.data.meshes.new(style)
        vertices,faces=swatch(style)
        mesh.from_pydata(vertices,[],faces)
        mesh.update()
        bm=bmesh.new()
        bm.from_mesh(mesh)
        assert all(e.is_manifold and e.is_contiguous for e in bm.edges)
        assert bm.calc_volume(signed=True)>0
        bm.free()
        o=bpy.data.objects.new('Trim • '+style,mesh)
        sc.collection.objects.link(o)
        o.location=(0,(4-i)*17,0)
        o.color=(*colors[i],1)
        o.asset_mark()
        o.asset_data.catalog_id=catalog
        o.asset_data.description='84 × 14 mm relief study, 5 mm clear ends. No attachment geometry.'
        print(style,tuple(o.dimensions))
    bpy.ops.object.camera_add(location=(42,-36,160))
    cam=sc.camera=bpy.context.object
    cam.rotation_euler=(Vector((42,41,0))-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.type='ORTHO'
    cam.data.ortho_scale=93
    sc.render.engine='BLENDER_WORKBENCH'
    sc.display.shading.color_type='OBJECT'
    sc.display.shading.studio_light='paint.sl'
    sc.display.shading.show_cavity=True
    sc.display.shading.cavity_type='BOTH'
    sc.render.resolution_x=1000
    sc.render.resolution_y=900
    sc.render.resolution_percentage=100
    sc.render.film_transparent=True
    sc.render.filepath=str(root.parents[1]/'build'/'case-02'/'trim.png')
    for area in bpy.context.screen.areas:
        if area.type=='VIEW_3D':
            area.spaces.active.shading.color_type='OBJECT'
            area.spaces.active.region_3d.view_perspective='CAMERA'
            area.spaces.active.overlay.show_overlays=False
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
