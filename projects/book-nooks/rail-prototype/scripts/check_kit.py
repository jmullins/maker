"""Check exported binary STL topology, sizes and manifest using stock Python."""
import csv
from collections import Counter
from pathlib import Path
import struct
import sys

root = Path(sys.argv[1])
rows = list(csv.DictReader((root/'kit.csv').open()))
assert len(rows) == len(set(r['part'] for r in rows)) == len(list(root.glob('*.stl')))
for row in rows:
    name = row['part']
    raw = (root/(name+'.stl')).read_bytes()
    count = struct.unpack_from('<I', raw, 80)[0]
    assert count and len(raw) == 84 + 50*count
    edges = Counter()
    for tri in struct.iter_unpack('<12fH', raw[84:]):
        a,b,c = tri[3:6],tri[6:9],tri[9:12]
        assert len({a,b,c}) == 3, name
        edges.update([(a,b),(b,c),(c,a)])
    assert all(n == 1 and edges[b,a] == 1 for (a,b),n in edges.items()), name
    for i,axis in enumerate('xyz'):
        values = [a[i] for a,b in edges]
        assert min(values) == 0 and abs(max(values)-float(row[axis+'_mm'])) < .001, name
print(len(rows),'closed STL files,',sum(int(r['quantity']) for r in rows),'parts')

# Measure the two circular rims of each blind pocket in exported coordinates.
import json
from math import hypot

params = json.loads((root/'parameters.json').read_text())
diameter, depth = params['magnet_mm']
depth += 0.2
gaps = params['clearances_per_side_mm']
def check_pocket(name, gap, axis, center, front):
    data = (root/(name+'.stl')).read_bytes()
    vertices = {t[i:i+3] for t in struct.iter_unpack('<12fH',data[84:]) for i in (3,6,9)}
    rims = Counter()
    for v in vertices:
        a,b = v[:axis] + v[axis+1:]
        if abs(hypot(a-center[0],b-center[1]) - (diameter/2+gap)) < .001:
            rims[round(v[axis],3)] += 1
    assert set(rims) == {front,round(front+depth,3)} and min(rims.values()) >= 32, (name,rims)
    print(name,round(diameter+2*gap,3),'mm diameter,',depth,'mm deep')

for gap in gaps:
    check_pocket(f'magnet-{gap:.2f}',gap,2,(8,8),2)
mid=params.get('rail_mm',14)/2
for axis in (range(3) if 'rail_mm' in params else [1]):
    check_pocket('corner',gaps[1],axis,(mid,mid),0)
check_pocket('captive-body',gaps[1],2,(15,8),1)

if (root/'page-edges.stl').exists():
    from page_edges import TRIALS
    raw=(root/'page-edges.stl').read_bytes()
    sample={(round(t[i],4),round(t[i+2],4))
            for t in struct.iter_unpack('<12fH',raw[84:]) for i in (3,6,9)
            if t[i+1]==0 and 0<t[i+2]<2}
    expected={(round(4+15.4*i+j*pitch,4),round(2-relief,4))
              for i,(pitch,relief) in enumerate(TRIALS)
              for j in range(1,1+round(14.4/pitch))}
    assert sample==expected
    print(len(sample),'groove positions and depths verified')
