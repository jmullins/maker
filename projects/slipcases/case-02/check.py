"""Check the binary STL delivery independently of Blender."""
from collections import Counter
from pathlib import Path
from struct import unpack_from
import sys
from math import cos, sin, tau, sqrt

files = sorted(Path(sys.argv[1]).glob('*.stl'))
runs = {'continuous-116':116, 'male-58':70, 'socket-58':58}
fittings = {'connector-2.75':11.5,'connector-2.90':11.5,
            'cap-plain':3.8,'cap-quatrefoil':3.8}
assert fittings.keys() <= {p.stem for p in files}
unit = 48*sin(tau/96)
assert 2.65*cos(tau/192)>2.5 and 1.25*cos(tau/192)>.7*sqrt(2)
assert 1.55>1.2 and 3.5-2.2>=1.29 and 1.45-.45>=1
assert len(files) == 12 and runs.keys() <= {p.stem for p in files}
for path in files:
    data = path.read_bytes()
    n, = unpack_from('<I',data,80)
    assert len(data) == 84+50*n
    edges = Counter()
    volume = 0
    for i in range(n):
        a,b,c = [unpack_from('<3f',data,96+i*50+j*12) for j in range(3)]
        edges.update(((a,b),(b,c),(c,a)))
        volume += sum(a[k]*(b[k-2]*c[k-1]-b[k-1]*c[k-2]) for k in range(3))/6
    assert all(a!=b and count==edges[b,a]==1 for (a,b),count in edges.items())
    axes = list(zip(*(a for a,b in edges)))
    assert list(map(min,axes)) == [0,0,0]
    height = fittings.get(path.stem,runs.get(path.stem,40))
    assert all(abs(max(axis)-target)<1e-5 for axis,target in zip(axes,(11,11,height)))
    if path.stem in runs:
        expected = (27+10*(6-2.35))*(116 if path.stem=='continuous-116' else 58)
        if path.stem == 'male-58':
            expected += 3*9 + 12*2.75**2
    elif path.name.startswith('rail'):
        slot = float(path.stem.split('-')[-1])
        expected = (36-9+10*(6-slot))*40
    elif path.stem.startswith('connector'):
        expected = 96*3.5 + 8*float(path.stem.split('-')[-1])**2
        expected -= unit*(2.65**2*2.2 + 2*1.25**2*1.55)
    else:
        expected = 96*2.6 + 2*1.4**2*1.2 - unit*2.65**2*1.15
        if path.stem=='cap-quatrefoil':
            radii = [1.8+.55*cos(4*tau*i/96) for i in range(96)]
            expected -= .45*sin(tau/96)/2*sum(r*radii[i-1] for i,r in enumerate(radii))
    if path.stem in fittings:
        ring = {(x,y,z) for x,y,z in (a for a,b in edges)
                if abs((x-3.5)**2+(y-3.5)**2-2.65**2)<1e-4}
        assert len(ring)==192
        assert {round(p[2],3) for p in ring} == (
            {0,2.2} if path.stem.startswith('connector') else {1.45,2.6})
    assert abs(volume-expected)<.01
    print(path.name, 'OK')
