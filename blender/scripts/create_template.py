"""Create a new empty millimeter scene without overwriting existing work."""
import sys
from pathlib import Path

import bpy

target = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
if target.suffix != ".blend" or target.exists():
    raise ValueError(f"Expected a new .blend path, got {target}")
target.parent.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = "METRIC"
scene.unit_settings.scale_length = 0.001
scene.unit_settings.length_unit = "MILLIMETERS"
for name in ("Printable", "References"):
    scene.collection.children.link(bpy.data.collections.new(name))
if "FINISHED" not in bpy.ops.wm.save_as_mainfile(filepath=str(target)):
    raise RuntimeError(f"Could not save {target}")
