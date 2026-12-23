# Case 02 · Independently finished panels

Build each wall flat. Paste the outer paper and counterlining independently
of the adjacent boards, press, dry and check for bow. Use similar grain
directions and compare adhesive coverage on a scrap. Balance depends on
how the layers shrink as they dry.

## One slipcase for books and a removable nook

Use the same unpowered case for either books or a self-contained scene.
The finished bottom board and both lower rails should bear directly on the
shelf. Keep the interior floor smooth through the mouth. No connector, trim
or cap should project below the base or into the sliding path.

Aim for glue-free structural assembly. Test continuous edge capture with
rear stops and removable front retainers independent of the magnetic trim.
The lower joint must retain the floor when lifted without putting a lip
under the board. The joint geometry is still open. Compare a continuous
rail with two joined segments and check for a step at the seam.

The cartridge carries the raised scene floor, wiring, lighting and power
connection. Reserve an accessible disconnect so the insert slides out
without tugging wires or removing structural retainers. Size the cartridge
from the narrowest finished opening, including the lining and retainers.

### Prototype checks

1. Test the lower joint with cured board. Check for rocking and gaps under
   the board on a flat shelf. Remove the decorative caps and verify retention.
2. Test a full sleeve with representative book weight on the shelf, then
   lift it just above a padded surface. Check floor movement and joint spread.
3. Slide books and an unpowered cartridge dummy in and out of the same
   sleeve. Check for snags, scuffed lining and access to the power connector
   before fitting electronics.

## Before modeling the channels

Measure in mm at several points with light, consistent caliper pressure.
Record the range for bare board and, if available, a cured two-sided offcut.
Measure any folded mouth edge separately. Note which edges have a bare
margin, the sheet dimensions and grain direction. Do not add glue allowances
a second time when using a cured measurement.

Compare a full-stack slot against a stepped slot. The first admits the
thickest finished edge plus test clearance. The second grips a bare margin,
with separate reliefs for the two coverings. Equal setbacks on the two faces
are a starting experiment. Check that the lined inside edge clears the
structural lip throughout insertion. Verify the mouth and the rear joints
separately, since end caps only cover short lengths of the seams.

## Test the corner before ordering a case

Try two perpendicular offcuts, a short connector and two interchangeable
magnetic caps on the same corner. Compare a smooth wrapped trim with printed
relief. Let each cap cover 3–5 mm of the paper transition and overlap the
trim end. Check whether the trim lifts, slides or marks the paper when the
cap comes off. Keep the steel seats exposed. The board channels, overlap
and magnet retention still need physical validation.

The [Blender samples](../../../blender/libraries/ornamentation/decorative-surfaces.blend)
are flat relief studies, 84 × 14 mm with a 1.6 mm base and 5 mm blank ends.
The [generator](../../../blender/scripts/decorative_surfaces.py) separates
the height function from the substrate. Use the local X axis along the
trim and Y across it. Exclude glue faces, cap seats and mating edges from
the pattern. Test fine features with the chosen print process and finish.

For pricing, compare a plain structural rail with a wrapped board strip
against the same rail with separate printed trim. Keep case size, supplier,
material and quantities constant. Include cap and finishing costs. No
full sleeve or supplier quote exists yet. See the [corner fit kit](FIT.md) for printable samples.

## Gothic Revival · pierced trim

![Gothic Revival sample board](renders/gothic-revival.png)

The [Blender library](../../../blender/libraries/ornamentation/gothic-revival.blend)
contains five independent Ornamentation assets. The teal surface represents
finished paper visible through the openings. Only the ornaments are assets.

- Cloister arcade and quatrefoil frieze each measure 84 × 14 mm with
  5 mm clear at either end for testing cap overlap.
- The stepped gable fits a nominal 30 × 30 mm corner. Mirror it for the
  opposite corner. Use a solid cap underneath to conceal the board joint.
- The 34 mm rose and 18 × 35 mm chapter window can sit directly over paper.

All are nominally 1.6 mm thick with flat backs. Bevels shorten pointed tips
by less than 0.1 mm. The [generator](../../../blender/scripts/gothic_revival.py)
stages a fresh proof in build/gothic-02 and checks manifold edges, winding,
volume, opening count and dimensions. Choose a fresh output directory to rerun.

Before ordering, size the structural joint from a cured laminated board sample.
Test a separate cap with a 5 × 2 mm magnet seat and check that the cap hides
the paper seam. Check fine webs after printing and finishing.
