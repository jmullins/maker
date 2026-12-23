"""Verify and stage one quantity-labelled folder for a quote."""
import csv
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile, ZIP_DEFLATED

root,dest=map(Path,sys.argv[1:])
subprocess.run([sys.executable,str(Path(__file__).with_name('check_kit.py')),str(root)],check=True)
with (root/'kit.csv').open() as f:
    rows=list(csv.DictReader(f))
wrap=(root/'alternate').is_dir()
light=json.loads((root/'parameters.json').read_text()).get('rail_mm')==12
assert (len(rows),sum(int(r['quantity']) for r in rows))==((35,54) if wrap else (31,51) if light else (31,52))
folder=dest/'STL'
folder.mkdir(parents=True,exist_ok=False)
with (dest/'order.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['Upload file','Order quantity','X mm','Y mm','Z mm','Purpose','Result'])
    for row in sorted(rows,key=lambda r:r['part']):
        name=row['part']
        qty=int(row['quantity'])
        filename=f'qty-{qty}_{name}.stl'
        data=(root/(name+'.stl')).read_bytes()
        (folder/filename).write_bytes(data)
        assert (folder/filename).read_bytes()==data
        w.writerow([filename,qty,row['x_mm'],row['y_mm'],row['z_mm'],row['trial'].replace('LIGHT.md','WRAP.md') if wrap else row['trial'],''])
for file in [root/'assembly.png',root/'closed.png',root/'exploded.png',root/'mini.blend',
             root/'parameters.json',Path(__file__).resolve().parents[1]/('WRAP.md' if wrap else 'LIGHT.md' if light else 'MINI.md')]:
    (dest/file.name).write_bytes(file.read_bytes())
if light:
    (dest/'page-edges.png').write_bytes((root/'page-edges.png').read_bytes())
if wrap:
    from wrap_order import supplement
    supplement(root,dest)
archive=dest.with_suffix('.zip')
with ZipFile(archive,'x',ZIP_DEFLATED) as z:
    for path in dest.rglob('*'):
        if path.is_file():
            z.write(path,path.relative_to(dest))
with ZipFile(archive) as z:
    assert z.testzip() is None
