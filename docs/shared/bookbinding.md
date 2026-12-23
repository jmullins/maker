# Bindings and decorative skins

Model the visible profile separately from its backing and attachment points.
Keep spine curvature, raised bands, cover overhang and page texture adjustable.
Store structural profiles in `blender/libraries/bookbinding/` and reusable
borders, corner pieces and medallions in `blender/libraries/ornamentation/`.

Make a short sample that includes a corner, a folded edge and a raised band.
Compare a textured print with a wrapped substrate. Measure the thickest
finished fold before positioning a seam, hinge or removable panel.
Keep release points away from fragile foil and torn edges.

For interchangeable skins, use the same [locating surfaces](enclosures.md)
on each backing. Record which edges must remain clear for removal.

## Printed page edges

Use the [page-edge generator](../../projects/book-nooks/rail-prototype/scripts/page_edges.py)
to build a flat-backed veneer. The profile runs across the apparent book
thickness and the grooves extend along its edge. Set variation and curvature
to zero for the calibration print. After choosing a pitch and depth, test
subtle variation, a deeper groove every few pages with the signature setting,
and a shallow concave fore-edge. Allow for veneer and adhesive thickness
within the cover overhang. Keep the rear panel removable and preserve cable
access. Record the process and finish alongside the winning sample.
