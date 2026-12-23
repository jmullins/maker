"""Create a second standalone quote folder, verify the one-piece STL and draw blanks."""
from collections import Counter
from itertools import product
from pathlib import Path
import csv
import json
import struct
import math


def check_frame(data):
    edges=Counter()
    for t in struct.iter_unpack('<12fH',data[84:]):
        a,b,c=t[3:6],t[6:9],t[9:]
        c=c[:3]
        edges.update([(a,b),(b,c),(c,a)])
    assert all(n==1 and edges[b,a]==1 and a!=b for (a,b),n in edges.items())
    pts={a for a,b in edges}
    dims=(92.6,111.6,143.4)
    for i,d in enumerate(dims):
        assert abs(max(v[i] for v in pts)-d)<.001
        for side in (0,d):
            for x,y in product(*[(6,w-6) for k,w in enumerate(dims) if k!=i]):
                z=set()
                for v in pts:
                    a,b=v[:i]+v[i+1:]
                    if abs(math.hypot(a-x,b-y)-2.75)<.001 and abs(v[i]-side)<3:
                        z.add(round(abs(v[i]-side),3))
                assert z=={0,2.2},(i,side,x,y,z)


def blank(path,label,w,h,pad_x,pad_y):
    x=(210-w)/2
    y=35
    path.write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="279mm" viewBox="0 0 210 279">
<g font-family="sans-serif" fill="#222" text-anchor="middle">
<text x="105" y="17" font-size="6">Mini 03 / {label}</text>
<text x="105" y="25" font-size="3.6">Cut two • {w:g} × {h:g} mm • print at 100%</text>
<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#222" stroke-width=".22"/>
<rect x="{x+pad_x}" y="{y+pad_y}" width="{w-2*pad_x}" height="{h-2*pad_y}" fill="none" stroke="#47777a" stroke-width=".2" stroke-dasharray="2 1"/>
<text x="105" y="235" font-size="3.5">Cut solid outline only. Dashed line indicates approximate face.</text>
<text x="105" y="242" font-size="3.5">Form first. Mark edges, magnet pads and openings from the actual part.</text>
<path d="M80 253v4m0 -2h50m0 -2v4" fill="none" stroke="#111" stroke-width=".25"/>
<text x="105" y="263" font-size="3.5">50 mm scale check</text></g></svg>''')


def supplement(root,dest):
    alt=dest/'one-piece-quote'
    alt.mkdir()
    data=(root/'alternate/qty-1_one-piece.stl').read_bytes()
    check_frame(data)
    name='qty-1_one-piece.stl'
    (alt/name).write_bytes(data)
    with (dest/'order.csv').open() as src,(dest/'one-piece.csv').open('w',newline='') as dst:
        rows=csv.reader(src)
        out=csv.writer(dst)
        out.writerow(next(rows))
        out.writerow([name,1,92.6,111.6,143.4,'One-piece chassis',''])
        for row in rows:
            if row[0].split('_',1)[1].startswith(('corner','beam-','post-height')):
                continue
            (alt/row[0]).write_bytes((dest/'STL'/row[0]).read_bytes())
            out.writerow(row)
    assert len(list(alt.iterdir()))==32
    p=json.loads((root/'parameters.json').read_text())
    allowance=p['turn_in']+6
    extra=p['overhang']-p['leather']-p['adhesive']
    blank(dest/'cover.svg','Cover blank',113.6+extra+2*allowance,152.4+2*extra+2*allowance,allowance,allowance)
    blank(dest/'spine.svg','Spine blank',51+2*allowance,148+2*(allowance+7),allowance,allowance+7)
