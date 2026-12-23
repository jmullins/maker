"""Independent binary STL checks for the initial default case."""
import sys
from pathlib import Path
from collections import Counter
from struct import iter_unpack
from math import hypot

root=Path(sys.argv[1])
files=list(root.glob('*/*.stl'))
assert len(files)==8
for path in files:
    edges=Counter()
    for t in iter_unpack('<12fH',path.read_bytes()[84:]):
        a,b,c=t[3:6],t[6:9],t[9:12]
        edges.update([(a,b),(b,c),(c,a)])
    assert edges and all(a!=b and n==1 and edges[b,a]==1 for (a,b),n in edges.items())
    v={a for a,b in edges}
    cap='cap-' in path.name
    length=22 if cap else 28 if 'slot' in path.name else 116
    assert abs(max(y for x,y,z in v)-length)<.001
    if not cap:
        gap=float(path.stem.split('-')[-1]) if length==28 else 3.5
        for axis in (0,2):
            ends={round(pt[axis],3) for pt in v if pt[2-axis]>17.99}
            assert 2.4 in ends and round(2.4+gap,3) in ends
    for axis in (0,2):
        for y in ([11,105] if length==116 else [11]):
            c=16.1 if cap else 11.5
            rims={round(pt[axis],3) for pt in v if abs(hypot(pt[2-axis]-c,pt[1]-y)-2.75)<.001}
            assert rims==({2.2,4.4} if cap else {0,1.15}), (path,rims)
    print(path.name,'passed')
