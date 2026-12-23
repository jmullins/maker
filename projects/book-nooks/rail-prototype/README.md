# Two-volume engineering prototype

## Mini 03 · Wrap and chassis comparison

See the [wrapping and ordering guide](WRAP.md). Choose one complete
quote folder. The separate components in STL are the default.

```sh
project=projects/book-nooks/rail-prototype
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup \
  --python-exit-code 1 -P "$project/scripts/generate.py" -- build/wrap-review --wrap
python3 "$project/scripts/package_mini.py" build/wrap-review build/wrap-order
```

## Lightweight quote variant

The [Mini 02 guide](LIGHT.md) includes the four required board cuts.
Generate this version separately with the commands below.

```sh
project=projects/book-nooks/rail-prototype
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup \
  --python-exit-code 1 -P "$project/scripts/generate.py" -- build/light-review --light
python3 "$project/scripts/package_mini.py" build/light-review build/light-order
```

## Small complete enclosure

Use the [mini assembly and order guide](MINI.md) for the 4 × 6 × 5 inch build.
The full-size layout and its earlier coupon-only batch are separate.

From the repository root, choose unused output paths.

```sh
project=projects/book-nooks/rail-prototype
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup \
  --python-exit-code 1 -P "$project/scripts/generate.py" -- build/mini-review --mini
python3 "$project/scripts/package_mini.py" build/mini-review build/mini-order
```

## Full-size study

One continuous scene behind two curved spines. The target finished envelope
is 160 × 240 × 190 mm (width × height × depth). This is a layout for
review and a separate set of test pieces for comparing quotes. Only the test
pieces have manufacturing exports. No process or physical fit is validated.

## Rebuild

From the repo root, choose a new output directory for each run.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup \
  --python-exit-code 1 -P projects/book-nooks/rail-prototype/scripts/generate.py \
  -- build/rail-review
python3 projects/book-nooks/rail-prototype/scripts/check_kit.py build/rail-review
```

Edit [parameters.json](parameters.json) before generating. Only the default
configuration has been reviewed. Blender uses XYZ as width, depth, height.
The model opens in cutaway view. Enable collection 03 for the right cover
and roof. Hide 01–06 and 08 before showing the overlapping kit in 07.
The kit preview shows one of each file. Use kit.csv for actual quantities.
STLs are in mm and orientations are modeling orientations.

## What to check in one batch

1. Compare the three rail fits on the same corner. Numbers in filenames
   give clearance in mm per side or radially. Four middle-fit rails and
   four corners make a 93 mm square with spare pins up. Compare diagonals
   and play. The joints have no positive lock yet. If the middle fit fails,
   the other two rails still test individual joints.
2. Try nominal 5 × 2 mm discs in 5.3, 5.5 and 5.7 mm pockets, all 2.2 mm deep.
   Measure actual discs and print depth first. Check projection including
   adhesive on a spare coupon. Compare removal force against a steel target
   through the intended finish. The corner uses the middle diameter.
   For the captive test, place one disc in the rear pocket and attach
   the lid with two M2 × 8 mm low-profile screws and matching nuts.
   Front head recesses are 5 mm across and 1.5 mm deep. Use heads that
   sit below the face. Compare retention through the 1 mm printed wall.
   Retain magnets securely before use. Keep loose magnets away from children.
3. Compare three channels with actual board offcuts. The default is 2.5 mm.
   Seat a 43.5 × 37.5 mm piece in the small carrier and wrap a short banded
   spine. Inspect the glued seam and leather bridging at band edges.
4. Clamp the two short uprights to scrap supports. Route a terminated lead
   and fiber behind foam. Compare side loading and round holes. Invert the
   loose wire cap over the wire channel. No snap latch is modeled.
5. Check actual LED width, pixel spacing, package height and cut locations
   before requesting quotes. Defaults assume a 10 mm strip, 16.67 mm pitch
   and 1 mm fiber. Center four pixels under the open wells on a bench jig.
   Seat one fiber per ferrule, check for package contact before powering,
   then illuminate one well at a time to compare leakage and brightness.
   The 5 mm stems share a 5.3 mm socket. Bore variants test fiber fit only.
   Ask the supplier about clearing small bores and long hollow rails.

Record results in a copy of kit.csv, including process and material. Keep
similar samples labeled separately on receipt. No size marks are embossed.

## Before a full-size order

The 153 × 237 × 172.6 mm frame leaves a 121 × 185 mm facade opening.
Cover and spine surfaces represent the final finish envelope. Deduct actual
wrap and glue thickness when detailing substrates. The floor, trim, foam,
controller, perfboard and tray are space reservations. Add attachment and
alignment hardware, facade backing supports and steel targets, cable and
fiber paths, power entry, ventilation, tray extraction and scenery before
releasing full-size parts. Test the unclad frame for racking and check
clearances after selecting hardware. Mesh checks do not verify assembly
motion, minimum wall thickness, strength or process capability.
