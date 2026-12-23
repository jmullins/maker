# Case 01 · Slipcase first

The first experiment asks whether printed corners keep wrapped chipboard
square while interchangeable metal-finish caps conceal the ends. Use the
bare Mini 03 frame as a sizing dummy. Its magnetic skins, rear tray, roof,
floor and spine hardware are not included in the sliding envelope. A powered
cartridge, stops, front fascia, ventilation and rear cable access are future
work. Start with a dummy block, not a collectible book.

## Test one corner

The fit folder contains five one-off prints. Order in millimeters. The three
28 mm rail sections have paired perpendicular slots of 3.3, 3.5 and 3.7 mm.
Both cap designs fit the outside of any sample. The reliefs are original
placeholders for trying finishes and swaps.

1. Wrap one face of two 40 × 28 mm offcuts of nominal 2.5 mm bookboard.
   Keep seams and doubled folds outside the slots. Measure the cured stack.
   The model assumes 0.6 mm of outer covering and adhesive.
2. Seat both pieces to the stops. Try each slot width without forcing.
   Record the easiest sliding fit that holds 90 degrees against a square.
   Check for crushed board, scuffs and wobble. The full rails use 3.5 mm.
3. Bond two Ø5 × 1 mm magnetic steel discs in one test connector, one on
   each outer face. Bond two Ø5 × 2 mm magnets inside each cap. Pockets
   are Ø5.5 mm, 1.15 mm deep for steel and 2.2 mm for magnets. Keep metal
   flush and let the adhesive cure. Secure loose magnets away from children.
4. Seat the cap over both faces. Check slip along the rail and repeated
   removal without disturbing the wrap. The 0.2 mm nominal gap per face
   is untested. Mask the mating faces before applying a decorative finish.

## Full sleeve

The case folder is a separate 12-piece quote. Use four identical 116 mm
rails and four of each cap. Eight caps require 16 magnets and 16 steel
targets in total. The two fit caps can be reused toward that quantity.
No screws or magnets are needed to hold the boards square. The cap feet
project past the rail surfaces, so check stability and shelf spacing.

Use board-cuts.csv as **finished panel dimensions** before cutting. Reduce
raw stock for any folded edges. Orient the long rail axis along the 116 mm
depth. Dry-fit a pair of rails to each side. Join the sides with top and
bottom boards, sliding the final panel in from the open mouth. Keep the
interior lip free of doubled wrap. Check the front and rear diagonals and
for twist on a flat surface. Bond boards in the channels with a compatible
adhesive, then bond the back over the rear ends. Do not glue the caps.
A dark finish on the long exposed rails is intentional.

The bare rail opening is 96.2 × 147 mm. With a 0.3 mm liner on each
opposing lip this leaves 1.5 mm per side for a 92.6 × 143.4 mm frame.
Shell depth is 116 mm plus the 2.5 mm applied back. The 111.6 mm frame
has 4.4 mm nominal rear allowance before lining. The liner is an allowance
only. Check actual fit after lining. Full sleeve tolerances, squareness and
magnetic retention need physical testing.

## Rebuild from the repository root

Use a new output path. The independent check targets the default dimensions.

```sh
project=projects/slipcases/case-01
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup \\
  --python-exit-code 1 -P "$project/generate.py" -- build/case-review
python3 "$project/check.py" build/case-review
```
