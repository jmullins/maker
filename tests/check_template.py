"""Run inside Blender with the generated scene open."""
import bpy

scene = bpy.context.scene
units = scene.unit_settings
assert units.system == "METRIC"
assert units.length_unit == "MILLIMETERS"
assert abs(units.scale_length - 0.001) < 1e-9
assert {"Printable", "References"} <= set(scene.collection.children.keys())
assert not scene.objects
print("Template checks passed")
